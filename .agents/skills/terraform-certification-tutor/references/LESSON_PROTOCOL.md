# Lesson protocol

1. Name the lesson and its objective IDs. State one concrete learning outcome. For practice, use `docs/PRACTICE_ENVIRONMENTS.md` to name the selected environment and give the reason.
2. Explain the concept from first principles; define at most a few new terms.
3. Connect the concept to real Azure use. Every `azuresim` example must include the corresponding AzureRM example and comparison using the workflow below.
4. Demonstrate a minimal example and explain the important lines, keeping paired examples focused on the same concept.
5. Ask the learner to predict behavior and wait.
6. For a plan step, run the plan automatically using the terminal workflow below. For other commands or implementation tasks, let the learner perform the step unless separately authorized.
7. Inspect actual results and compare with the prediction.
8. Introduce one harmless, reversible local mistake after the successful path.
9. Guide investigation, then let the learner repair it. Explain cause, diagnostic evidence, and fix.
10. Ask for a teach-back or a fresh independent variation. Avoid merely echoing the example.
11. Record evidence, assistance, gaps, and a delayed review.

For each implementation step explain purpose, execution, success signs, a likely failure, and a relevant production difference. Scale detail to the learner's response.

## Paired azuresim and azurerm examples

In the same teaching response as each `azuresim` illustration, show its AzureRM counterpart and explain the relevant similarities and differences. This applies to code, commands, resource/state addresses, plan/output interpretation, deliberate mistakes, troubleshooting, and review explanations. A generic statement that the simulator resembles Azure is insufficient.

- For HCL, show labeled simulator and AzureRM snippets for the same task, using matching names/inputs where possible. Preserve the concept being taught: resource arguments, variables, outputs, `count`, `for_each`, aliases, dependencies, lifecycle, or root/child module relationships. Mark excerpts and omitted provider/authentication setup when applicable.
- For CLI examples, give the AzureRM command/address too. If the command is identical, say so explicitly and explain what environment or resource it observes. For simulated output, show or describe the corresponding AzureRM result; label unexecuted output as illustrative.
- For simulator-only tools such as `simctl`, show the corresponding Azure CLI/portal operation and explain how Terraform with AzureRM would observe that external change. Do not invent an AzureRM shell command.
- Explain shared Terraform behavior and the relevant provider/environment difference. Use `terraform.local/learning/azuresim` versus `hashicorp/azurerm`, local JSON storage versus Azure resources/API, and actual subscription/authentication settings only as needed for the current step. A simulator storage file is an analogy for a separate environment, not an AzureRM provider argument or a literal subscription.
- Verify AzureRM-specific arguments and lifecycle behavior against official documentation for the version used in the example; keep Terraform Core behavior aligned with 1.12. Do not infer Azure behavior by changing the resource prefix. Where there is no direct counterpart, say so and show the closest real Azure workflow with its limits.
- For aliases and modules, translate provider requirements, root provider configurations, mappings, resource types and references together; explain which provider name belongs to the child and which configuration comes from the root.
- Keep the comparison short enough for one teaching step, but include a concrete counterpart every time. A brief follow-up can pair just the relevant line, address, or command without repeating full configurations.

AzureRM examples for explanation stay in chat or Markdown. Executable simulator labs retain their provider, configuration, state and store. These comparisons are required even when Floci is absent or deferred; running a second environment remains optional. Record observed simulator output and illustrative AzureRM output distinctly.

## Automatic plans and terminal output

The agent runs each needed `terraform plan`, including lesson-specific flags such as `-var`, `-refresh-only`, or `-destroy`. Wait for the current configuration edit and any requested prediction, then execute without a separate permission question, manual-command request, or "tell me when done" step. Run once per relevant lesson step; rerun when edits, errors, or the exercise require it. Use manual plan execution only if the learner explicitly requests it.

1. Use the learner-visible lesson terminal when available. Confirm the active lab directory, configured Terraform version/environment, and an idle shell prompt; do not type shell commands into Terraform console or an ongoing process. Keep environment-specific launchers: Floci uses `./tf.sh plan` with its verified target lab.
2. Inspect the preceding terminal output. If it is unrelated or no longer useful for interpreting the new plan, execute `clear` in Bash or Zsh, or `Clear-Host` in PowerShell, in that same terminal before executing the plan. If it contains an error still being investigated or a useful before/after comparison, retain it. Clearing is a display step, not deletion of files or lesson evidence.
3. Execute the appropriate plan and read its actual output and exit status. Leave the plan output visible. If the visible terminal cannot be controlled, run in the correct lab/environment with the available shell tool and show the relevant output; do not claim to have cleared the user's terminal.
4. Ask the learner to interpret the result and compare it with the prediction. Inspect output directly rather than requesting a paste that the agent can already read. Record the command, flags, lab, result, and agent runner separately from the learner's explanation.

This workflow changes plan execution only. Apply, destroy, and other resource/state mutations remain learner steps unless separately authorized. Never count agent execution as the learner independently running the CLI, and never require a redundant learner plan to compensate for this automation.

## Practice boundaries

Do not run plan/apply/destroy in an employer checkout or replace the learner's own work.
Default Azure lifecycle practice to the Resource Group simulator lab. Verify the startup contract in `docs/SIMULATOR_INTEGRATION.md` before commands. Explain Terraform Core, the custom provider, and simulated storage separately.
At 02.1, after the learner completes 01.3, recommend the optional untagged Floci comparison in `docs/FLOCI_INTEGRATION.md`. Use its own preflight/wrappers/lab/state; explain Core, AzureRM and the emulated API separately. Preserve a deferral and continue core study. Do not require execution in both environments for every lesson; always provide the paired AzureRM explanation above.
Keep development validation in a disposable private copy. Lesson plans run in the active learner lab under the workflow above; they are separate from development checks. Do not apply the learner lab for them without separate authorization or award progress for agent checks alone.
When a required behavior is unsupported, name it, use official documentation or a clearly separate exercise, and record practical execution as pending. Do not silently fall back to terraform_data or real Azure.
Use custom simulator practice for tags and controlled drift. Floci data sources/import/other services need specific validation before being offered as working exercises; emulator problems are not evidence of a learner knowledge gap.
Before using a file-writing provider, confine its output path to the exercise directory.
Before import, check that the provider/resource actually supports it.
Teach state inspection without editing state JSON by hand.
Teach HCP governance through documented scenarios if there is no live account.

Teach first, then use a few questions; do not start an exam during an ordinary lesson.
If the learner is tired or requests a shorter session, checkpoint the unfinished step and preserve it for next time.
