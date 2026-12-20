# Session handoff

Last updated: not started.
Timezone: Europe/Bucharest.
Current lesson: 00.1 — Desired state and IaC.
Objective IDs: 1a, 1b.
Actual CLI version: not checked.
Plan workflow: agent runs lesson plans automatically after any prediction; run `clear` first when earlier terminal output is no longer useful. Preserve useful errors/comparisons and record learner interpretation separately.
Last agent-run lesson plan: not run; record command/flags, lab path, actual result, and any pending interpretation when executed.
Example workflow: always pair each azuresim example with its AzureRM counterpart and explain relevant similarities/differences; keep explanatory snippets separate from simulator execution, regardless of optional Floci availability.

## Last verified result

No learner results yet. Repository examples do not count as learner execution.

## Pending work

Verify the local environment and required sibling simulator setup, observe Codex instruction/skill discovery, and begin the first explanation. Before CLI practice, read `docs/SIMULATOR_INTEGRATION.md` and run simulator startup checks.
All curriculum objectives remain unassessed.
Before selecting practice, consult `docs/PRACTICE_ENVIRONMENTS.md`. Custom simulator is the core default; recommend the separate optional Floci bridge at 02.1 after learner completion of 01.3.

## Next single action

Explain desired state and Infrastructure as Code, then ask one prediction question.

## Known errors, due reviews, unanswered questions

None recorded. Record actual findings here; do not infer them from prior professional work.

## Simulator continuity

Default learner Azure lifecycle lab: `labs/05-simulator-resource-group`.
Provider: `terraform.local/learning/azuresim`, version 0.1.2.
Implementation path: sibling `../terraform-azure-simulator`; verify it exists.
Installation record: `private/SIMULATOR_SETUP.json`, initially absent.
Lab infrastructure store: `labs/05-simulator-resource-group/.simulator/infrastructure.json`.
Lab Terraform state: `labs/05-simulator-resource-group/terraform.tfstate`.
Agent validation and learner execution are separate. Preserve state, storage, learning records, and private backups across sessions.

## Environment advice and optional Floci continuity

Selected route: conceptual lesson 00.1; custom simulator for first CLI lifecycle.
Floci bridge: not yet due; no learner completion or local installation assumed.
When selected, read `docs/FLOCI_INTEGRATION.md` and record the separate lab/state paths, CLI/provider/emulator versions, endpoint/profile/config paths, resource ownership, restart status and last actual learner command. Preserve any deferral; do not block core advancement on Floci setup.
