# backend-lab-notes

Backend utility modules for remittance FX calculations, batch payouts, retries, and pagination.

## Repository Structure

```text
backend-lab-notes/
├── src/         # Core utility functions (20 modules)
├── modules/     # Domain helper modules (86 files)
├── exercises/   # Additional practice scripts (14 files)
├── notes/       # Study notes
└── tests/       # Unit test suites (87 test files)
```

## Key Modules

- `spread_calc`: applies basis-point FX spreads to mid-market rates.
- `batch_total`: computes net remittance batch totals after per-transfer fees.
- `retry_window`: calculates capped exponential backoff delays for webhooks.
- `pagination`: slices collections safely using 1-indexed pages.

## Requirements

- Python 3.10+ (standard library only, no external dependencies required)

## Running Tests

```bash
python -m unittest discover -s tests
```

## Notes

- Total commits on `main`: **220**
- Commit style follows [Conventional Commits](https://www.conventionalcommits.org/).
