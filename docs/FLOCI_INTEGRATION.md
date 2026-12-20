# Floci Azure comparison labs

Read [PRACTICE_ENVIRONMENTS.md](PRACTICE_ENVIRONMENTS.md) to choose a lesson. Floci Azure supplements the custom simulator; it is not the default core environment. The first recommended comparison follows the learner's complete simulator workflow in 01.1–01.3 and fits lesson 02.1.

## Current installation and scope

An independently prepared local environment may exist at sibling `../floci-local`. It is not bundled with this mentor and is not installed by `setup_simulator.py`. Check its actual files and validation record before use. A fresh public clone does not establish Floci readiness.

The reviewed 2026-10-10 installation used:

| Component | Recorded version/configuration |
| --- | --- |
| Host | macOS arm64; other hosts unverified for this setup |
| Terraform | Isolated course CLI 1.12.2 |
| Provider | Official `hashicorp/azurerm` 3.117.1, exact pin and lab lock |
| Floci CLI / emulator | CLI 0.3.0 / Floci Azure 0.14.0; image digest pinned in sibling `compose.yaml` |
| Endpoint | `localhost:4577`, published only on `127.0.0.1`; TLS verification enabled |
| Credentials/profile | Deliberately fake provider credentials; separate dummy Azure CLI profile |
| Terraform root | `../floci-local/lab`; local state separate from emulator data |

Agent checks established untagged Resource Group create/read/unchanged-plan/destroy and Azure CLI inspection. Resource Group tags failed independently via Terraform and direct REST. Import, data sources, replacement, additional resources, external drift, remote backends and restart recovery remain unvalidated here. Use the actual sibling `VALIDATION.md` for local logs/reproduction context; no learner completion follows from that record.

The current upstream [ARM documentation](https://floci.io/floci-az/services/arm/) says Resource Groups are in-memory and do not survive restart even when other supported services persist. It also documents permissive authentication and non-cascading Resource Group deletion. Teach the supported local behavior, not production Azure guarantees.

## Before giving commands

The trainer/development agent checks these once for the active session; explain only the details useful to the current learner step.

1. Inspect sibling `README.md`, `VALIDATION.md`, `compose.yaml`, `tf.sh`, `az.sh`, `terraform.tfrc`, lab configuration and lock. Recover which resources/state belong to the learner versus prior development checks; preserve existing work.
2. Verify Docker/container availability, the pinned image and loopback endpoint. Use `docker compose ps` and `floci az status --container terraform-floci-az` from the sibling root. Start the existing container with `docker compose up -d` only when needed. A healthy container alone is not a passed exercise.
3. Verify local endpoint metadata, fake credentials, disabled real CLI/MSI/OIDC authentication in the provider, local state/default workspace, and no backend/cloud/override configuration redirecting the lab. Check ambient Terraform/Azure overrides without printing secret values. The wrappers isolate important settings but are not a comprehensive sandbox for arbitrary inherited environment variables or changed configuration.
4. Inspect the isolated Azure CLI profile selected by `az.sh`; never substitute the user's default Azure profile. Verify certificate paths/trust from the existing setup. If certificates changed, reconcile deliberately using the sibling instructions; do not bypass TLS verification or silently regenerate/trust certificates as a lesson step.
5. Run the wrapper's version check and compare to the recorded pins. Do not upgrade Terraform, AzureRM or Floci simply to follow a current upstream example. An altered version needs new validation for the intended exercise.
6. Inspect the actual plan after a possible emulator restart. Missing infrastructure can coexist with Terraform state. Explain and reconcile the observed change within that lab; never delete state to hide it or call this ordinary persistence.

Keep environment switching explicit:

- Use a separate terminal for Floci and its `./tf.sh` / `./az.sh` wrappers. Do not source `private/simulator-env.sh` there or use unqualified `terraform`/`az` as substitutes.
- The current `tf.sh` always targets the sibling `lab` directory, sets its own `TF_CLI_CONFIG_FILE`, `TF_DATA_DIR` and default workspace, and calls the course Terraform binary. Changing the shell's directory does not retarget that wrapper to a new exercise.
- If a new isolated lab is needed, prepare and validate a lab-specific launcher/configuration first. Do not pretend the existing wrapper accepts a different lab. Do not run development validation against learner state or the shared learner emulator resources; isolate resource names and avoid restarting a shared active container.
- To return to custom practice, start from the mentor root in its terminal, source `private/simulator-env.sh` and repeat `check_simulator.py` for the starter. Never reuse Floci state, lock files or provider configuration in the custom lab.

## First bridge: the same workflow with AzureRM

Prerequisite: learner has completed the custom lifecycle and can explain plan, apply, no-op, state and destroy. Objectives: 2a/2b, with retrieval practice for 2d and 3a–3g. Keep the bridge optional and retain deferred status if skipped.

Use only the validated untagged RG configuration. The current example address is `azurerm_resource_group.smoke`; explain the body (`name`, `location`, empty `tags`) separately from its local emulator connection settings. Contrast `azuresim_resource_group` with the official provider resource type and compare mirror installation with registry distribution. The fake credentials and local metadata endpoint belong to this exercise; they are not production Azure configuration.

From the existing sibling `floci-local` root, teach these one at a time, after preflight:

| Command/task | Prediction and observation |
| --- | --- |
| `./tf.sh version` | Identify the actual CLI version and keep it separate from the provider version |
| `./tf.sh init -lockfile=readonly` | Explain installation and the existing provider selection/checksums; do not erase the lock on failure |
| `./tf.sh fmt -check` | Check formatting; explain any reported change before fixing it |
| `./tf.sh validate` | Check configuration validity; distinguish it from a successful remote operation |
| `./tf.sh plan` | Predict the actual additions/changes from the current state; a previous setup or restart can alter the plan |
| `./tf.sh apply` | Learner reviews and applies the expected local change |
| `./az.sh group list -o table` | Observe the same Resource Group independently of Terraform state |
| `./tf.sh plan -detailed-exitcode` | Expect 0 for no changes; 2 means changes, 1 means error. Investigate the output rather than guessing |
| `./tf.sh state list` then `./tf.sh state show azurerm_resource_group.smoke` | Inspect the binding/address and compare with the API observation; teach each command separately |
| `./tf.sh destroy` | Review that only this exercise's resources are selected; learner destroys their local RG |
| `./az.sh group list -o table` | Confirm this RG is absent; other groups may belong to other work |

This is a teaching sequence based on previously validated capability, not a report that these commands have run. Registry/cache availability and the current lock must still pass preflight. The agent automatically executes each `./tf.sh plan` step after the learner's prediction, including relevant flags, and follows the [conditional terminal-clear workflow](../.agents/skills/terraform-certification-tutor/references/LESSON_PROTOCOL.md#automatic-plans-and-terminal-output). Keep the wrapper and its verified target lab. Other assessed commands remain learner steps unless separately authorized; do not batch-execute the sequence.

Finish with a teach-back: which parts were Terraform Core, which were AzureRM, which were Floci, and why did Azure CLI provide a different observation path? A prepared, validated name/output variation can later assess transfer. Do not require a second copy of every core exercise.

## Failure handling and continuity

- Repeated tag updates on the pinned version: identify the known emulator gap, keep the basic bridge untagged, and route tag/update/drift lessons to the custom simulator. Do not add `ignore_changes` or weaken the learning outcome to conceal the problem.
- Docker/TLS/provider connection failure: development/setup work is separate from learner assessment. Preserve state/evidence and continue a suitable core lesson while the environment is repaired.
- Resource missing after restart: preserve state, inspect API and plan, and explain the documented loss. Do not stop/restart Floci casually when another exercise relies on its in-memory resources.
- Unsupported behavior: keep practical status pending; use the mapped local alternative or documentation scenario. Consult the promotion criteria in [PRACTICE_ENVIRONMENTS.md](PRACTICE_ENVIRONMENTS.md) before offering it as verified practice.

At checkpoint, record the environment (`custom-simulator`, `floci-azure`, `local-supplement`, or `docs-only`), exact lab/state paths, CLI/provider/emulator versions, endpoint/profile/config paths, last actual learner command, resource ownership, restart status (known or unknown), result and evidence. Record the Floci bridge as recommended, deferred, in progress, or completed from actual learner evidence. Keep concept mastery, execution and agent validation separate; no state/schema migration is needed to add this context to private evidence and handoff.

## Sources

- [Floci Azure Terraform setup](https://floci.io/floci-az/terraform/) — official-provider connection pattern; verify against installed versions.
- [ARM behavior and deviations](https://floci.io/floci-az/services/arm/) — persistence, authentication and deletion limits.
- [Floci Azure 0.14.0 ARM handler](https://github.com/floci-io/floci-az/blob/0.14.0/src/main/java/io/floci/az/services/arm/ArmHandler.java) — release-specific Resource Group implementation reviewed during the local tag reproduction.
- Local sibling `README.md` and `VALIDATION.md` — dated installation and executed-check summaries; private logs remain local.
