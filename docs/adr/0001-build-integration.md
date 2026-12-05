# ADR 0001: Out-of-tree native and documentation integration

Status: implemented on review branch, validation pending.

Context: Original CWEB and GraphBase Makefiles are historical interfaces. CI previously duplicated document build logic and accepted existing output files.

Decision: retain historical sources and Makefiles; use CMake and CTest for native builds, a staged CTANGLE invocation for generated sources, and a single strict Python PDF builder with a checked inventory. Use the historical C dialect as the starting point; prototype/C17 profile is experimental. Publish CI artifacts only when all required documents pass. Preserve tracked PDFs until an independently verified migration.

Consequences: Python, CMake, Ninja and a C compiler are integration prerequisites; TeX is required only for documentation. Historical output equivalence is a merge gate. No claim of thread safety or C23 conformance is made. Future work: packaging, warning remediation through permitted overlays, security analysis, reproducibility, Pages and benchmarks.
