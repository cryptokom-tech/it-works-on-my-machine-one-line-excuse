# Candidates — local judging

Bounty: "It Works on My Machine: One Line Excuse" (`u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`).
Judge (z-ai/glm-5.3-flash, pairwise, no ties), criteria in order:
1. It IS a one-line excuse after "it works on my machine" when the thing fails everywhere else.
2. Humour lands in one read.
3. Names the exact thing that differed (cache, timezone, undocumented env var, double click).
4. Names the exact hour it broke or the exact person watching.
5. Relatable — sounds like the sentence every reader has said after a green local test.

Field at build time: 367 submissions. Angles read only to dodge them (never copied):
undocumented .env from March, warm/stale cache, 2:47/3:04/3:07 a.m. CEO/CFO/CTO demo,
double-click Pay, timezone/UTC, SKIP_AUTH/SKIP_PAYMENT_CHECK, /etc/hosts pointing at
localhost, SQLite on the laptop, hand-seeded database, Stripe test keys, FEATURE_X=banana,
PLEASE_WORK=1, "my laptop IS production", prices.csv in Downloads, logo.PNG vs logo.png,
screen resolution (1440p vs 1366px), "cache still thinks it's Tuesday", cron at midnight.

## The candidates

| # | Line | Chars | Verdict |
|---|------|-------|---------|
| A | It works on my machine because my laptop thinks it's still Tuesday, so the certificate that expired on Wednesday still looks valid — prod found out at 4:47 p.m. on Friday, in front of the new hire. | 197 | **WINNER** |
| B | It works on my machine because my laptop's date is set to 2023, so the free trial that expired last year still thinks it has 364 days left — the client found out at 11:58 on a Monday. | 183 | Runner-up |
| C | It works on my machine because the only copy of the database password lives in my laptop's Keychain, and production has never owned a laptop. | 141 | Rejected |
| D | It works on my machine because the mock server is a Node process in a terminal tab I opened in March and never closed, and the real API has never met it. | 153 | Rejected |
| E | It works on my machine because the demo ran on the office Wi-Fi, the only network the firewall has ever trusted — everyone else met it at 4:47 p.m. on Friday. | 158 | Rejected |
| F | It works on my machine because my laptop autocompletes the admin password from a password manager production was never introduced to, and the auditor watched it fail at 10:26 a.m. | 179 | Rejected |
| G | It works on my machine because the Pay button only works at 125% display scaling, and the client's laptop is the only screen in the building set to 100% — discovered live at 4:47 p.m. | 183 | Rejected |
| H | It works on my machine because the cron job that reseeds the demo database every hour lives on my laptop, and production's clock has never met a cron job — the demo died at 9:04, in front of the new hire. | 204 | Rejected (over gate) |

## Why A wins

- Criterion 1: it is the excuse itself, spoken right after "it works on my machine".
- Criterion 2: "my laptop thinks it's still Tuesday" lands immediately; the
  Tuesday/Wednesday contrast does the joke's work in one read, no second pass.
- Criterion 3: the exact differing thing is named twice over — the laptop clock
  three days behind, and the certificate that expired on Wednesday. A fresh
  mechanism: no field entry blames clock skew / certificate expiry.
- Criterion 4: the exact hour (4:47 p.m. on Friday) AND the exact person
  (the new hire — a fresh watcher; the field is crowded with CEO/CFO/CTO/client).
- Criterion 5: certificate expiry on a machine whose clock drifted is a real,
  familiar dev pain; the confession sounds like something said after a green local test.

## Why the others lose

- B (runner-up): "364 days left" is the sharpest single punch in the set, and the
  2023 date is a fresh mechanism — but "the client" is the field's most overused
  watcher, and 11:58 on a Monday is less vivid than A's Friday 4:47 p.m. in front
  of the new hire. Loses to A on criterion 4.
- C: dry wit ("production has never owned a laptop") but names no hour and no
  watcher — fails criterion 4 outright.
- D: the forgotten terminal-tab mock server is very relatable, but again no hour
  and no watcher — fails criterion 4.
- E: office Wi-Fi / firewall trust is a generic network excuse; the hour is there
  but no person, and the mechanism is thinner than A's.
- F: "a password manager production was never introduced to" is good, and the
  auditor at 10:26 a.m. is a fresh watcher — but the joke needs a beat to land,
  and the password-manager angle is close to the crowded Keychain/.env lane.
- G: display scaling is too close to the field's existing 1440p-vs-1366px entry;
  no watcher.
- H: 204 characters — over the 200-char gate, rejected before judging; the cron
  mechanism is also muddled ("production's clock has never met a cron job").

## Submitted line

**A** — 197 characters, 199 bytes, no trailing newline.
