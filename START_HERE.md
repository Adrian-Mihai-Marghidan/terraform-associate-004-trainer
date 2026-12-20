# Start here

[Read the first lesson](docs/FIRST_LESSON.md) immediately, or choose a route below. You can study and run every bundled lab without paying for an AI service or an Azure account.

## Open the project

[Download the complete starter ZIP](https://github.com/Adrian-Mihai-Marghidan/terraform-associate-004-trainer/releases/latest/download/Terraform-Mentor-Starter.zip) and extract it to a writable folder. Open `terraform-certification-mentor` and leave `terraform-azure-simulator` beside it. The release asset named **Terraform-Mentor-Starter.zip** contains both projects. GitHub’s **Code → Download ZIP** contains the mentor alone.

For guided sessions, [start the tutor in Codex](#learn-with-codex). On Windows, [prepare Python for checkpoints](docs/WINDOWS.md#prepare-for-guided-lessons) before your first session.

<details>
<summary>Prefer Git or already downloaded the mentor alone?</summary>

Run these commands from the same parent folder. Skip the first command if you already have the mentor.

```bash
git clone https://github.com/Adrian-Mihai-Marghidan/terraform-associate-004-trainer.git terraform-certification-mentor
git clone --branch v0.1.2 --depth 1 https://github.com/Adrian-Mihai-Marghidan/terraform-azure-simulator.git terraform-azure-simulator
```

You can also [download just the simulator](https://github.com/Adrian-Mihai-Marghidan/terraform-azure-simulator/archive/refs/tags/v0.1.2.zip). Rename the extracted folder to `terraform-azure-simulator`.

</details>

Open a terminal in the folder containing `README.md`, `AGENTS.md`, `labs/`, and `scripts/`. Keep the hidden `.agents/` directory. Run each command separately and stop if it fails.

**Windows users** can follow the [native PowerShell guide](docs/WINDOWS.md). For WSL2, extract a separate copy inside your Linux home directory and use the Linux instructions throughout.

## macOS, Linux and WSL2

Use Bash or Zsh, Python 3.9 or newer, and internet access for initial downloads. The installer targets Intel/AMD x64 and ARM64. It checks downloaded archives and keeps tools in `.tools/` inside the project.

### Try a local plan on your own

This optional preview uses only Terraform 1.12.2 and a built-in resource. Skip to the tutor section if you prefer guided lessons.

```bash
python3 scripts/install_local_tools.py --terraform-only
export PATH="$PWD/.tools/terraform:$PATH"
terraform -chdir=labs/00-first-run init
terraform -chdir=labs/00-first-run plan
```

Look for **1 to add, 0 to change, 0 to destroy** in a fresh copy. The plan previews one local object. Nothing needs to be cleaned up after a plan alone. The `-chdir` option directs Terraform to the folder containing the exercise.

Continue with the [local walkthrough](labs/00-first-run/README.md), [variables](labs/01-variables/README.md), [collections](labs/02-for-each/README.md), [modules](labs/03-modules/README.md), or [optional tests](labs/04-terraform-test/README.md). Each lab has its own instructions. In a new terminal, repeat the PATH command from the mentor folder.

### Prepare the Resource Group lab

You need the [matching simulator source](docs/COMPANION_SIMULATOR.md) for Azure-style practice, starting at lesson 01.1. You can run this lab yourself or with the tutor. Go builds the provider locally. No Azure credentials, Docker, or background service are needed.

```bash
python3 scripts/check_package.py
python3 scripts/install_local_tools.py
python3 scripts/setup_simulator.py
source private/simulator-env.sh
python3 scripts/check_simulator.py labs/05-simulator-resource-group
python3 scripts/reconcile_simulator_lock.py
```

Expect `Startup checks passed` and `changed=False, written=False`. If the lock differs, follow the [lock review](docs/COMPANION_SIMULATOR.md#provider-locks-on-another-machine). Preserve the lock, state, and simulator files.

For each new terminal, repeat the `source` and `check_simulator.py` steps from the mentor folder. Then open the [Resource Group walkthrough](labs/05-simulator-resource-group/README.md). Close this terminal before working on unrelated Terraform projects because the active mirror allows only the course provider.

## Learn with Codex

Codex supplies the interactive tutor. Its access and any usage charges are separate from this project. For a first session, open the mentor folder in Codex and paste this message.

```text
Read AGENTS.md and use $terraform-certification-tutor.
Start at lesson 00.1 if I am new. Ask one prediction question and wait.
Guide me through the matching setup before my first CLI lab.
```

If Codex cannot find the skill, ask it to read [the tutor instructions](.agents/skills/terraform-certification-tutor/SKILL.md) directly. The tutor initializes missing progress files. On macOS, Linux or WSL2, to choose a time zone before the first session, run `python3 scripts/bootstrap_progress.py --timezone America/New_York` with your own IANA time zone. The default is Europe/Bucharest. Existing records are preserved.

During practice you edit the configuration and predict what will happen. The tutor clears unrelated terminal output and runs `terraform plan` for you. You interpret the result, review any changes, and decide when to apply or destroy. The tutor compares simulator examples with AzureRM. [Floci](docs/FLOCI_INTEGRATION.md) is optional.

Ask for a **checkpoint** when you stop. Next time, open the same folder and send this message.

```text
Use $terraform-certification-tutor. Read my private handoff, progress and reviews.
Check my lab setup and continue the next unfinished step.
```

Back up `private/`, lab state, and simulator storage together in a secure place. Git ignores them. To share the project, send a clean source download. Zipping your working folder can expose private records.

[Practice environments](docs/PRACTICE_ENVIRONMENTS.md) · [Platform checks](docs/VALIDATION.md) · [Help and contributions](CONTRIBUTING.md)
