# Cisco for JPMC portal

Single-file customer portal for the JPMC account: account team, CX and delivery team, escalation path and help topics.

- `index.html` is the finished, self-contained portal. Open it in a browser.
- `build/` regenerates it: `python3 build/build.py` (needs Python 3 and Pillow).
  - `jpmc_data.py` holds the JPMC data (people, sections, escalation, topics).
  - `merge_data.py` takes the team-edited portal (`user_v4.html`) as the base for people, roles and CX contacts, then re-applies the account-team layout, Stephen McCabe's reporting lines, the SD-WAN placeholder and the common-thread banner.
  - `stripped.html` is the page template. `assets.json` and `logo.jpg` are the embedded images.

The repo contains names, photos and contact details. Keep it private.
