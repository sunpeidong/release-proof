---
name: release-proof
description: Verify a software release or business workflow using test results, live version evidence, and observed behavior. Use when asked whether a fix is live, whether a release is ready, what was actually tested, or what remains before accepting a change.
---

# Release Proof

Turn the requested release or acceptance scope into observable checks. Report the outcome in the user's language, with enough evidence for someone else to follow it.

1. **Identify the target.** Resolve the requested environment and candidate version using the owning system or deployment record. Use the build ID, full commit SHA, artifact digest, or platform revision that actually identifies that target. Resolve each affected component separately if its version differs. If the running version cannot be confirmed, report the uncertainty and continue with independent checks.
2. **Match each claim to evidence.** For code or CI, inspect the command outcome or the run for the candidate revision. For a deployed feature, observe the changed behavior in the requested surface and role. A rendered form covers rendering. A claimed save, upload, or downstream approval needs its own observed result. For business workflows, consult [the workflow examples](references/business-flows.md).
3. **Collect the checks within scope.** Use project tooling and the authorized environment. Prefer read-only evidence for production checks. A test that changes real records, sends notifications, or triggers approvals needs the corresponding authorization. When access is unavailable, use an allowed test environment where helpful and label it clearly. Where the target uses multiple surfaces, report each relevant surface individually and distinguish emulation from a physical device.
4. **Report the claim and the gap.** Mark each required check as passed, failed, blocked, or pending. Include what was observed, where, and the artifact, run, source record, or command that supports it. If a failure already exists on the baseline, record the matching evidence on both versions. Keep unresolved checks visible and name the smallest step that would close each material gap. State release or verification scope precisely.

For a repeatable Markdown report, use the bundled [evidence reporter](references/evidence-format.md). It checks that each observation matches its required target and time window. The input must still come from actual observations. Use a short chat summary when no persistent report is needed.
