# Cashflow Code — Community Skills

Skills for real estate investors: plain-language instructions that any AI agent can follow (Claude, ChatGPT and
others). Each one is a single file, `skills/<name>/SKILL.md`, and works on its own.

## Using one

- **Claude** (Claude Code, or the Claude apps' skills): add the skill's folder to your skills.
- **ChatGPT, Gemini and others:** paste the whole `SKILL.md` into a project's instructions, a custom GPT, or a chat,
  and ask for what you need.
- **Cashflow Code members:** in a chat with Cashflow Code, say **"use community skill <name>"**.

| Skill | What it does | Author |
|---|---|---|
| [lp-update](skills/lp-update/SKILL.md) | Quarterly update email to a deal's investors | Cashflow Code team |
| [market-filter](skills/market-filter/SKILL.md) | Multifamily Market Filter: 23 tests on fresh data, each flagged green / yellow / red / not enough info, with a score | Cashflow Code team |

## Writing one

```markdown
---
name: underwriting-coach          # = the folder; lowercase, digits, dashes
description: One or two lines: what it does and when to use it.
author: Your Name                 # shown next to the skill
github: your-github-username      # who to ask about it
---

# underwriting-coach

Step-by-step instructions for the AI…
```

- **Write it for any AI**, with or without web access or files. Don't depend on one product's tools.
- **Never let the AI invent numbers.** Numbers come from the user or from a source the skill names, with the source shown.
- **The user decides.** Show them anything before it leaves their hands; never send email or messages for them.
- **This repo is public.** No deal addresses, other people's names, private numbers, keys or passwords.

## Sending it in

1. Fork this repo (or make a branch, if you've been added), add `skills/<name>/SKILL.md`, and add a row to the table.
2. `python3 check.py` should print `ok` (the PR check runs it too).
3. Try it: paste your `SKILL.md` into an AI chat, say "follow these instructions", and run it on a real or test case.
4. Open a pull request. A Cashflow Code teammate reviews it. Improving someone else's skill? Open a PR too.

## Reviewing (Cashflow Code team)

1. Copy the skill's `SKILL.md` from the PR, paste it into an AI chat and run it on a real or test case.
2. Check: no invented numbers, nothing private in the file, `author` and `github` filled in, and the result is
   something an investor would actually use.
3. Approve, or "Request changes" with what to fix.

## License

Every skill here is released under [CC BY 4.0](LICENSE): anyone may use and adapt it, crediting its author.
By opening a pull request you agree that your skill is released under that license, credited to the `author`
you name in it. You keep credit; Cashflow Code can run, edit and keep offering it.
