---
name: lp-update
description: Draft a quarterly update email to a deal's limited partners (investors) from the member's own deal files — what happened, the numbers from the Deal Engine, what's next. Use when the member says "use community skill lp-update".
author: Cashflow Code team
github: Cashflow-Code
---

# lp-update

A short, plain investor update for one deal. It sits on top of the brain: Georgy's wiki for the how, the Deal Engine for the numbers.

1. Ask which deal (list `deals/` if unsure) and which quarter. Ask the member for what only they know:
   occupancy now, big events (leases, repairs, refinance, capital calls), and anything the investors are waiting on.
2. Numbers come from the engine only: read `deals/<id>/engine.md` (run the deal-engine skill first if it's missing
   or older than the facts the member just gave). Copy figures as they appear; never compute new ones.
3. `search` the wiki for "investor communication" and follow what Georgy says about tone and cadence.
4. Write the email, under 300 words:
   - one-line headline (the quarter in a sentence);
   - what happened (3–5 bullets);
   - the numbers (a small table straight from engine output: occupancy, NOI vs plan, distributions if any);
   - what's next quarter;
   - one line inviting questions.
5. Save it as `deals/<id>/lp-update-<YYYY>-Q<n>.md` and show the member the text. Never send it for them.
