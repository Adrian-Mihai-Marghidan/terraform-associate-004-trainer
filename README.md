# Terraform Mentor for Terraform Associate (004)

Learn Terraform one question at a time. Predict what a change will do, inspect a real Terraform plan, and get feedback on your reasoning. Practice locally without an Azure subscription or cloud charges.

**[Download the complete starter ZIP](https://github.com/Adrian-Mihai-Marghidan/terraform-associate-004-trainer/releases/latest/download/Terraform-Mentor-Starter.zip)** · [Try a lesson in your browser](docs/FIRST_LESSON.md) · [See the curriculum](docs/CURRICULUM.md)

## Start the tutor

1. Extract the ZIP. Keep `terraform-certification-mentor` and `terraform-azure-simulator` side by side. On Windows, [prepare Python for checkpoints](docs/WINDOWS.md#prepare-for-guided-lessons).
2. Open **`terraform-certification-mentor`** as a project in [Codex](https://developers.openai.com/codex/).
3. Start a chat in that project and paste this prompt.

```text
Read AGENTS.md and use $terraform-certification-tutor.
Start with lesson 00.1. Ask me one question at a time and wait for my answer.
Help me set up the local labs when we reach the first practical lesson.
```

Ask for a **checkpoint** when you stop. To continue, reopen the same folder and say `Use $terraform-certification-tutor and resume my last checkpoint.`

## What you’ll practice

- **Read plans.** Suppose a teammate changes a resource group's tag. Will Terraform propose restoring it? The tutor runs the plan after your prediction and helps you interpret the result. You decide when to apply or destroy.
- **Learn by doing.** Use Terraform 1.12 with a local Resource Group simulator and five built-in labs. Compare the simulated resources with AzureRM examples.
- **Prepare for the exam.** Follow a curriculum mapped to 37 objectives, practice with original questions, and revisit mistakes. The tutor saves progress in your local `private/` folder.

**Studying on your own?** The lessons and labs are free under the [MIT license](LICENSE). Guided chat requires separate Codex access, which may have costs or limits. [Third-party terms](THIRD_PARTY.md) apply.

[Windows x64 setup](docs/WINDOWS.md) · [macOS, Linux and WSL2 setup](START_HERE.md#macos-linux-and-wsl2) · [Full guide](START_HERE.md) · [Test results](docs/VALIDATION.md) · [Project design](docs/PORTFOLIO.md)
