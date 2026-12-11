# Cashflow Code — Community Skills

Skills written by Cashflow Code members, sitting **on top of** the Cashflow Code second brain
(Georgy's playbook + the Deal Engine). Members use them through the Cashflow Code connector in whatever AI they
use (Claude, ChatGPT, …). The skill text is public here. The playbook, the engine and members' deals are not.

## Using one

Community skills never run on their own. Say it, in so many words:

> **use community skill lp-update**

Your AI loads that skill for that request only, and tells you who wrote it. Without that phrase it sticks to
Cashflow Code's own skills. Ask *"what community skills are there?"* for the list.

| Skill | What it does | Author |
|---|---|---|
| [lp-update](skills/lp-update/SKILL.md) | Quarterly update email to a deal's investors, numbers from the Deal Engine | Cashflow Code team |

## Writing one

A skill is one file of plain instructions for an AI: `skills/<name>/SKILL.md`.

```markdown
---
name: underwriting-coach          # = the folder; lowercase, digits, dashes. Members type it.
description: One or two lines: what it does and when to use it.
author: Your Name                 # shown to every member who uses it
github: your-github-username      # who to ask about it
---

# underwriting-coach

Step-by-step instructions for the AI…
```

Write it for **any** AI, not one product: members run it in Claude, ChatGPT and others. It runs on top of the
brain, so lean on it instead of re-explaining it:

- **Numbers come from the Deal Engine** (the connector's `run`), never from the AI's own arithmetic.
- **Georgy's playbook**: tell the AI to `search` the wiki ("search the wiki for how Georgy picks a cap rate")
  or to follow one of Cashflow Code's own skills (`brain/skills/deal-engine`, `comps`, `deal-intake`, …).
- **Pages** (deal page, deck, teaser) come from the engine. A community skill never draws its own.
- The member's own files are `deals/<id>/…` and `me/…`. Save outputs there, and show the member before
  anything leaves their hands (never send email for them).
- **This repo is public.** No deal addresses, other members' names, numbers from Georgy's model, wiki text pasted in,
  keys or passwords.

## Sending it in

1. Fork this repo (or, if you've been added, make a branch), add `skills/<name>/SKILL.md`, and add a row
   to the table above.
2. `python3 check.py` should print `ok` (the PR check runs it too).
3. Open a pull request. A Cashflow Code teammate reviews it: does it work end to end on a real deal, does it
   follow the rules above. Once merged, it's live for every member within ~10 minutes.

Improving someone else's skill? Open a PR too. The author is asked to review it.

## License

Every skill here is released under [CC BY 4.0](LICENSE): anyone may use and adapt it, crediting its author.
By opening a pull request you agree that your skill is released under that license, credited to the `author`
you name in it. You keep credit; Cashflow Code can run, edit and keep serving it to members.
