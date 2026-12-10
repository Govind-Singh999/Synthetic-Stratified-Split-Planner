# Synthetic Stratified Split Planner

**GOVIND AI LABS — Govind Singh Kushwah**

Create deterministic stratified train and test assignments for fictional labeled datasets using hash-based ordering.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Fictional data only. Uses unique synthetic IDs and supplied labels, no model training or real candidate data. No group-aware or duplicate-content leakage guarantee; small strata may have no test rows.

## Research Context and Attribution

- [jijunhao/SyntheticResumeData](https://github.com/jijunhao/SyntheticResumeData) — previously reported license metadata: Apache-2.0; research reference only.
- [Avature/jobresqa-benchmark](https://github.com/Avature/jobresqa-benchmark) — previously reported license metadata: NOASSERTION; research reference only.

Independently written with AI assistance; no upstream code, models, data or assets copied or bundled. Original upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI valid and malformed input tests. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
