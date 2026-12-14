# Evidence reporter

Run this from the project root with Python 3.9 or later.

```sh
python3 .agents/skills/release-proof/scripts/report.py examples/erp-upload.json
```

Pass a local JSON document with these fields.

| Field | Meaning |
| --- | --- |
| `title` | Name of the release or acceptance review. |
| `since` | Optional earliest accepted observation timestamp. Use an ISO 8601 timestamp with a time zone. |
| `checks` | Nonempty list of required checks. Each check has a unique `id`, a `label`, and a nonempty `scope` object. |
| `observations` | List of evidence. Each observation has a `check` matching a check ID, a nonempty `scope`, an `observed_at` timestamp with a time zone, an `outcome` of `pass`, `fail`, or `blocked`, and a concise `source` with the evidence reference and observed result. |

Scope keys and values are strings. Use keys such as `environment`, `revision`, `surface`, `component`, or `role` wherever omitting them could make evidence apply to the wrong target. Each declared check key must match the observation exactly. Additional scope keys are allowed. Express each required role or surface as a separate check if they must pass independently.

For each check, the newest in-scope observation in the time window decides its result. Conflicting outcomes at the same latest timestamp require review. Missing evidence stays pending. The reporter compares the supplied observations and does not contact the application.

The report goes to standard output. Exit codes are **0** for all passed, **1** for any failed check, **2** for a pending or blocked review without failures, and **3** for invalid input. Add `--lang zh` for a Chinese Markdown report.
