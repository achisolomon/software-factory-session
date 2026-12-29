---
marp: true
theme: factory
paginate: true
title: Software Factory
description: TechGym session on software factories
---

<!-- _class: title -->
<!-- _paginate: false -->

# Software Factory

Adi, Achi and Shani · TechGym

---

## Six questions for this session

1. What is a software factory, from where each of us stands?
2. Which factories exist today, commercial and open source?
3. What do context, compute and sandboxing have to do with it?
4. When can you trust it, and where does a person stay in the middle?
5. What comes next: a company factory?
6. How does one developer manage all the work it starts?

---

<!-- _class: part -->

<div class="no">1</div>

# What is a software factory?

---

## Three of us, three views

<div class="cols">
<div>

### Adi

<span class="todo">Coming soon</span>

</div>
<div>

### Achi

A team of specialists, not one clever agent. Each has one job, and the line stops for my approval at the decisions that matter.

</div>
<div>

### Shani

How it works inside an organization: who sends work in, who owns the line, and where people make the decisions.

</div>
</div>

<!--
About two sentences each, in your own words. A disagreement here is good: it sets up the rest of the session.
If you get stuck, finish these: "A factory is...", "I trust it when...", "I still do...".
Shani: what a software factory is in an organization, and how it works day to day. Who may start a run, who maintains the checks and the context, and who answers when a run gets stuck?
-->

---

## The difference is who takes the next step

| | You do | The machine does |
|---|---|---|
| Autocomplete | Write the code | Finishes your line |
| Chat | Ask, copy, run, ask again | Answers |
| Agent | Watch one task | Works until it thinks it's done |
| Factory | Set the goal, judge the result | Moves work between steps, and checks it |

<p class="end">With an agent, you are the conveyor belt.</p>

<!--
Opening question: which row did you work in yesterday? Most people are in two or three at once, and that's fine.
The definition we argue for: it becomes a factory when work moves to the next step, and gets checked, without you pushing it.
-->

---

## A ticket goes in, a trusted PR comes out

<img class="diagram" src="diagrams/line.svg" alt="A ticket starts triage, build, verify and pull request. People clarify vague tickets, unblock stuck runs and decide on the merge.">

<!--
Walk the line once, left to right. Solid lines are the normal path. Dashed lines are the exceptions that call a person.
The question to plant: which of these boxes does your team already have?
What starts a run is a real choice: every new ticket, or a person pressing go? Opening it to every ticket needs a triage gate and permissions.
-->

---

## Demo: Open Software Factory

<div class="cols" style="--n: 2">
<div>

### What to watch

- Triage picks how much process the job needs
- Developer, tester and architect are separate agents
- "Done" means the checks were run again, not that the agent said so

</div>
<div>

### Try it after

An open source plugin for Claude Code.

[github.com/achisolomon/<br>open-software-factory](https://github.com/achisolomon/open-software-factory)

[opensoftwarefactory.ai](https://opensoftwarefactory.ai/)

</div>
</div>

<!--
Achi runs the demo.
Small live job from the README: "team lead, fix the typo in the log message". It takes the fast path: developer, architect review, tester.
Fallback if the network fails: the recorded run at the top of the README. Download it beforehand.
-->

---

<!-- _class: part -->

<div class="no">2</div>

# Which factories exist today?

---

## Four different things get called a factory

| | What you get | Examples |
|---|---|---|
| Hosted service | The whole line, run for you | Factory, Devin, Warp Oz |
| Open source factory | A line you can read and change | OpenHands, Open Software Factory |
| Blueprint | A spec or reference to build from | Symphony, Attractor |
| Building block | One part, such as the sandbox | E2B, Modal, Daytona |

<p class="end">Before you compare two tools, check that they are in the same row.</p>

<!--
The rows are our own grouping, and some tools fit two. Symphony is a spec with a reference implementation.
Ask the room to place the tool they use.
-->

---

## Commercial: you rent the line

| | What starts a run | Where it runs |
|---|---|---|
| Factory | Signals such as bug reports and feedback | Cloud, self-hosted or air-gapped |
| Devin | Slack, Teams, Linear, Jira, API | Devin's cloud, or your terminal |
| GitHub Copilot cloud agent | Prompts, schedules, repo events | Cloud sandbox or GitHub Actions |
| Warp Oz | A mention or an event | Warp-hosted or self-hosted |

<!-- _footer: "Vendor pages, read 29 December 2026. Links in SOURCES.md." -->

<!--
A sample, not a ranking. Other names people will raise: Cursor cloud agents, Codex cloud, Claude Managed Agents, Kiro.
Also raise this ClaudeDevs post: is this the end of custom software factories? https://x.com/claudedevs/status/2124959436640858475
-->

---

## Open source: you own the line

| | What it is | What starts a run | License |
|---|---|---|---|
| OpenHands | Self-hosted agent hub | Schedule, webhook | MIT |
| Symphony (OpenAI) | Spec and preview | A Linear board | Apache |
| addyosmani/factory | For Claude Code and Codex | Hourly, or a PR | MIT |
| Gas Town | Many agents in parallel | You | MIT |
| Open Software Factory | Specialist agents, Claude Code | You | AGPL-3.0 |

<!-- _footer: "Project READMEs, read 29 December 2026. Links in SOURCES.md." -->

<!--
Longer list: github.com/aganoob/awesome-software-factories
Disclose that Open Software Factory is Achi's.
-->

---

## Rent, adopt or build: ask what is special about your line

<div class="cols">
<div>

### Rent

Your flow is close to standard, and your code may run on a vendor's terms.

</div>
<div>

### Adopt

You want to read and change the gates, but not write the plumbing.

</div>
<div>

### Build

Your checks, environments or permissions fit nothing on the shelf.

</div>
</div>

<p class="end">The model is the easy part to swap. Your checks and your context are not.</p>

<!--
Our opinion, not a finding. Ask for hands: who rents, who adopted, who built?
Second question: at which level do you build it? Personal, team or department?
-->

---

<!-- _class: part -->

<div class="no">3</div>

# Context, compute and sandboxing

---

## Every run needs three answers

<div class="cols">
<div>

### Context

What does it know?

Too little, and it guesses.

</div>
<div>

### Compute

Where does it work?

Too weak, and it can't check itself.

</div>
<div>

### Sandbox

What can it touch?

Too open, and one bad run hurts.

</div>
</div>

<p class="end">When a run fails, ask which of the three was missing before you blame the model.</p>

<!--
Use this as the map for the section. The next three slides take one column each.
-->

---

## Context: the agent knows only what reaches it

| Source | What it gives | What happens without it |
|---|---|---|
| Ticket | Intent and acceptance criteria | It builds the wrong thing, well |
| Repo | Code, standards, how to run tests | It invents its own conventions |
| History | Past decisions and corrections | It repeats last month's mistake |
| Runtime | Logs, previews, real behavior | It can't tell if the change works |

<p class="end">Keep it in shared places. Rules in one developer's local file help one developer.</p>

---

## Compute: where the factory runs decides what it can do

| | Good at | The catch |
|---|---|---|
| Your laptop | Your setup and logins already work | Stops when the lid closes, and can reach all you can |
| Your own servers | Close to internal systems, your rules | You run and patch it |
| Vendor cloud | Many runs at once, nothing to maintain | Your full product may not start there |

<!--
A large product with many services often can't be started on the agent's machine.
A common compromise: tests and lint on the VM first, then end-to-end checks in the PR's own environment.
-->

---

## Sandboxing: decide what a bad run can touch

| Boundary | What separates runs | Protects you from |
|---|---|---|
| Git worktree | Files only | Agents overwriting each other |
| Container | Processes, on a shared kernel | Most accidents |
| gVisor | A second kernel in user space | Many kernel exploits |
| MicroVM | Its own kernel | Untrusted code, best of the four |

<p class="end">A strong box with production keys inside is still dangerous. Limit network and secrets too.</p>

<!--
A worktree is not a security boundary. It only stops parallel runs from colliding.
Firecracker is the common microVM; E2B uses it. Modal uses gVisor.
-->

---

<!-- _class: part -->

<div class="no">4</div>

# Trust, and the person in the middle

---

## One agent, one long prompt, and it skipped the tests

Picture a factory that takes a ticket to a finished PR, with the whole flow written in one prompt.

- **It picks its own steps.** It decides the tests can be skipped.
- **It doesn't last.** It won't stay awake or wake up to see the PR through.
- **It asks too much.** It reports "blocked" on things it could answer itself.

<p class="end">Is that a bad prompt, or the wrong job for a prompt?</p>

<!--
An illustration of common failures.
Let the room answer before the next slide.
-->

---

## Let the pipeline own the order, and the agent own the step

<div class="cols" style="--n: 2">
<div>

### Code decides

- Which step comes next
- Whether tests and lint passed
- When to wake up: CI failed, preview is up
- When to stop: three tries, then a person

</div>
<div>

### The agent decides

- What the ticket means
- How to change the code
- Why a test failed
- How to answer a review comment

</div>
</div>

<p class="end">An agent can't skip a step it doesn't control.</p>

<!--
This is our answer to the case: split one long session into short runs with separate triggers, and pass state through the ticket and the PR.
Hooks are a second layer. In Open Software Factory, docs/TRUST.md lists which rules are enforced by code and which rely on prompts.
A different agent, or model, can check each step.
-->

---

## Trust is built in four floors, and prose comes last

<div class="floors">
<div><b class="n">4</b><b>A little prose</b><span>Rules, skills, AGENTS.md</span></div>
<div><b class="n">3</b><b>Verification</b><span>The agent shows it works, on video or in a run</span></div>
<div><b class="n">2</b><b>Lint, types, tests</b><span>A machine checks every change and says what to fix</span></div>
<div><b class="n">1</b><b>The code itself</b><span>Design that makes the mistake hard to write</span></div>
</div>

<p class="end">Every time you correct the agent, turn the correction into a check.</p>

<!-- _footer: "Lauren Tan's talk, as explained by Yonatan Gross: yonyon.ai/he/guides/four-floors-of-trust" -->

<!--
Read from the bottom up.
The guide reports about 11,000 PRs in a month with about 0.5% reverted. Those are the team's own numbers, from one team, with no comparison group. Say so if you quote them.
-->

---

## Give it more freedom one kind of task at a time

| | The factory may | It moves up when |
|---|---|---|
| Suggest | Comment on a person's PR | People act on most comments |
| Propose | Open a PR that a person reviews | Reviews stop finding real problems |
| Merge | Merge low-risk changes on its own | It stays here only while reverts are rare |

<p class="end">Typo fixes can be on the last row while payments stay on the first.</p>

<!--
Trust belongs to a kind of task, not to the whole factory. One bad result moves that kind of task back down.
Decide what "most" and "rare" mean for your team before you start, not after.
-->

---

## Put people where a mistake is expensive

<div class="cols" style="--n: 2">
<div>

### Let it run

- Triage and duplicates
- Code and tests on a branch
- Fixing flaky CI and review comments
- Opening the PR

</div>
<div>

### Stop and ask

- Merge to main and deploy
- Deleting data, changing a schema
- Performance and scale
- Anything that costs money or touches access

</div>
</div>

<p class="end">A person who approves everything is no longer checking anything.</p>

<!--
Where does the person step in? A GitHub comment, a Slack message, a board. Pick one place.
-->

---

<!-- _class: part -->

<div class="no">5</div>

# What's next: a company factory?

---

## The same loop could run outside engineering

| | Goes in | Comes out | What checks it |
|---|---|---|---|
| Engineering | Ticket | Pull request | Tests, types, CI |
| Support | Customer question | Answer | Policy, then the customer |
| Finance | Invoice | Booked entry | Reconciliation |
| Marketing | Brief | Campaign | Mostly a person's taste |

<p class="end">Engineering went first because its work can be checked. Who writes the tests for the rest?</p>

<!--
The rows are our illustrations, not case studies.
Tomasz Tunguz's version of the parts: shared context, skills and specs, an execution trace, and a curator loop.
-->

---

## Is a process ready for its own factory?

1. **Can you write down what "good" looks like?** If not, nothing can check it.
2. **Can you undo a bad result?** A PR can be reverted. A sent email can't.
3. **Does the context live somewhere an agent can read?** Or only in people's heads?
4. **Does one person own the result?** A factory can't be accountable.

<p class="end">Four yeses: try it. One no: fix that first.</p>

<!--
Exercise: pick one process outside engineering, such as support replies or invoices, and run it through the four questions with the room.
-->

---

## Or is "factory" the wrong picture?

<div class="cols" style="--n: 2">
<div>

### Tomasz Tunguz

"A factory is an operations project, not a model purchase."

</div>
<div>

### Noah Brier

"It's a software company, not a software factory."

His worry: features, products and systems that are fundamentally misaligned.

</div>
</div>

<p class="end">A factory makes more of what you ask for. Someone still has to ask for the right thing.</p>

<!-- _footer: "tomtunguz.com, 22 November 2026 · every.to, 14 August 2026" -->

---

<!-- _class: part -->

<div class="no">6</div>

# How do I manage all this work?

---

<!-- _class: big -->

## Starting a task is now cheap. Coming back to it is not.

Every run you start returns as a question, a review or a failure. The bottleneck moves from writing code to your attention.

<!--
Ask the room: how many agent runs do you have open right now? How many do you remember the reason for?
-->

---

## Work in rounds, not on every ping

| | What you do | What the factory does |
|---|---|---|
| Start of day | Choose the tasks, write clear tickets | Runs them |
| Focus time | Your own deep work, no pings | Collects questions, retries failures |
| Midday round | Answer everything in one go | Continues |
| End of day | Review PRs, merge or send back | Takes the long jobs overnight |

<!--
This is a suggestion to argue with, not a method we have measured.
The rule underneath: you go to the factory at set times. It interrupts you only for something urgent.
Ask: what would count as urgent on your team?
-->

---

## Protect your attention like any scarce resource

- **Limit open work.** Finish a review before you start a run.
- **One inbox.** Questions, failures and finished PRs arrive in one place.
- **Batch the questions.** Each comes with a suggested answer.
- **Make returning easy.** Every PR says why, what and the proof.
- **Measure it.** Count your minutes per finished task, not only PRs.

<!--
Open Software Factory puts attention first among its KPIs: owner minutes, questions asked, and the share of questions that already had a recommended answer. See docs/kpis.md.
-->

---

## Start with one step, then extend the line

1. Pick one step your team already repeats, such as code review.
2. Make its checks automatic before you make it autonomous.
3. Every few runs, turn your corrections into new checks.
4. Add the next step when you have stopped double-checking this one.

---

## Your turn

- What starts a run on your team, and who may start one?
- Which step would you never let it do alone?
- Has anyone got one agent to run the whole line reliably?
- What do you do while five runs are working?

<!--
If the room is quiet, go back to the "it skipped the tests" slide and ask what they would change first.
-->
