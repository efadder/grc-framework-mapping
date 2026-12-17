# Compliance as Code

**Can a passing control still have insufficient evidence?**

![Sample outcomes](preview.svg)

Evaluate a versionable JSON policy pack against four fictional control assertions. Join results to a ten-objective crosswalk for CIS Controls, NIST CSF, ISO/IEC 27001 and SP 800-53. Age, type and scope are evaluated separately from control performance.

[Guia em português](GUIA.md) · [Before](examples/input.json) · [Retest](examples/retest.json) · [Measurement code](impact.py)

## Impact and retest

Fresh recovery evidence and a fictional logging measurement of 96% meet the example thresholds. Configuration evidence is still missing, leaving one objective under review.

| Measure | Before | Retest |
|---|---|---|
| Assertions satisfied | 1 | 3 |
| Failed assertions | 1 | 0 |
| Assertions awaiting evidence | 2 | 1 |

**Decision rule.** Separate measured failures from missing evidence. Preserve the same scope, criteria and population across both assessments.

Run the following from the repository root with Python 3.11 or later. The core demo uses the standard library and synthetic inputs. No sign-in or package installation is needed.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

Open `local/retest/index.html` to inspect the differences, owners and next actions. The accompanying `comparison.json` contains both input hashes, the measures, the changed records and the complete second evaluation. Hold and review outcomes can be expected in a successful test.

### Repeat with your own scenario

Supply a dated assessment, explicit scope, owners, controls from mapping.csv and evidence by control ID. LOG-01 uses percentages from 0 to 100. Numeric types must match the rule.

Copy both samples to a private working directory. Retain the same identifiers and scope, change one assumption and run the command below from this repository. The paths are examples for files in the ignored `local/` directory.

```sh
python retest.py --before local/before.json --after local/after.json --out local/review
```

Keep the same assessment scope and ordered rules. Rows match by exact decision subject. A renamed or missing subject requires reconciliation. A changed status alone cannot establish remediation. The command exits 0 after generating a comparison or 2 on an input or execution error. Only consume output from a successful run. Files are replaced individually, so an interrupted run may leave different generations in the folder.

## Decision experiment

**Can recent evidence already be invalid?** An MFA record collected nine days ago meets the 30-day age rule. A shorter validity period, a different scope or an empty source still requires review.

| IAM evidence | Decision | Reason |
|---|---|---|
| Original | CLEAR | Assertion met |
| Another scope | REVIEW | Evidence outside assessment scope |
| Expires today | REVIEW | Evidence expired |
| No source | REVIEW | Missing evidence |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Inspect a single run

```sh
python experiment.py
python run.py
```

Open `local/index.html` in a browser. Filter by outcome, search the evidence and expand a decision to see its owner and next action.

[Example input](examples/input.json) · [Machine-readable output](examples/result.json) · [Decision logic](engine.py) · [Edge cases](test_engine.py)

## What the sample shows

| Subject | Decision | Evidence |
|---|---|---|
| IAM-01 · Administrative MFA | CLEAR | Assertion met |
| REC-02 · Recovery exercises | REVIEW | Stale or future evidence |
| LOG-01 · Audit log collection | HOLD | Assertion failed |
| CFG-01 · Secure baselines | REVIEW | Missing evidence |

**Change one assumption.** Set the logging coverage to 95 and re-run. Then change the evidence scope. The same measurement can no longer satisfy this review.

## Review boundaries

The optional expires date is exclusive. A record must also satisfy max_days. Invalid policies stop evaluation even if evidence is absent.

The minimum logging percentage and freshness windows are local examples. No standard mandates the sample values. Records are supplied attestations. Review the source artifacts and population separately. Mapping is partial and a passing assertion is not certification.

The input limit is 16 MiB per JSON file. Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Crosswalk](mapping.csv) · [Evidence worksheet](evidence.md) · [Scope and framework editions](FOUNDATIONS.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
