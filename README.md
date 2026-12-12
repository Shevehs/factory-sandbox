# factory-sandbox

Throwaway repository used to test the soc-software-factory guardrails. Delete it when the tests are done.

## Deviations from the installed workflow

- **`deps` step commented out** in `.github/workflows/guardrails.yml` (2026-12-12). The run failed with
  "Dependency review is not supported on this repository. Please ensure that Dependency graph is enabled
  along with GitHub Advanced Security". Needs GHAS on a private repository. To re-enable: uncomment the step.
- **`sast` step commented out** (2026-12-12). The analysis runs but the upload fails with "Code scanning is not
  enabled for this repository" (GHAS needed on a private repository). To re-enable: uncomment the step.
- `factory.py verify` reports `guardrails.yml` as modified because of the change above. This is expected.
