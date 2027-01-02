# Changelog

All notable changes to Customer success manager are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: `week.py` ignored a column called "Do not write" or "do-not-write" without a word, so people who had said no were on the list to
  get a note. Spaces and hyphens in column names are read like underscores now.
- Fixed: the win-back note says "I will not write again about this", but the script offered it again after 90 days. It goes out once now.
  Somebody who came back and left again can get it again.
- Fixed: `1.000` uses was read as one use, so a busy account got the "used once" note. The script asks about such a number now.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Customer Success Manager: see which customer needs you this week". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `scripts/week.py` picks one of eight notes per account from a CSV and lists who waits and who must be left alone:
  people who said no, people who just got a message and people who already got this same note. Tests included.
- New: `references/founder-mode.md` is a 30-minute week for under 50 accounts with real default day counts, the eight notes
  and what to say about price, a pause and a refund.
- Changed: a founder who is account manager, support and sales at once is the default. Handing price and renewals to somebody
  else is now the case for a team.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- `references/whatsapp-and-sms.md`: the WhatsApp and SMS rules this job needs, from the official sources with the date they were read. The workflow links it.
- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `customer-success-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
