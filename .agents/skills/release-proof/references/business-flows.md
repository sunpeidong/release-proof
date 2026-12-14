# Business workflow examples

Pick only the checks relevant to the requested change.

| Claim | Evidence to look for |
| --- | --- |
| The new version is serving traffic | Version endpoint, deployment-to-artifact mapping, or served asset contents tied to the expected artifact. A healthy service can still be serving the previous version. |
| A user can access a changed screen | Open the real entry point with the relevant role. When an access rule changes, check the affected allowed and denied paths where you have suitable accounts. |
| A file is attached successfully | Observe a successful upload and a usable attachment from the saved record after reopening it. Check the relevant device, entry point, file type, or size if the issue was specific to one. |
| A record is saved | Submit through the normal entry point with authorized test data. Confirm the returned record identifier or another unique correlation and read back the expected business values. |
| An approval or notification reached its next step | Verify the resulting task or delivery state using the actual routing record or recipient-side status available to you. Record creation and final delivery are independent observations. |
| A calculation is correct | Verify the applicable business inputs, rule, precision, displayed result, and persisted value where relevant. State the cases covered and include a boundary case if the change affects it. |

For a write with an uncertain result, use the normal read-back or lookup path before retrying. Preserve the request or record identifier where available. If the write cannot be reconciled safely, mark the outcome pending or blocked and identify the outstanding evidence.
