# Research Under Constraints

A practical, AI-assisted workflow for independent mathematical and computational research with limited funding, computing power and institutional support.

This repository shares the **method**, not the unpublished research that motivated it. It is intended for independent researchers, students and small research groups who want to make cumulative progress without treating AI-generated arguments as established results.

## Start here

1. Define a narrow question and freeze the source assumptions.
2. Ask independent research branches to explore different approaches; record their shared assumptions and model limitations.
3. Turn proposed conclusions into explicit claims with falsifiable tests, counterexamples and reproducible evidence.
4. Run a separate audit before integrating a result. Preserve failures and unresolved obligations as well as successes.
5. Publish or archive a small correction delta, with an index, provenance and checksums. Never silently replace a historical checkpoint.

See [the workflow](docs/workflow.md), [templates](templates/) and the [worked example](examples/README.md).

## Try the example

Requires Python 3.10+; no external dependencies.

```sh
python examples/finite_evidence.py
python -m unittest discover -s tests -v
```

The deliberately elementary example demonstrates why agreement on finitely many observations does not establish a universal law. It is invented for this repository and does not contain any private research result.

## Resource-aware design

Use small exact benchmarks before scaling numerical work. Preserve compact, machine-readable evidence and correction deltas instead of regenerating entire archives. Prioritize checks that can eliminate hypotheses over expansive speculative searches. Use multiple models where available, but do not equate model agreement with independent proof.

## Status and scope

Initial public methodology release. No claims are made about external adoption, formal certification, or the success of the underlying unpublished scientific projects. The example and templates are general-purpose. No private source material, results, logs, archives, or data are included.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for suggested improvements and disclosure safeguards. The public methodology, examples and tools in this repository are available under the [MIT License](LICENSE). This license does not extend to any separate unpublished research.
