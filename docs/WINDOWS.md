# Windows x64 setup

Use PowerShell in a short, writable folder such as `C:\tf`. Extract the ZIP before running commands. Open **the mentor folder** containing `AGENTS.md` and `scripts`. Keep the companion simulator beside it for the Resource Group lab.

You need Python 3.9 or later and internet access for initial downloads. The examples use the Windows Python launcher `py -3`. If you installed Python as `python`, use that command instead. Run one command at a time and stop if a step fails.

The [native Windows x64 run](https://github.com/Adrian-Mihai-Marghidan/terraform-associate-004-trainer/actions/runs/50671520991/job/156356442480) passed setup, the built-in labs and the full Resource Group lifecycle. To use WSL2 instead, follow the [Linux setup](../START_HERE.md#macos-linux-and-wsl2) in a separate Linux checkout.

## Try a plan without Codex

```powershell
py -3 scripts/install_local_tools.py --terraform-only
$env:Path = "$PWD\.tools\terraform;$env:Path"
terraform version
terraform -chdir=labs/00-first-run init
terraform -chdir=labs/00-first-run plan
```

Look for Terraform 1.12.2 on `windows_amd64` and **1 to add, 0 to change, 0 to destroy** on a fresh plan. The preview creates no resources. Explore the [five built-in labs](../labs/LAB_COVERAGE.md) using the same terminal. This route needs no Go, simulator, or AI subscription.

## Prepare for guided lessons

Windows Python needs a time zone database for checkpoints. Create a private Python environment once. These commands keep the dependency inside the project.

```powershell
py -3 -m venv .tools\python
.\.tools\python\Scripts\python.exe -m pip install tzdata
$env:Path = "$PWD\.tools\python\Scripts;$env:Path"
$env:PYTHONUTF8 = "1"
python scripts/check_package.py
python scripts/bootstrap_progress.py --timezone UTC
```

Replace `UTC` with your IANA time zone before the first run. For an existing learner, omit `--timezone UTC` to preserve the saved preference. In Codex, follow [the first-session prompt](../START_HERE.md#learn-with-codex). Tell the tutor to use `.tools\python\Scripts\python.exe` if it starts a separate shell.

## Prepare the Resource Group lab

Complete the Python setup above even for self-study. Use the [simulator 0.1.2 source](COMPANION_SIMULATOR.md) in the starter bundle. Run these once from the mentor folder.

```powershell
python scripts/install_local_tools.py
python scripts/setup_simulator.py
```

The installer verifies the Windows ZIP archives. Setup builds and tests the provider and writes a local PowerShell environment file.

### Open a practice terminal

Run the following from the mentor folder now and in each new PowerShell session.

```powershell
$env:Path = "$PWD\.tools\python\Scripts;$env:Path"
$env:PYTHONUTF8 = "1"
. .\private\simulator-env.ps1
python scripts/check_simulator.py labs/05-simulator-resource-group
python scripts/reconcile_simulator_lock.py
```

If PowerShell blocks the generated script, leave the execution policy in place. Replace the dot-source line with these three commands and run both checks again.

```powershell
$env:Path = "$PWD\.tools\terraform;$PWD\.tools\bin;$env:Path"
$env:TF_CLI_CONFIG_FILE = Join-Path $PWD ".tools\simulator.tfrc"
$env:CHECKPOINT_DISABLE = "1"
```

Expect `Startup checks passed` and `changed=False, written=False`. If the lock differs, follow the [lock review](COMPANION_SIMULATOR.md#provider-locks-on-another-machine).

```powershell
Set-Location labs/05-simulator-resource-group
```

Continue at [First workflow](../labs/05-simulator-resource-group/README.md#first-workflow). The Terraform commands work in PowerShell. Use `simctl list --storage "$PWD\.simulator\infrastructure.json"` to inspect the local groups. For the later drift exercise use the [Windows tag command](../labs/05-simulator-resource-group/README.md#windows-tag-change).

Close this terminal before switching to unrelated projects. Keep your local records, Terraform state and simulator data backed up privately.
