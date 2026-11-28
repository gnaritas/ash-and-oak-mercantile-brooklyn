# DEPLOY — ash-and-oak-mercantile-brooklyn

Built 2026-11-28 (t_30acae71, websites lane). Template v2, 8 pages.

- Origin (preview): https://ash-and-oak-mercantile-brooklyn-demo.up.railway.app (noindex meta on every page — demo hosts never enter indexes; strip only at delivery to owner's own domain)
- GitHub: https://github.com/gnaritas/ash-and-oak-mercantile-brooklyn (public, no secrets; main @ e51b3dd)
- Railway: workspace "Ramon Leon's Projects"; CO-HOST service inside dead-shell project `the-plain-bar` (account-wide project cap pattern — same shell as capitol-locksmith-demo, favor, deannas-pantry, brass-monkey, lacumis, the-pike).
  - project `604a72a9-09eb-4169-920d-e64619651640`, environment `production` `693ac1d9-8b77-41d9-8735-67e7777cb9d0`
  - service `ash-and-oak-mercantile-brooklyn` = `08f41c2c-3556-4b25-8c88-b3d5aa60ebf3` (created via GraphQL serviceCreate, proven by project-scoped services query)
  - service domain: `ash-and-oak-mercantile-brooklyn-demo.up.railway.app` (renamed from -production via `railway domain update <full-host> --domain <slug>-demo`)
  - deploys: 3c14e742 (initial, SUCCESS), 08a8228d (render-sweep CSS fixes, SUCCESS 2026-11-28 15:29 PT)
- Teardown rule: **NEVER `railway project delete`** — this shell carries sibling services. Teardown = `serviceDelete` on service `08f41c2c…ebf3` only (CLI `railway service delete -s <id> -y --json`).
- Env: `BREVO_API_KEY` set via `railway variable set --stdin`, value sliced from "xkeysib" onward (label-prefix trap avoided). sha256[:16] fingerprint `cffe2fd403422f54` — same Brevo relay account as all siblings. Raw key never stored in this file or the repo.
- Form relay proof: POST /contact → 303 /thanks; service log `MAILSENT Ash & Oak Mercantile <202611282334.91759574195@smtp-relay.mailin.fr>` (Brevo HTTP API over 443; Railway SMTP egress is dead).
- Open-pixel proof: GET /open?t=<token> → 200 image/gif 43 B, sha256 693d949d…3d75 (canonical lane pixel); OPEN event logged token-keyed.
- Acceptance: `_verify.py` fail [] warn [] (8 pages); live==local sha256 across all 16 served assets; render sweep PASS (see card t_30acae71 comment 2114 — 2 defects found+fixed, re-battery CLEAN).
- Facts policy: name/tagline/downtown framing/apparel+gifts/chamber-welcome/new-business facts only, all source-cited in build_pages.py docstring; NO hours, NO opening date, NO prices, NO owner names published (unverified → omitted). Geo 42.1056395,-84.2480237 (Nominatim exact). NAP: 106 S Main St Suite 1, Brooklyn, MI 49230, (517) 902-6264.
