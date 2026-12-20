#!/usr/bin/env python3
"""Install checksum-verified, isolated tools; never change global Terraform."""
import argparse
import hashlib
import io
import json
import os
import platform
import shutil
import ssl
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / ".tools"
DOWNLOADS = TOOLS / "downloads"
TERRAFORM_VERSION = "1.12.2"
GO_VERSION = "go1.27.2"


def atomic_copy(source, target):
    """Publish a complete file without leaving partial cache entries on failure."""
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    pending = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, prefix=f".{target.name}.", delete=False) as output:
            pending = Path(output.name)
            shutil.copyfileobj(source, output)
        os.replace(pending, target)
    finally:
        if pending is not None and pending.exists():
            pending.unlink()


def open_release(url):
    """Use the macOS CA bundle only when Python has no configured trust paths."""
    context = ssl.create_default_context()
    paths = ssl.get_default_verify_paths()
    if (platform.system() == "Darwin" and not paths.cafile and not paths.capath
            and "SSL_CERT_FILE" not in os.environ and "SSL_CERT_DIR" not in os.environ
            and Path("/etc/ssl/cert.pem").is_file()):
        context.load_verify_locations(cafile="/etc/ssl/cert.pem")
    try:
        return urllib.request.urlopen(url, timeout=120, context=context)
    except urllib.error.URLError as error:
        if isinstance(error.reason, ssl.SSLCertVerificationError):
            raise SystemExit(
                f"Cannot verify the TLS certificate for {url}. Check your Python CA certificates "
                "or set SSL_CERT_FILE to a trusted CA bundle. Keep certificate verification enabled."
            ) from error
        raise SystemExit(f"Cannot download {url}: {error.reason}. Check network access and retry.") from error


def download(url, target):
    target = Path(target)
    if not target.exists():
        print(f"Downloading {url}", flush=True)
        with open_release(url) as response:
            atomic_copy(response, target)
    return target


def checksum(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def verify(path, expected):
    if checksum(path) != expected:
        raise SystemExit(f"Checksum mismatch for {path}; preserved the file for investigation.")


def archive_with_legacy_cache(url, filename, legacy_filename, expected):
    target = DOWNLOADS / filename
    legacy = DOWNLOADS / legacy_filename
    if not target.exists() and legacy.is_file() and checksum(legacy) == expected:
        with legacy.open("rb") as source:
            atomic_copy(source, target)
        print(f"Reused verified cached archive {legacy.name} as {filename}", flush=True)
    archive = download(url, target)
    verify(archive, expected)
    return archive


def tool_output(binary, *arguments, env=None):
    try:
        result = subprocess.run([str(binary), *arguments], env=env, text=True, capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Cannot verify existing tool {binary}; preserved it. {error}") from error
    return result.stdout


def verify_terraform(binary, os_name, arch):
    env = os.environ.copy()
    env["CHECKPOINT_DISABLE"] = "1"
    try:
        actual = json.loads(tool_output(binary, "version", "-json", env=env))
    except (ValueError, TypeError) as error:
        raise SystemExit(f"Cannot read Terraform version from {binary}; preserved it.") from error
    expected = {"terraform_version": TERRAFORM_VERSION, "platform": f"{os_name}_{arch}"}
    if any(actual.get(key) != value for key, value in expected.items()):
        raise SystemExit(f"Terraform tool mismatch at {binary}: expected {expected}, got {actual}. "
                         "Preserved the existing installation; review it before replacement.")


def verify_go(binary, os_name, arch):
    env = os.environ.copy()
    # Avoid automatic toolchain downloads and inherited global Go installations.
    env["GOTOOLCHAIN"] = "local"
    env.pop("GOROOT", None)
    actual = tool_output(binary, "version", env=env).strip()
    expected = f"go version {GO_VERSION} {os_name}/{arch}"
    if actual != expected:
        raise SystemExit(f"Go tool mismatch at {binary}: expected {expected!r}, got {actual!r}. "
                         "Preserved the existing installation; review it before replacement.")
    try:
        host = json.loads(tool_output(binary, "env", "-json", "GOHOSTOS", "GOHOSTARCH", env=env))
    except (ValueError, TypeError) as error:
        raise SystemExit(f"Cannot read Go host platform from {binary}; preserved it.") from error
    if host.get("GOHOSTOS") != os_name or host.get("GOHOSTARCH") != arch:
        raise SystemExit(f"Go host mismatch at {binary}: expected {os_name}/{arch}, got {host}. "
                         "Preserved the existing installation; review it before replacement.")


def terraform_checksum(filename):
    manifest_name = f"terraform_{TERRAFORM_VERSION}_SHA256SUMS"
    target = DOWNLOADS / manifest_name
    legacy = DOWNLOADS / "terraform_SHA256SUMS"
    if not target.exists() and legacy.is_file():
        rows = [line.split() for line in legacy.read_text().splitlines()]
        if any(len(row) == 2 and row[1].lstrip("*") == filename for row in rows):
            with legacy.open("rb") as source:
                atomic_copy(source, target)
    base = f"https://releases.hashicorp.com/terraform/{TERRAFORM_VERSION}"
    manifest = download(f"{base}/{manifest_name}", target).read_text()
    rows = [line.split() for line in manifest.splitlines()]
    matches = [row[0] for row in rows if len(row) == 2 and row[1].lstrip("*") == filename]
    if len(matches) != 1 or len(matches[0]) != 64 or any(c not in "0123456789abcdef" for c in matches[0]):
        raise SystemExit(f"Invalid checksum entry for {filename} in {target}; preserved the manifest.")
    return matches[0]


def go_release(os_name, arch):
    metadata_path = DOWNLOADS / "go-releases.json"

    def select(metadata):
        return next((file for release in metadata for file in release["files"]
                     if file["version"] == GO_VERSION and file["os"] == os_name
                     and file["arch"] == arch and file["kind"] == "archive"), None)

    metadata = json.loads(metadata_path.read_text()) if metadata_path.exists() else []
    entry = select(metadata)
    if entry is None:
        with open_release("https://go.dev/dl/?mode=json&include=all") as response:
            metadata = json.load(response)
        entry = select(metadata)
        if entry is None:
            raise SystemExit(f"Official Go metadata has no {GO_VERSION} archive for {os_name}/{arch}.")
        atomic_copy(io.BytesIO((json.dumps(metadata) + "\n").encode()), metadata_path)
    return entry


def install_terraform(os_name, arch):
    executable = "terraform.exe" if os_name == "windows" else "terraform"
    binary = TOOLS / "terraform" / executable
    if binary.exists():
        verify_terraform(binary, os_name, arch)
        return
    filename = f"terraform_{TERRAFORM_VERSION}_{os_name}_{arch}.zip"
    base = f"https://releases.hashicorp.com/terraform/{TERRAFORM_VERSION}"
    archive = archive_with_legacy_cache(f"{base}/{filename}", filename, "terraform.zip", terraform_checksum(filename))
    binary.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=TOOLS, prefix=".terraform-install-") as directory:
        staged = Path(directory) / executable
        with zipfile.ZipFile(archive) as content, content.open(executable) as source, staged.open("wb") as output:
            shutil.copyfileobj(source, output)
        staged.chmod(0o755)
        verify_terraform(staged, os_name, arch)
        os.replace(staged, binary)


def extract_go(archive, stage):
    if archive.suffix == ".zip":
        with zipfile.ZipFile(archive) as content:
            for name in content.namelist():
                path = PurePosixPath(name)
                if (path.parts[:1] != ("go",) or ".." in path.parts or "\\" in name or ":" in name
                        or any(part.endswith((" ", ".")) for part in path.parts)):
                    raise SystemExit("Unsafe path in Go archive.")
            content.extractall(stage)
    else:
        with tarfile.open(archive) as content:
            members = content.getmembers()
            for member in members:
                path = Path(member.name)
                if (path.is_absolute() or ".." in path.parts or not path.parts or path.parts[0] != "go"
                        or not (member.isfile() or member.isdir())):
                    raise SystemExit("Unsafe path or link in Go archive.")
            content.extractall(stage, members=members)


def install_go(os_name, arch):
    executable = "bin/go.exe" if os_name == "windows" else "bin/go"
    directory = TOOLS / "go"
    if directory.exists():
        if not (directory / executable).is_file():
            raise SystemExit(f"Incomplete Go installation at {directory}; preserved it for investigation.")
        verify_go(directory / executable, os_name, arch)
        return
    entry = go_release(os_name, arch)
    archive = archive_with_legacy_cache(f"https://go.dev/dl/{entry['filename']}", entry["filename"],
                                        "go.tar.gz", entry["sha256"])
    with tempfile.TemporaryDirectory(dir=TOOLS, prefix=".go-install-") as stage:
        extract_go(archive, stage)
        staged = Path(stage) / "go"
        verify_go(staged / executable, os_name, arch)
        if directory.exists():
            raise SystemExit(f"Go installation appeared at {directory}; preserved it instead of overwriting.")
        staged.rename(directory)


def main(terraform_only=False):
    if sys.version_info < (3, 9):
        raise SystemExit("Python 3.9 or newer is required for the mentor setup scripts.")
    os_name = {"Darwin": "darwin", "Linux": "linux", "Windows": "windows"}.get(platform.system())
    arch = {"arm64": "arm64", "aarch64": "arm64", "x86_64": "amd64", "AMD64": "amd64"}.get(platform.machine())
    if not os_name or not arch or (os_name == "windows" and arch != "amd64"):
        raise SystemExit("Use Windows x64, or macOS or Linux/WSL2 on amd64 or arm64.")
    DOWNLOADS.mkdir(parents=True, exist_ok=True)
    # Diagnose incompatible tools before making other installation changes.
    existing_go = not terraform_only and (TOOLS / "go").exists()
    if existing_go:
        install_go(os_name, arch)
    install_terraform(os_name, arch)
    verified = f"Terraform {TERRAFORM_VERSION}"
    if not terraform_only:
        if not existing_go:
            install_go(os_name, arch)
        verified += f" and {GO_VERSION}"
    print(f"Verified {verified} ({os_name}/{arch}) under {TOOLS}. Global tools unchanged.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terraform-only", action="store_true",
                        help="Install just Terraform for the built-in labs, skipping Go.")
    main(terraform_only=parser.parse_args().terraform_only)
