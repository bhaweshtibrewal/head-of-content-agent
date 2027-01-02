<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Head of Content Agent: See which page of your blog is worth your next hour. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Head of Content: decide what to write next and what to retire

AI content strategy agent: an AI agent skill for any AI assistant or agent.

<h3>See which page of your blog is worth your next hour.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/head-of-content-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of content_audit.py on an invented Search Console export: a title to rewrite, a page to push and two pages to merge." width="100%"></picture></p>

</div>

**Head of Content Agent** is a free, open-source AI agent skill. It reads a Search Console export and says which page to fix, retitle, push, merge or retire first. It also runs an editorial engine: calendar, briefs, a strict edit checklist, publishing, corrections and a monthly audit. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A post that stopped being true comes first</h3>

<img align="right" src="assets/row-1.svg" alt="A post that stopped being true comes first: quoted from the worked example" width="470">

Give it your list of posts and it puts wrong facts before clicks.

<br clear="all">

<h3>A better title, not a new post</h3>

<img align="right" src="assets/row-2.svg" alt="A better title, not a new post: quoted from the worked example" width="470">

Sometimes the best work this month is on a page you already have.

<br clear="all">

<h3>Every piece answers one question</h3>

<img align="right" src="assets/row-3.svg" alt="Every piece answers one question: quoted from the worked example" width="470">

A brief names the reader, what the top results lack and the only claims the writer may use.

<br clear="all">

**What it won't do:** keyword research (use the [Head of SEO Agent](https://github.com/bhaweshtibrewal/head-of-seo-agent)), writing the draft (use the [Content Writer Agent](https://github.com/bhaweshtibrewal/content-writer-agent)) or running social channels (use the [Social Media Manager Agent](https://github.com/bhaweshtibrewal/social-media-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Which page is worth your next hour

`content_audit.py` reads a Search Console export and compares each page with your own pages at a similar position. Part of
a captured run on the invented export in `examples/`:

```text
$ python3 content_audit.py Pages.csv
9 pages, 3 to work on, up to 182 more clicks in a period like this one

1. TITLE  /blog/reduce-no-shows  +113 clicks
   4,510 impressions, 23 clicks (0.5%), position 5.8: similar pages get 3.0%
   Rewrite title, description and first paragraph. Keep the address.
```

It also finds posts close to page one, two addresses for one question and pages that slip. It names the pages it could
not judge.

- **Audit from an export.** `scripts/content_audit.py` marks each page fix, title, push, slipping, merge or retire and sorts by the extra clicks it could bring.
- **Made for one person.** The month is filled by the hours you have. Writers, editors and checkers are optional.
The Head of Content agent runs an editorial engine end to end.

Its style guide starts from configurable house writing defaults: outcome first, short plain sentences, terms
defined on first use, no long dashes, no comma before the final "and" and no hype words. The brand keeps or changes
each one.

1. **Plan to capacity.** A content calendar where every row names a real reader question and fits what the writers can carry.
2. **Brief.** One brief per piece: question, reader, angle, gap in the top results, allowed claims and sources.
3. **Edit.** A line edit and claim check, then a strict checklist and a starter style guide.
4. **Publish.** Metadata, site checks, live confirmation and a publish log.
5. **Repurpose.** Each live article becomes a newsletter section, three social posts and a short video script.
6. **Correct.** Same-day fixes and a correction log when something stops being true.
7. **Audit and refresh.** A monthly read of the same export, against the one before.
8. **AI content at volume.** A shared fact digest stays a draft until checked, and every piece passes a cut-only CLEAN
   / HOLD gate before it ships.
9. **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/head-of-content-agent.md`, detects what it can
   and asks at most 3 questions with defaults (never a secret, never over your edits).

It writes the calendar, briefs, edited drafts and logs as Markdown in your project.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-content-agent
cd head-of-content-agent/examples
python3 ../skills/head-of-content-agent/scripts/content_audit.py Pages.csv | head -12
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/head-of-content-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only head-of-content-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

The skill works first and sets up later. It asks for one file (the Search Console export) and answers with a sorted list. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/head-of-content-agent.md` (this role's answers). If they are missing it detects what it can from your project,
asks at most 3 short questions with a default for each and shows what it will save before saving it. Say "skip" to use
the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a secret (only
the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/head-of-content-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers, customers or quotes. Never let a writer do it either.
- Every piece answers one real question a reader asks. If you cannot name the question, it is not ready to brief.
- If a piece cannot be made accurate now, park it and publish the next ready one instead.
- Pieces under a real person's name, quotes attributed to a person, guest posts and newsletters need that person's yes.
- Plan only what the writers can carry. A calendar above capacity is fiction.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Set up our blog" or "restart the blog after a pause."
- "Draft a style guide for the blog from our house writing defaults."
- "Plan next month's content."
- "Brief the writer on these three topics."
- "Edit this draft and get it ready to publish."
- "This post describes a feature we removed."
- "Audit everything we have published" or "which posts should we refresh?"
- "Turn this article into a newsletter section and social posts."
- "Turn our best articles into an e-book" or "build a checklist resource."

## Example prompts

```text
Set up a content engine for our blog. We sell payroll software to small restaurants.
Here are 20 questions our customers ask: <paste>. Build the calendar and brief the first three.

Edit this draft against your checklist and tell me if it can ship: <paste or path>.

Audit every article in content/blog/ against our current feature list.

Here is last month's search console export: <paste>. Which posts should we refresh first and why?

We have one writer at two pieces a week. Plan next month and say what does not fit.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Head of Content Agent is one folder in the open Agent Skills format (`skills/head-of-content-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/head-of-content-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install head-of-content-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/head-of-content-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only head-of-content-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-content-agent
mkdir -p ~/.agents/skills && cp -R head-of-content-agent/skills/head-of-content-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Head of Content Agent?

Head of Content Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It reads a Search Console export and says which page to fix, retitle, push, merge or retire first. It also runs an editorial engine: calendar, briefs, a strict edit checklist, publishing, corrections and a monthly audit.

### Does Head of Content Agent work with my AI assistant?

Yes. Head of Content Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Head of Content Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Head of Content Agent installed?

Run `npx skills add bhaweshtibrewal/head-of-content-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Head of Content Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install head-of-content-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/head-of-content-agent
/plugin install head-of-content-agent@head-of-content-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/head-of-content-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/head-of-content-agent
cp -R head-of-content-agent/skills/head-of-content-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/head-of-content-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/head-of-content-agent/SKILL.md          the workflow (Agent Skills format)
skills/head-of-content-agent/references/       playbooks, templates and checklists the workflow loads
skills/head-of-content-agent/references/ai-content-at-volume.md   reference
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/head-of-content-agent/scripts/content_audit.py   the sorted list from a Search Console export
examples/                         an invented export and list of posts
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
pip install skills-ref && agentskills validate skills/head-of-content-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/head-of-content-agent/issues/new?template=agent-got-it-wrong.yml&agent=Head%20of%20Content%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/head-of-content-agent/edit/main/skills/head-of-content-agent/SKILL.md), change it and press the green button. GitHub makes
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

Head of Content Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
