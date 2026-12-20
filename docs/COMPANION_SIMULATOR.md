# Obtain the required simulator

The [mentor](https://github.com/Adrian-Mihai-Marghidan/terraform-associate-004-trainer) teaches the course. The separate [simulator](https://github.com/Adrian-Mihai-Marghidan/terraform-azure-simulator) supplies a provider that manages Resource Groups locally. Each project includes its own MIT license. Both are distributed as source.

For the first lesson and the five built-in labs, the mentor alone is enough. For Azure-style labs, use the matching pair of source folders. **The starter bundle includes both.**

```text
study/
  terraform-certification-mentor/
    AGENTS.md
    scripts/
  terraform-azure-simulator/
    go.mod
    internal/
    scripts/build.py
```

The [complete starter ZIP](https://github.com/Adrian-Mihai-Marghidan/terraform-associate-004-trainer/releases/latest/download/Terraform-Mentor-Starter.zip) pairs the mentor with [simulator 0.1.2](https://github.com/Adrian-Mihai-Marghidan/terraform-azure-simulator/tree/v0.1.2). If you already have the mentor, [download simulator 0.1.2](https://github.com/Adrian-Mihai-Marghidan/terraform-azure-simulator/archive/refs/tags/v0.1.2.zip) or use the [Git commands](../START_HERE.md#open-the-project).

If downloading separate ZIPs, extract them side by side and rename the simulator folder to `terraform-azure-simulator`. If your companion is elsewhere, pass its path to `scripts/setup_simulator.py --simulator-root "path/to/terraform-azure-simulator"` using the Python command for your platform.

Follow the [Windows guide](WINDOWS.md) or [macOS, Linux and WSL2 setup](../START_HERE.md#macos-linux-and-wsl2). The build uses Terraform 1.12.2, Go 1.27.2 and a project-local mirror of `terraform.local/learning/azuresim`. Setup does not install a provider globally. See [validation](VALIDATION.md) for what has run.

## Provider locks on another machine

The starter lock includes hashes of local builds for Windows x64, macOS x64 and ARM64, and Linux x64 and ARM64. A checksum records a particular build. It does not establish that the provider has run successfully on that platform.

After activating the simulator in your terminal, run the following from the mentor folder. On Windows, use `python` from the project environment instead of `python3`.

```bash
python3 scripts/reconcile_simulator_lock.py
```

The default checks a temporary copy using the [local mirror](https://developer.hashicorp.com/terraform/cli/v1.12.x/commands/providers/lock) and `init -lockfile=readonly`. It leaves the lab lock alone.

If the candidate differs, first verify the source version, toolchain, platform, setup hashes and private candidate. Do not delete state, the lock, or the provider to bypass an error. Only after verifying an intentional new build, rerun with `--write` to back up the old lock and retain the new one. Setup rejects changed bytes for an installed version.

## Existing installations

A fresh folder is the simplest way to try a new edition. Preserve previous records, state, stores and provider packages together. Never unpack the source ZIP over a working lab. If you move an existing installation, run setup with the correct companion path and reactivate the environment in a fresh terminal. Setup backs up changed path records. Use the matching version for each lab and retain earlier mirrors for labs pinned to older versions.
