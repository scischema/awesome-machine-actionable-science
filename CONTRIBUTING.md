# Contributing

1. Add the resource to `data/resources.json` with an official primary URL.
2. Choose one primary purpose; add domains and secondary roles independently.
3. Keep umbrella programs separate from concrete scientific artifacts.
4. Put uninspected additions in the discovery queue (`inspection: lead`). Promotion needs a source URL, exact version/locator, inspection date, and a concise evidence note.
5. Scope claims to the inspected artifact. Do not equate missing inspection with missing support, or field coverage with compliance.
6. Run `python scripts/build.py --check`, then `python scripts/build.py`.

Suggest corrections through an issue or pull request. Short, source-backed entries and comparative tables are preferred over long descriptions. Linked papers, datasets, and standards keep their own access and licensing terms.
