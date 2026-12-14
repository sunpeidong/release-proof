# Release Proof

**Tell what actually passed before you accept a release.** Release Proof is an Agent Skill for checking the current version, user-visible behavior, and business outcomes. It comes with a Markdown reporter that matches each observation to the expected environment, revision, surface, and role.

**中文｜** 用 Codex 验收 ERP、后台系统或普通 Web 应用。查部署版本，记录页面和权限的实际表现，按需核对保存、上传回读和审批送达。报告会标明每项证据的适用范围，以及还缺哪些检查。

## Use in Codex

Open this folder as a Codex workspace and start a new session. To add the skill to another repository, copy [.agents/skills/release-proof](.agents/skills/release-proof/) into that repository's `.agents/skills/` directory. Start a new session in that repository.

> 用 $release-proof 验收这次采购入库附件修复。确认部署版本，检查采购角色能否看到上传入口，分别报告上传、保存和重新打开的证据。生产环境只读检查。

Replace the workflow and scope with your own. Codex uses the project tools and access already available for the review. The optional reporter runs locally without installing a package.

## Reproduce the demo

Run from the project root with Python 3.9 or later.

```sh
python3 .agents/skills/release-proof/scripts/report.py examples/erp-upload.json --lang zh
```

The fictional example has two passes, one pending check, and one blocked check. A successful upload in staging leaves the production upload pending. A simulated mobile run leaves the physical device check dependent on access to the actual device. The CLI exits with code 2 for this partial review.

See the [sample report](examples/erp-upload-report.md) and [evidence input format](.agents/skills/release-proof/references/evidence-format.md).

## Acknowledgements

Inspired by [Superpowers' verification-before-completion](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion). Release Proof provides its own workflow and reporter. [MIT license](LICENSE).
