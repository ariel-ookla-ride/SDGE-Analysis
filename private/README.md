# Private household files

Keep your raw files in `private/` on your own computer. Git ignores new files here.
**This README is public. Never add personal details to it.**

You can read the [live report](https://littledog-inds.github.io/SDGE-Analysis/)
without these files. The [public data](../data/) contains de-identified results.

To run the analysis for your home, follow the [intake guide](../DATA-SOURCES-CHEATSHEET.md).
See the [technical notes](../TECHNICAL.md) for how the scripts use each input.

| Subfolder | Contents |
|---|---|
| `1-raw-data/` | SDG&E Green Button 15-min electric CSV and daily gas CSV; solar-monitoring exports (hourly whole-home consumption, daily production); detailed monthly bill PDFs (electric + gas) |
| `3-analysis-extras/` | As-run script copies with personal file headers |

Keep household answers in `private/household.yaml`. Store API keys and monitoring
tokens only in the gitignored `.env` file at the repository root.

**Never `git add -f` anything in this folder.** Raw interval files and bill PDFs contain
names, addresses, and account/meter numbers.
