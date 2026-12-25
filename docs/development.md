# Development and verification

## Study design

The [original protocol](empirical_study_design.md) fixes the sampling windows, activity measures and comparison rules. The [research context](RESEARCH_CONTEXT.md) records the registered topic and distinguishes research decisions from supervisor feedback. Subsequent analyses have separate protocols so that readers can identify which decisions preceded data access.

## Testing a change

The [setup instructions](../README.md#quick-start) describe the Python 3.11 environment. From the repository root, the unit tests run with:

```bash
python -m unittest discover -s tests -v
```

The tests use synthetic inputs. The [CI workflow](../.github/workflows/tests.yml) also checks dependency versions, runs a synthetic reconstruction and reconciles the published aggregate results. These checks do not require a GitHub token or private research records.

The [reproduction guide](reproducibility.md) explains which checks require controlled access to the original or reconstructed inputs. The [ignore rules](../.gitignore) exclude local datasets and environment files. Account-level records and credentials stay outside version control.

## Review and provenance

Pull requests group changes by topic. The [research log](research_log.md) records the experimental decisions, revisions, checks and limitations associated with each stage. The [validity analysis](threats_to_validity.md) explains the safeguards against temporal leakage and the limits of interpreting commit activity as evidence of professional behavior.
