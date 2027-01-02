<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Customer Success Manager Agent: Know who gets a note this week and who must be left alone. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Customer Success Manager: see which customer needs you this week

AI agent skill for any AI assistant or agent.

<h3>Know who gets a note this week and who must be left alone.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/customer-success-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of week.py on invented accounts: five get a note with the reason, one has to wait and two must not be written to." width="100%"></picture></p>

</div>

**Customer Success Manager Agent** is a free, open-source AI agent skill. It picks who gets one of eight notes this week and who must be left alone. It also moves each account from sign-up to a first result with health notes, one note per stuck step and guided trials reviewed on customer figures. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>It says who to leave alone</h3>

<img align="right" src="assets/row-1.svg" alt="It says who to leave alone: a captured run" width="470">

Somebody who said no or already got this note is not written to again.

<br clear="all">

<h3>A note that lets people go</h3>

<img align="right" src="assets/row-2.svg" alt="A note that lets people go: quoted from the worked example" width="470">

Eight notes are written out. None of them chases.

<br clear="all">

<h3>Urgent replies reach a person today</h3>

<img align="right" src="assets/row-3.svg" alt="Urgent replies reach a person today: quoted from the worked example" width="470">

It grades each reply by when the customer needs the next step, using limits you set.

<br clear="all">

**What it won't do:** the automated messages each segment gets (use the [Lifecycle Messaging Manager Agent](https://github.com/bhaweshtibrewal/lifecycle-messaging-manager-agent)) or reviewing drafts across a team (use the [Customer Success Lead Agent](https://github.com/bhaweshtibrewal/customer-success-lead-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**Who gets a note this week, and who must be left alone?** One CSV of accounts, one run:

```text
$ python3 scripts/week.py scripts/accounts.csv --today 2026-09-07
SEND THIS WEEK (5 of 5)
  AC-034  note 7, renewal: renews in 43 days, last used 26 days ago: version B
  AC-038  note 3, used once: used once, 28 days ago
...
DO NOT WRITE
  AC-035  last used 21 days ago. Note 5 went out 7 days ago and changed nothing. Call once or let it go
  AC-039  asked not to be written to
```

Eight notes are ready to send and the whole routine takes 30 minutes a week for under 50 accounts. Run it inside
`skills/customer-success-manager-agent/`.

The Customer Success Manager agent helps each named account reach a real result and keep it. A person sends every
note.

1. **The week.** `scripts/week.py` picks one note per account and keeps you from chasing anybody twice.
2. **Health lines.** One CRM line per account with a green, amber or red score from sourced signals.
3. **Universal signals.** Signed up with no setup, core action once, unused seats, falling usage, champion left,
   rising tickets and renewal close.
4. **Eight notes.** From the first step to a win-back, with an honest renewal note for people who hardly use it.
5. **Guided trials.** A 14-day plan with mid-point and final reviews in the customer's own figures.
6. **Renewals and QBRs.** Checks at 90, 60 and 30 days and a one-page business review.
7. **Event offers.** One note when a follow-on event creates the next need, never on top of an automated message.
8. **Win-back.** One personal note for a quiet one-time buyer, then stop.
9. **Reply ladder.** Replies graded urgent, soon or later by thresholds you set. Urgent ones reach a person the same day.
10. **Expansion and stops.** A new account from an existing one, or a stop recorded as plainly as a win.

A worked invented account ships in `references/worked-example.md`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/customer-success-manager-agent
cd customer-success-manager-agent/skills/customer-success-manager-agent
python3 scripts/week.py scripts/accounts.csv --today 2026-09-07
python3 scripts/week.py scripts/accounts.csv --today 2026-09-07 | grep -A 2 "DO NOT"
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/customer-success-manager-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only customer-success-manager-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every
crew member) and `.crew/customer-success-manager-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. They are where the account list is, which step means a customer is live and after how many quiet days you worry. Skip any question, or say "reconfigure" later. No secrets are stored, only
environment variable names.

## How it works

1. The skill is one folder: `skills/customer-success-manager-agent/SKILL.md` plus 9 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts or figures. Every figure in a review comes from the customer or your own records, with its date.
- Never look inside a customer's private workspace. Ask them what they see.
- Never send anything. Every note is a draft for a person to approve and send.
- Never promise a feature, a fix, a date, a price or a discount the founder has not decided.
- Never chase twice. The same note does not go out again within 90 days.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Write health notes for the accounts I look after."
- "This account signed up two weeks ago and did nothing since. Draft a note."
- "Run the guided trial for this customer starting Monday."
- "This renewal is in 60 days. What do we check?"
- "Prepare the quarterly business review for this account."
- "The customer said they want to stop. Record it."
- "A customer just won the project they bought us for. What do we offer next?"
- "Sort these replies by how soon each customer needs us."

## Example prompts

```text
Score health for my 12 accounts in crm/accounts.md and draft notes for the red ones.

This account bought 20 seats and uses 8. Draft one note to the owner.

The renewal for AC-031 is in 60 days. Run the check and tell me who to involve.

Prepare a one-page QBR for AC-031 using only the figures the customer shared.

Grade these 15 replies urgent, soon or later. Urgent means a need within 30 days. Draft notes for the urgent ones.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Customer Success Manager Agent is one folder in the open Agent Skills format (`skills/customer-success-manager-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/customer-success-manager-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install customer-success-manager-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/customer-success-manager-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only customer-success-manager-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/customer-success-manager-agent
mkdir -p ~/.agents/skills && cp -R customer-success-manager-agent/skills/customer-success-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Customer Success Manager Agent?

Customer Success Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It picks who gets one of eight notes this week and who must be left alone. It also moves each account from sign-up to a first result with health notes, one note per stuck step and guided trials reviewed on customer figures.

### Does Customer Success Manager Agent work with my AI assistant?

Yes. Customer Success Manager Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Customer Success Manager Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Customer Success Manager Agent installed?

Run `npx skills add bhaweshtibrewal/customer-success-manager-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Customer Success Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install customer-success-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/customer-success-manager-agent
/plugin install customer-success-manager-agent@customer-success-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/customer-success-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/customer-success-manager-agent
cp -R customer-success-manager-agent/skills/customer-success-manager-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/customer-success-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/customer-success-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/customer-success-manager-agent/references/       playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
skills/customer-success-manager-agent/scripts/   the script the skill runs, with sample data beside it
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/customer-success-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/customer-success-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Customer%20Success%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/customer-success-manager-agent/edit/main/skills/customer-success-manager-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Customer Success Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
