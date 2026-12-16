# Compliance as Code

**Can a passing control still have insufficient evidence?**

![Sample outcomes](preview.svg)

Evaluate a versionable JSON policy pack against four fictional control assertions. Join results to a ten-objective crosswalk for CIS Controls, NIST CSF, ISO/IEC 27001 and SP 800-53. Age, type and scope are evaluated separately from control performance.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py
python -m unittest discover -v
python run.py --benchmark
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

The minimum logging percentage and freshness windows are local examples. No standard mandates the sample values. Records are supplied attestations. Review the source artifacts and population separately. Mapping is partial and a passing assertion is not certification.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input exits nonzero. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

The submitted fixture produced 4 decisions. The local run passed 10 Python tests on Python 3.12.16. The benchmark measured median 0.0342 ms | p95 0.0978 ms across 51 warm evaluations of this small fixture on one shared Linux worker. Timing excludes I/O, rendering and setup. This is a reproducibility check, not a throughput or production claim.

[Crosswalk](mapping.csv) · [Evidence worksheet](evidence.md) · [Scope and framework editions](FOUNDATIONS.md)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
