# CHANGELOG

We use this CHANGELOG to document breaking changes, bug fixes, and config value changes that affect the WA build. Changes to the Nexstrain build as a whole are logged by the Nextstrain team in the repo root: CHANGELOG.md.

## 2026
* 8 Dec 2026: added `State` to metadata
* 8 Dec 2026: added US-focused clade Ia and Ib builds (`wa_config_hmpxv_1a`, `wa_config_hmpxv_1b`)
* 9 Sept 2026: added private data spike-in option
* 26 Aug 2026: changed min length from 100000 to 185000. This is to keep the divergence units (mutations) close to proportionate with evolutionary time. This change resulted in the loss of:
  * 3 WA seqs (in future, add these to include.txt?)
  * 1 non-WA seq
