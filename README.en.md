# Waterfall — Evidence-driven engineering

[Português](README.md)

An original adaptable educational repository for sequential, evidence-gated delivery. Use Design for problem definition, requirements and architecture; DEV for implementation, reviews and tests; Release for candidate evidence, acceptance and rollback. Feedback loops and controlled change are permitted. Independent tasks may continue while dependent ones remain blocked.

Start with [the master guide](Design/GUIA-MESTRE.md), [methods](Design/METODOS.md), and [gates](Design/GATES.md). A [synthetic worked example](examples/README.md) runs locally with Python 3.10+ and the standard library. Run `python tools/validate.py` and `python -m unittest discover -s examples/tests -v`. Validator regressions: `python -m unittest discover -s tools/tests -v`. Symbolic links are rejected before file reads, and evidence must remain within the repository; this is a consistency safeguard, not a sandbox for untrusted files.

This is not a standard or certification. No ISO/IEC text is reproduced. Standards and security frameworks are references to be tailored, not proof of compliance. Do not publish private materials or credentials.

Optional CAD/mechanical organization: [module and fictional documentation example](modules/cad-mecanica/README.md). No production CAD, CNC toolpaths, or approvals are supplied.

[Continuous validation](.github/workflows/validate.yml) runs the same commands on pull requests targeting `main` and pushes to `main`, on a standard Ubuntu 24.04 runner with read-only permissions and without persisted checkout credentials. No release, dependency installation or third-party service is required. Review actual results in [GitHub Actions](https://github.com/EmmanueleMajer/Waterfall/actions); a pending or absent run is not acceptance evidence.
