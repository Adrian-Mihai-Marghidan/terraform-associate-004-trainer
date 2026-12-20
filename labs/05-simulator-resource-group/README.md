# Simulated Azure Resource Group

Default Azure lifecycle lab for lessons 01.1–01.3, with tag updates and drift used later.
Objectives: 3a–3g and 2d; provider installation supports 2a/2b, and real local drift supports 6d.
The tutor teaches these in curriculum order, one concept and one command at a time.

Terraform Core evaluates this configuration and produces genuine plans and state. The custom provider creates Resource Groups in local JSON storage; Azure is not contacted.

## Matching AzureRM example

Every simulator example in this lab must be accompanied by its AzureRM counterpart and a comparison, including commands, output and troubleshooting. Follow the [paired-example workflow](../../.agents/skills/terraform-certification-tutor/references/LESSON_PROTOCOL.md#paired-azuresim-and-azurerm-examples). The following resource excerpts illustrate the same desired Resource Group; provider requirements/configuration and Azure authentication are omitted.

Simulator resource, as used by this lab:

```hcl
resource "azuresim_resource_group" "lesson" {
  name     = "mentor-rg"
  location = "eastus"
  tags = {
    environment = "learning"
  }
}
```

AzureRM counterpart for explanation; keep this snippet in documentation:

```hcl
resource "azurerm_resource_group" "lesson" {
  name     = "mentor-rg"
  location = "eastus"
  tags = {
    environment = "learning"
  }
}
```

Both express a name, location and tags. The simulator stores the group in local infrastructure JSON; AzureRM manages it through Azure Resource Manager APIs using the selected subscription and authentication. [AzureRM resource reference](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/resource_group), [AzureRM provider](https://registry.terraform.io/providers/hashicorp/azurerm/3.117.1).

| Lesson element | Simulator | AzureRM counterpart |
| --- | --- | --- |
| Provider package source | `terraform.local/learning/azuresim` | `hashicorp/azurerm` |
| Plan command | `terraform plan` in the simulator root | `terraform plan` in a separately configured AzureRM root |
| State inspection | `terraform state show azuresim_resource_group.lesson` | `terraform state show azurerm_resource_group.lesson` |
| ID expression | `azuresim_resource_group.lesson.id` | `azurerm_resource_group.lesson.id` |

The command structure and Terraform expression rules carry over. Actual plan details and provider behavior must be checked for the chosen AzureRM version; this comparison reports no Azure execution. Floci execution remains a separate optional exercise.

## Prepare

Complete [simulator setup](../../docs/SIMULATOR_INTEGRATION.md) from the mentor root.
On Windows use [PowerShell activation and checks](../../docs/WINDOWS.md#open-a-practice-terminal), then continue at First workflow. In each new Bash or Zsh terminal, run separately.

```bash
source private/simulator-env.sh
python3 scripts/check_simulator.py labs/05-simulator-resource-group
cd labs/05-simulator-resource-group
```

## First workflow

Predict each command, inspect actual output, and explain what changed. The agent runs each plan automatically after your prediction and clears prior terminal output when it is no longer useful; you run the other commands. See the [lesson workflow](../../.agents/skills/terraform-certification-tutor/references/LESSON_PROTOCOL.md#automatic-plans-and-terminal-output).
This list is a reference for several lesson turns, not a request to run it all at once.

```bash
terraform init
terraform fmt -check
terraform validate
terraform plan
terraform apply
terraform state list
terraform plan
```

Expected signs: provider azuresim 0.1.2 installed from the local mirror; a plan to create one Resource Group; address `azuresim_resource_group.lesson`; no changes on the repeated plan.
These are expectations until actual execution is observed. Record agent-run plans separately from learner commands and explanations.

Inspect the separate simulated infrastructure:

```bash
simctl list --storage "$PWD/.simulator/infrastructure.json"
```

`terraform.tfstate` records Terraform's bindings and last observations.
`.simulator/infrastructure.json` records the objects managed by the simulator.
Never edit Terraform state JSON by hand.

## Later update and drift exercises

For an ordinary desired-state update, edit `environment = "learning"` to `environment = "practice"` in `main.tf`, predict and review the agent-run plan, then run apply as a separate step. Tags update in place.

For a controlled out-of-band change, leave the configuration alone and use:

```bash
simctl set-tags --storage "$PWD/.simulator/infrastructure.json" --name mentor-rg --tags '{"environment":"external"}'
terraform plan
```

Terraform reads the changed storage through the provider and plans to restore configured tags.
Later compare this with `terraform plan -refresh-only`: it proposes recording observed drift in state, without changing the simulated resource. Review plans before applying.

### Windows tag change

For the external change above, use this PowerShell command on Windows instead of the Bash JSON example. The `--%` marker passes the remaining quoted JSON directly to the Windows executable.

```powershell
simctl set-tags --storage "$PWD\.simulator\infrastructure.json" --name mentor-rg --% --tags "{\"environment\":\"external\"}"
terraform plan
```

In Azure, the comparable external action is editing the group's tag in the portal. The next normal plan with AzureRM reads the new value through Azure's API. The exercise here changes only the simulator file.

## Cleanup

```bash
terraform destroy
simctl list --storage "$PWD/.simulator/infrastructure.json"
```

The simulated Resource Group should be removed. Terraform state and the empty simulator store/lock may remain on disk.

## Independent practice and troubleshooting

Choose a new name and tag, edit the configuration yourself, predict and interpret the agent-run plan, then apply and explain the result.
A changed name or location requires replacement in this provider.
Try an invalid name containing a slash, observe the diagnostic, and repair it.

## Boundaries

This provider supports only `azuresim_resource_group` with name, location, tags, and a computed ID. Its familiar arguments are a limited AzureRM-style subset. Provider names, source address, IDs, diagnostics, and location validation differ from AzureRM. `features {}`, authentication, other Azure resources, data sources, and import are unsupported.

The dedicated CLI mirror allows only this custom provider. Always run startup checks, and never substitute the real AzureRM provider.
Agent validation uses a dedicated fixture in a disposable private copy; this learner folder has not been applied by the agent.
