# Cashflow Code — Community Skills

Skills written by Cashflow Code members and the team, sitting **on top of** the second brain
(Georgy's wiki + the Deal Engine). Members reach them through the Cashflow Code connector
(`https://mcp.cashflowcode.ai/mcp`), never from this repo.

## Using one (members)

Community skills never run on their own. Say it explicitly:

> **use community skill lp-update**

The AI then loads that skill for this request only. Without that phrase it sticks to Cashflow Code's
own skills. Ask "what community skills are there?" to see the list.

## Adding one

1. `skills/<name>/SKILL.md` — `<name>` is lowercase letters, digits and dashes (it's what members type).
2. Frontmatter:
   ```yaml
   ---
   name: <name>                # same as the folder
   description: One line: what it does and when to use it.
   author: Member or team name
   ---
   ```
3. The body is instructions for the member's AI. It runs on top of the brain, so:
   - get numbers from the Deal Engine (`run`), never from the AI's own arithmetic;
   - read Georgy's playbook with `search` / `read` (`brain/wiki/...`) and Cashflow Code's own skills
     (`brain/skills/<name>`) instead of restating them;
   - deal pages, decks and teasers come from the engine; a community skill never draws its own;
   - no secrets, keys, member names or deal addresses in the skill.
4. `python3 check.py` must pass (CI runs it), then open a PR. A Cashflow Code teammate reviews and merges.

Merging to `main` ships it: the connector's auto-deploy picks up new commits here within ~10 minutes.
Only `skills/*/SKILL.md` is served; other files stay in the repo.
