# Modernization baseline

Reviewed default commit: `9d0e72760180540ce0a8ff1ad4a9e36357de7d52`. Existing draft governance PR #1 was used as the integration branch.

- 462 tracked files; 49 published PDFs and 49 duplicate component PDFs.
- 18 library modules, 12 demos, four native tests and two golden output fixtures.
- One previous workflow; six recorded runs (five success, one failure). Historical logs unavailable (HTTP 410 during assessment). Existing PDFs and the old workflow's success criterion do not establish clean generation.
- Main reported unprotected; no rulesets were returned at assessment. No settings changed by this increment.
- Direct Git network access from the implementation environment is unavailable. Native compilation, bootstrap equality, all-document verification and platform support must be established by the new CI jobs; none is claimed here.

| Finding | This increment | Remaining validation/work |
|---|---|---|
| F-01 | strict builder, fresh output, manifest, process status, diagnostic rejection | actual 49-document run; review exact diagnostics |
| F-02 | CMake native CI, original regression fixtures | verify builds and demos |
| F-03 | vendored bootstrap target, removed fallback clone | verify bootstrap byte equality |
| F-04 | historical and experimental prototype profile | compiler diagnostics, C17/C23 conformance work |
| F-05 | risk retained | sanitizer/fuzzing and verified overlays |
| F-06 | historical shared state retained | context ADR and isolation verification |
| F-07 | corrected ignore and new isolated build output | retain historical artifacts until verified publication |
| F-08 | shared Python document builder | local and CI validation |
| F-09 | read-only PR workflows, pinned actions | required checks/rulesets, CodeQL, release and Pages |
| F-10 | local source lock and consolidated notices | verify exact upstream imports and additional license rights |

## Source register

- Original repository: [baseline tree](https://github.com/Notoriousjayy/graphbase-cweb-modern/tree/9d0e72760180540ce0a8ff1ad4a9e36357de7d52) and preserved component notices.
- CMake add_custom_command and presets: https://cmake.org/cmake/help/latest/command/add_custom_command.html and https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html (minimum selected 3.20; confirm preset and installed version in CI).
- GitHub workflow permissions: https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions ; actions pinned to the retrieved v5 checkout and v6 upload-artifact Git refs.
- Original GraphBase and CWEB reference URLs in provenance README. Exact upstream release byte comparison not established.

No measured native performance, security exploitability, standards conformance, or sanitizer results are asserted.

## First CI evidence (commit `bd54143883dd09c16363e05cd0751d2a4cea63ba`)

[Native verification](https://github.com/Notoriousjayy/graphbase-cweb-modern/actions/runs/47576768015): both Linux GCC 13.3 and Clang 18.1.3 jobs succeeded. Six CTest entries passed per compiler; the original four tests and both golden files passed; bootstrap byte comparisons, all 12 demo compilation targets, and tracked-source integrity checks passed. Logs contain 65 GCC and 805 Clang lines matching `warning:`; this is a diagnostic count, not unique defects. The historical profile is not warning-free.

[Strict PDF run](https://github.com/Notoriousjayy/graphbase-cweb-modern/actions/runs/47576767936): failed closed (2/49 passed, 47 failed). Root cause: executable discovery returned a relative CWEAVE path, which was invalid after changing to the isolated staging directory. No publication artifact was uploaded; diagnostics were retained. This follow-up resolves tool paths to absolute paths and adds a regression test. New CI evidence is required for the corrected revision.

## Run #8 documentation diagnostics

[Run #8](https://github.com/Notoriousjayy/graphbase-cweb-modern/actions/runs/47576892052) built 44/49 documents; five were rejected. Downloaded the actual diagnostic archive and identified four overfull boxes and intentional CWEAVE tracing in func_typedef. PR #1 was subsequently merged. This follow-up adds documentation-only change files, explicit inventory selection, change-file checksums, and exact diagnostic reporting. The strict gate is retained; verification on the new revision is required.
