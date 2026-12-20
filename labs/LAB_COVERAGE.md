# Lab coverage and boundaries

The required default Azure lifecycle lab is `05-simulator-resource-group`, using real Terraform 1.12.x and the distinct local azuresim provider.
The five original built-in configurations are supplemental. Each root has independent Terraform state; simulator roots also have separate infrastructure JSON.
Use [PRACTICE_ENVIRONMENTS.md](../docs/PRACTICE_ENVIRONMENTS.md) for lesson-by-lesson advice. Optional Floci Azure practice lives outside these roots and must not change the simulator-only starter contract.
Every simulator example, including prepared lesson variants, requires a corresponding AzureRM example and comparison in the teaching response. This explanatory pairing does not claim Azure execution or require a second lab; follow the [lesson protocol](../.agents/skills/terraform-certification-tutor/references/LESSON_PROTOCOL.md#paired-azuresim-and-azurerm-examples).

| Folder | Lesson | Demonstrates | Does not establish |
| --- | --- | --- | --- |
| 05-simulator-resource-group | 01.1–01.3; later 02.1/05.3 | Provider installation, real CLI/state lifecycle, persistent simulated groups, tag update, external storage drift | Azure APIs, full AzureRM compatibility, data sources/import, remote locking, HCP |
| 00-first-run | Supplement to 01.1–01.3 | Built-in value lifecycle | Required Azure practice or external object drift |
| 01-variables | Supplement to 03.1/04.3 | Inputs, locals, outputs, validation | Provider secrets or cloud connectivity |
| 02-for-each | Supplement to 03.2–03.3 | Collections, stable keys, addresses | Real Azure replacement semantics |
| 03-modules | Supplement to 06.1 | Child scope and composition | Registry/Git resolution |
| 04-terraform-test | X.1 | Optional plan-only assertions/expected failure | Cloud integration or exam mastery |

The Resource Group integration and all five supplemental configurations have current agent runtime validation here; see [VALIDATION.md](../docs/VALIDATION.md).
Follow curriculum order; listed capabilities do not imply completed lessons.

## Optional Floci Azure comparison

After learner completion of 01.3, recommend one bridge during 02.1 using [FLOCI_INTEGRATION.md](../docs/FLOCI_INTEGRATION.md). A sibling `../floci-local` may contain the independent installation; it is not bundled or automatically ready in a fresh mentor clone.

The recorded Terraform 1.12.2 / AzureRM 3.117.1 / Floci Azure 0.14.0 combination passed untagged Resource Group create/read/no-op/destroy and independent Azure CLI inspection. Resource Group tags failed and caused repeated update plans. Upstream documents loss of ARM resources on restart; restart recovery was not locally tested. Use the custom simulator for tag updates and controlled drift.

Floci data sources, import, replacement, aliases, modules, additional resources and remote backend/locking behavior have not been validated as local exercises. They are candidates governed by the routing guide's promotion criteria, not coverage supplied by this package. No learner competence follows from installation checks.

## Later exercises

- Provider aliases, repetition, dependencies, and modules: prepare Resource Group variants; built-in examples supplement concepts.
- Resource references: use simulator groups. Data sources remain unsupported; use an explicit separate verified local-only exercise and its own safe provider setup.
- Drift: change actual infrastructure with simctl while preserving configuration/state, then refresh.
- Import: unimplemented in azuresim; verify a separate resource's import support or record conceptual-only coverage.
- Remote locking/backends: documented scenarios first; the simulator file lock does not prove remote Terraform locking.
- Secrets: fictional values and actual 1.12/provider support; simulator secret-specific features are unimplemented.
- HCP: current official documentation/scenarios; live account work only on request.

Read [SIMULATOR_INTEGRATION.md](../docs/SIMULATOR_INTEGRATION.md) before practice.
Do not use mocks as evidence of real APIs/backends or configuration edits as evidence of external drift.
