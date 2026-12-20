# First lesson · What should exist?

**Lesson 00.1 · Objectives 1a and 1b**

You can do this exercise in your browser. No installation, account, or Azure access is required.

A team wants its development resource group to have the tag `environment = "dev"`. You could sign in to a portal and change it by hand. With **Infrastructure as Code**, you describe the intended result in a file the team can review.

Here is the relevant part of that file.

```hcl
tags = {
  environment = "dev"
}
```

That is the **desired state**. Suppose Terraform already manages this group and a teammate changes the tag to `"test"` in the portal. The file still says `"dev"`.

## Make a prediction

You run a normal `terraform plan`. Assume Terraform can read the group, the tag can change in place, and Terraform manages that tag. Which result do you expect?

1. Terraform changes the tag immediately.
2. Terraform proposes changing `"test"` back to `"dev"`.
3. Terraform rewrites the file to say `"test"`.

<details>
<summary>Check your prediction</summary>

**2.** Terraform reads the current tag, compares it with your configuration, and proposes an update. A simplified plan would look like this.

```text
~ "environment" = "test" -> "dev"

Plan: 0 to add, 1 to change, 0 to destroy.
```

The left side shows what Terraform observed. The right side shows what the configuration requests. The tag stays at `"test"` until someone applies a change.

This difference between a managed resource and the configuration is called **drift**. A plan lets the team catch it and decide whether the file or the resource should change.

</details>

## Change the story

Your teammate confirms that `"test"` was intentional. What would you change before running another plan?

<details>
<summary>Compare your reasoning</summary>

Change the tag in the configuration to `"test"` and review the new plan. If everything else matches, Terraform should propose no resource changes. The team can now review the updated intent in version control.

</details>

**Remember** the configuration describes what you want, the plan previews the difference, and an approved apply carries out the planned changes.

Continue with [lesson 00.2 in the curriculum](CURRICULUM.md) or [try a first local plan](../START_HERE.md).
