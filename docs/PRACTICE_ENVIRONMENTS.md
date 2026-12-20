# Choosing a practice environment

Decision recorded 2026-10-10. Keep Associate 004 and Terraform 1.12 as the course target.
Use the custom simulator for the core Azure-style lifecycle lessons. Recommend Floci Azure as a separate, optional execution comparison after the first complete workflow, normally during lesson 02.1. Use purpose-built local exercises or official scenarios for gaps. Do not require execution of every lesson in both environments or make emulator development a prerequisite for learning.

Every `azuresim` example must still include its AzureRM counterpart and explain the relevant differences, whether or not Floci is available or selected. Follow the [paired-example workflow](../.agents/skills/terraform-certification-tutor/references/LESSON_PROTOCOL.md#paired-azuresim-and-azurerm-examples); keep illustrative AzureRM snippets in chat/Markdown and preserve executable simulator labs.

## What each environment teaches

| Environment | Execution path | Best use | Boundary |
| --- | --- | --- | --- |
| Custom simulator | Real Terraform CLI → `terraform.local/learning/azuresim` → persistent infrastructure JSON | Predictable lifecycle, tags, replacement, state, controlled drift; Resource Group variants for language and modules | Only `azuresim_resource_group`; no Azure APIs, data sources, import, or other Azure services |
| Floci Azure (`floci-az`) | Real Terraform CLI → official `hashicorp/azurerm` → local emulated Azure APIs; Azure CLI observes the same emulator | Transfer a familiar workflow to official provider configuration and API-backed resources; compare Terraform with an independent CLI read | Partial Azure emulation; the installed versions have known Resource Group tag and restart limitations |
| Supplemental local labs | Real Terraform CLI → built-in or separately verified local providers | Isolate language features and cover capabilities missing from the two environments | Each exercise proves only its implemented behavior; `terraform_data` does not model external Azure infrastructure |
| Official documentation/scenarios | Current official sources, using Terraform 1.12 semantics | Remote backend/locking, HCP, secrets, and unsupported service behavior | Conceptual assessment does not establish live execution |

Terraform Core is real in both simulator and Floci practice. Provider/resource syntax and the managed environment differ. In the custom simulator, `simctl` changes infrastructure JSON; in Floci, Azure CLI or REST addresses the emulated API. Terraform state remains a separate record in both. Neither environment proves production Azure permissions, networking, reliability, or service fidelity.

## Evidence that controls the recommendation

The table summarizes the October 2026 comparison. For the current 0.1.2 starter, including Windows build status, see [validation](VALIDATION.md).

| Capability | Custom simulator 0.1.1 | Floci Azure 0.14.0 + AzureRM 3.117.1 |
| --- | --- | --- |
| Basic Resource Group lifecycle | Agent-validated create/read/no-op/delete with Terraform 1.12.2 | Agent-validated untagged create/read/no-op/delete with Terraform 1.12.2 |
| Tags, update, drift | Agent-validated in-place tag updates, external tag/deletion changes, normal/refresh-only plans and reconciliation | Resource Group tags lost on create/update; repeated plans propose restoring them. Do not use for normal tag/update/drift teaching |
| Replacement | Name replacement executed; name/location replacement is the provider contract | Not locally validated; do not infer it from creation success |
| Continuity | Persistent infrastructure JSON, separate from state; preserve both | Upstream ARM documentation says Resource Groups are in memory and disappear on restart, even with persistent storage enabled; restart recovery was not exercised locally |
| Data sources/import | Unimplemented | Candidate exercises only; no local validation yet |
| More Azure resources, remote backends | Unimplemented | Upstream lists broader capabilities, but no local lesson evidence establishes them |

Custom simulator evidence: [VALIDATION.md](VALIDATION.md) and [supported contract](SIMULATOR_INTEGRATION.md). Floci evidence: the independently prepared sibling `../floci-local/VALIDATION.md`, including its tag recheck, and `../floci-local/README.md`. Those optional local files are not distributed with this mentor; if absent, do not claim a ready local Floci installation. [FLOCI_INTEGRATION.md](FLOCI_INTEGRATION.md) preserves the relevant scope and procedure here.

Upstream references: [Floci Terraform guide](https://floci.io/floci-az/terraform/), [ARM behavior and intentional deviations](https://floci.io/floci-az/services/arm/), and [0.14.0 ARM implementation](https://github.com/floci-io/floci-az/blob/0.14.0/src/main/java/io/floci/az/services/arm/ArmHandler.java). Upstream support is a reason to investigate, not proof that our pinned combination passes a lesson.

## Lesson-by-lesson routing

The primary route preserves curriculum order. A proposed variant is prepared and agent-validated in a disposable lab when reached; its presence in this table does not mean that lab or learner work is complete.

| Lesson | Objectives | Primary environment and method | When Floci adds value |
| --- | --- | --- | --- |
| 00.1 | 1a, 1b | Conceptual desired-state/IaC explanation and prediction | No execution or installation needed |
| 00.2 | 1c | Explain Core/provider responsibilities; illustrate both execution paths | Brief architecture comparison only |
| 01.1 | 3a, 3b, 3c, 3g | Custom starter: files, init, fmt, validate, with startup checks | Defer until the first workflow is understood |
| 01.2 | 3d, 3e | Custom starter: predict plan, apply, verify unchanged plan; explain saved plans | Defer; use a stable first example |
| 01.3 | 2d, 3f | Custom starter: inspect address/state, destroy, explain remaining files | After this lesson, recommend one optional bridge at 02.1 |
| 02.1 | 2a, 2b | Inspect custom provider requirements, filesystem mirror, version selection, lock file | Recommended bridge: official AzureRM provider, registry installation and lock, untagged RG lifecycle, independent Azure CLI read |
| 02.2 | 2c | Prepare custom aliases with separate stores and explicit provider selection | Extra Floci subscription/alias behavior needs separate validation; not part of the bridge |
| 03.1 | 4c | Custom RG tags via variables/locals/outputs; built-in variables lab supplements scope | Optional name/location/output variation only after validation; avoid tags |
| 03.2 | 4d | Terraform console and built-in collection examples | No additional service behavior needed |
| 03.3 | 4e | Prepare custom count/for_each RGs; supplemental collection lab | Optional untagged multi-RG transfer exercise after validating addresses/lifecycle; no need to duplicate core practice |
| 04.1 | 4a, 4b | Custom references; separately verified `local_file` resource/data-source exercise for lookups | Candidate RG data-source lookup after validation; otherwise keep the separate local exercise |
| 04.2 | 4f | Custom dependencies and name replacement; distinct names for create_before_destroy | Parent/child or AzureRM replacement examples require validation; neither emulator establishes real Azure containment behavior |
| 04.3 | 4g | Local input validation and prepared precondition/postcondition/check examples | No Floci dependency for this language lesson |
| 05.1 | 6a | Inspect custom state; distinguish configuration, Terraform state and infrastructure JSON | Compare local Terraform state with API-visible RGs; explain restart limitation without presenting it as successful persistence |
| 05.2 | 6b, 6c | Official backend configuration and concurrency scenarios | Do not recommend an emulated Azure Blob backend until state I/O, actual locking/contention and recovery are validated |
| 05.3 | 6d | Custom `simctl` tag drift/deletion, normal vs refresh-only, reconciliation; separate moved/removed variants | Do not use current Floci for tag drift. API deletion/recreation is a candidate only after independent validation |
| 06.1 | 5a, 5b, 5c | Prepare custom RG module/provider passing; bundled module lab supplements scope | Optional untagged module transfer after validation, if it adds learning value |
| 06.2 | 5d | Local/Git/registry module source and version examples | No emulator needed to explain module distribution |
| 07.1 | 4h | Fictional-value local exercises and Terraform 1.12 documentation; validate provider-specific features | Floci Key Vault is not HashiCorp Vault and does not prove ephemeral/write-only support or secret security |
| 08.1 | 7a, 7b | Custom state inspection; separate verified import-capable resource for import | Candidate: create untagged RG via Azure CLI, import using AzureRM and verify matching state/no-op; validate first |
| 08.2 | 7c | Harmless local errors and scoped diagnostic logs | Optional later troubleshooting: distinguish Terraform, provider, TLS, endpoint and emulator failures; known tag bug is instructor context, not a beginner assessment |
| 09.1–09.3 | 8a–8d | Official HCP scenarios; account exercise only if requested | Neither environment implements HCP runs, governance or hosted workspace behavior |
| 10.1 | all | Pick the environment matching the assessed gap and verified exercise | Use Floci only if provider/API transfer is the gap; no blanket repetition |
| 11.1 | all | Original timed practice and per-domain review | No running emulator needed for the conceptual assessment |
| X.1 | extension | Existing optional plan-only Terraform test lab | Floci integration tests would be a separate extension |
| X.2 | extension | Optional engineering after core study or at learner request | Broader Azure resources, SDK/service behavior and CI are useful candidates, one verified resource/operation at a time |

## How the trainer should advise the learner

1. Read private continuity and select the next curriculum lesson. Consult this table and [LAB_COVERAGE.md](../labs/LAB_COVERAGE.md) before choosing commands.
2. State the choice, reason and relevant boundary in one or two sentences. Example: “For this drift lesson, use our custom simulator: we have verified external tag changes and Terraform reconciliation. The installed Floci version loses Resource Group tags.”
3. For custom practice, follow [SIMULATOR_INTEGRATION.md](SIMULATOR_INTEGRATION.md). For a Floci comparison, follow [FLOCI_INTEGRATION.md](FLOCI_INTEGRATION.md). Keep configuration, provider installation, state, and infrastructure ownership separate.
4. After the learner completes 01.3, proactively recommend the Floci bridge during 02.1. Explain the transfer value; let the learner defer it without blocking core advancement. Do not repeatedly offer a deferred bridge in every lesson; retain the preference in private continuity.
5. If Floci is absent, broken, or incompatible with the intended operation, explain the specific limitation and continue the mapped primary lesson. Prepare a separate exercise when the core objective needs an unsupported capability. Do not make the learner debug Docker, certificates, emulator code, or provider engineering to progress.
6. Teach one prediction/command/observation at a time. Agent validation proves the example, while learner execution and explanation establish learning evidence.

Do not silently change providers inside an existing state, copy state between the two environments, relax the custom starter guard to admit AzureRM, or use real Azure as a fallback. A request to use Floci does not authorize live cloud provisioning. Preserve practical work as pending when only concepts were covered.

## When to expand Floci use

Before promoting a candidate exercise, the development agent must establish the exact intended behavior in a separate disposable environment/state. Record CLI/provider/emulator versions and image digest, configuration, commands, observed outputs, expected state/address behavior, repeated no-op where applicable, independent API inspection, and cleanup. Validate the particular lookup/import/replacement/drift operation; simple resource creation is insufficient.

| Candidate | Minimum operation-specific evidence |
| --- | --- |
| Resource Group data source | Create an untagged RG outside Terraform; lookup by name; compare ID/location with Azure CLI; show repeatable read/no-op and a missing-object diagnostic; clean up |
| Resource Group import | Create an untagged RG with Azure CLI; import its full ID into fresh state; inspect the binding/attributes; match HCL to get a no-op plan; destroy and confirm absence via CLI |
| Storage account/dependency lab | Verify intended fields round-trip through create/read/update/no-op/destroy and dependency ordering; confirm cleanup through API. For a Blob exercise, independently verify uploaded/downloaded bytes; document restart behavior separately |
| API deletion/drift | Delete a disposable API object without modifying Terraform configuration/state; observe the refresh and recreation plan, reconcile, and confirm a no-op |

For a remote-backend proposal, additionally test state write/read, concurrent lock contention, release/recovery and emulator-restart persistence. A working Blob API or container is insufficient evidence of Terraform backend semantics. Provider endpoint configuration does not configure Terraform's backend.

Keep failed results and limitations visible. A tag fix requires create, read, update, unchanged plan, external tag drift and reconciliation checks before moving tag lessons. A persistence claim requires an actual restart/recovery test with state and infrastructure observed separately. Record versions rather than silently upgrading the course to follow newer upstream examples.

Update this routing guide, [FLOCI_INTEGRATION.md](FLOCI_INTEGRATION.md), and coverage records only to the extent supported by the new evidence. Broadening Floci is optional; maintaining the custom simulator's small reliable teaching contract remains useful.
