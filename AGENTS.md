# Repository instructions

- Treat `cweb/` and `graphbase/` as protected literate sources. Verify with `python3 scripts/verify_upstream.py`.
- Make fixes with separate CWEB change files or named derived implementations; preserve notices and golden outputs. Never edit expected results merely to pass tests.
- Build out of tree using CMake; use the vendored CWEB tools, not an unpinned upstream checkout.
- Run native tests and strict documentation validation before requesting merge. Preserve logs and report failures accurately.
- Never bypass CI or publish stale outputs. Keep generated code and PDFs out of ordinary source commits; existing PDFs are retained pending validated migration.
- Do not claim modern C standards conformance, thread safety, or exploitability without evidence.
