# GraphBase CWEB Modern

A preservation-first integration of Stanford GraphBase and CWEB 4.12.2 for literate programming and combinatorial computing. This modernization retains original algorithms and source notices, with an out-of-tree engineering layer.

## Components

- [CWEB](cweb/README.md): CTANGLE, CWEAVE, language formatting and examples.
- [GraphBase](graphbase/README): graph representation, generators, algorithms, 11 historical datasets and demonstrations.
- [Historical PDF catalog](PDFs/): retained until a validated migration.
- [Engineering documentation](docs/README.md).

## Development (initial Linux integration; CI validation required)

Prerequisites: CMake 3.20+, Ninja, Python 3, GCC or Clang. Documentation additionally requires pdfTeX and TeX Live plain macros/fonts.

```sh
python3 scripts/verify_upstream.py
cmake --preset dev
cmake --build --preset dev
ctest --preset dev
cmake --build --preset dev --target verify-bootstrap
cmake --build --preset dev --target demos
bash build-all-tex-to-pdfs.sh build/docs-first
```

Use a new documentation output directory for every run. No generated source or PDF should overwrite the historical tree. CMake's historical profile is the initial baseline; the prototype profile is experimental, not a C17 conformance claim. The original Makefiles remain available under each component.

## Preservation and security

See [third-party notices](THIRD_PARTY_NOTICES.md), [provenance](docs/provenance/README.md), [contributing](CONTRIBUTING.md) and [security](SECURITY.md). The legacy library uses shared mutable state and should not be assumed reentrant or safe for untrusted inputs. Related repository: [stanford-graphbase](https://github.com/Notoriousjayy/stanford-graphbase); no automatic synchronization is assumed.

See [Actions](https://github.com/Notoriousjayy/graphbase-cweb-modern/actions) and [baseline report](docs/baseline.md) for actual verification status. No binary release or Pages deployment is asserted by this increment.
