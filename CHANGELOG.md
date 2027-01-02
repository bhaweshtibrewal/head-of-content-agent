# Changelog

All notable changes to Head of Content are listed here. Versions follow semantic versioning.

## v0.5.4

Fixes to `content_audit.py`. Run it again if you used `--only` together with `--log`.

- Fixed: with `--only /blog/` every post in your log outside the blog was marked retire, also when it had visits. Those posts are left out now and the run says how many.
- Fixed: a post in the log without a slash in front (`blog/one`) and a post with an accent in its address were not matched with the export. They were marked retire.
- Fixed: a page that had clicks in the older export and is gone from the new one was not mentioned with `--before`. It is listed as slipping now.
- Fixed: on a site with addresses such as `?p=12` all posts were added up as one page.
- Fixed: a search query that is itself a web address made the run stop at "has no column for page".
- Fixed: `1.000` in a German sheet was read as 1 impression.
- Fixed: an answer under `facts_ok` that is neither yes nor no ("no, price changed") was passed over in silence. The run names those posts now.
- Fixed: a crash on a log row without an address, on `nan` as a number, on a broken CSV and on an `--out` folder that does not exist. Each one is a plain message with exit code 2 now.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Head of Content: decide what to write next and what to retire". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

Fixes to `content_audit.py`.

- Fixed: a small .zip that unpacks to a huge CSV filled the memory. A CSV over 50 MB is now refused before it is read. A real export has at most 1,000 rows.
- Fixed: a damaged or locked .zip stopped with an error trace. It now says so and ends with exit code 2.

## v0.5.0

- New `scripts/content_audit.py`: reads a Search Console export, compares each page with your own pages at a similar position and lists what to fix, retitle, push, merge or retire, sorted by the extra clicks it could bring. It says which pages it could not judge.
- The rule "1,000 impressions and under 1% clicks" is gone: click rates differ by position, so your own pages are the measure now.
- The default is one person with a few hours a month. A team of writers is optional.
- The worked example starts with one founder and four hours. The small team follows.
- `examples/` holds an invented export and list of posts. Tests run in CI.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `head-of-content-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Upgraded after the crew review: new workflow steps, references, a worked example and named hand-offs.
