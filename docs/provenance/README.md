# Preservation policy

Baseline: [9d0e72760180540ce0a8ff1ad4a9e36357de7d52](https://github.com/Notoriousjayy/graphbase-cweb-modern/commit/9d0e72760180540ce0a8ff1ad4a9e36357de7d52). The lock records 203 component files from that commit, not a verified upstream release checksum. CWEB identifies itself as 4.12.2; the exact imported SGB distribution revision has not been established. Keep original notices and use named, independently maintained change files for modifications. Do not regenerate and commit upstream bootstrap sources casually. See [GraphBase README](../../graphbase/README), [boilerplate](../../graphbase/boilerplate.w), [CWEB README](../../cweb/README), [prototype notices](../../graphbase/PROTOTYPES/README.PROTOTYPES).

Run `python3 scripts/verify_upstream.py` before review. A lock update requires a separate reviewed provenance decision, upstream reference, diff, license review and regression evidence. A hash match proves local baseline preservation only.

Upstream reference locations: https://www-cs-faculty.stanford.edu/~knuth/sgb.html ; https://www-cs-faculty.stanford.edu/~knuth/cweb.html ; https://github.com/ascherer/sgb ; https://github.com/ascherer/cweb .
