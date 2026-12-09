# Cut-to-Crew: Rogers fibre-cut agents demo

An executive demo of agentic fibre-cut incident management for Rogers Network Operations.

- **Left half:** the NOC engineer in Microsoft Teams, working with the agents. Agents post findings as adaptive cards, the engineer approves, asks questions, and the incident chat forms with the right people.
- **Right half:** behind the scenes. Route map and incident clock, incident essentials, a board with one lane per activity (Detection, Diagnosis, Coordination, Restoration), and a live trace of every agent call to a Rogers system.

Four scenarios: **A** after-hours cut with no remote OTDR (the hero run), **C** one cut across three field zones, **B** zero-touch with remote OTDR, **D** loss of redundancy at 02:10 ("don't wake me").

It also has a **Today vs agentic** comparison (process side by side, old vs new metrics), a **Value** tab, an **Architecture** tab and a highlighted **Executive walkthrough** for first-time presenters.

> **Keep this repository private.** The story uses Rogers system names, workshop findings and a value model from a draft SOW. All people, IDs, readings and times are fictional.

## Run it

No build step and no dependencies. It runs offline.

- **Locally:** open `index.html` in Edge or Chrome.
- **Single file:** `dist/cut-to-crew.html` has everything inlined. Use it for email or a USB stick.
- **GitHub Pages (private repo, Enterprise):** Settings → Pages → Deploy from branch → `main` / root.

Best on a 1920×1080 screen or projector, browser at 100% zoom.

## Present it

Click **Executive walkthrough** (top right) for a six-page guide, then **Start the demo**.

| Key | Action |
| --- | --- |
| `Space` | Play / pause. Playback always stops at a human approval. |
| `→` | Next step, or approve when a card is waiting |
| `←` | Back one step |
| `R` | Restart the scenario |
| `L` | Swap the board for today's manual process |
| `N` | Presenter notes on or off |

The dots next to the scenario buttons jump to any step. For rehearsal, `index.html#A-7` opens Scenario A at the end of step 7.

## Change the story

Everything the audience sees lives in `assets/scenarios.js`. Edit it without touching the engine (`assets/app.js`).

Each scenario has `legacy` (today's steps), `cards` (the board), `metrics` (old vs new), `summary` (end-of-run KPIs) and `phases`. A phase has a minute on the incident clock, presenter `notes`, optional `asks` (questions the engineer can ask an agent) and an ordered list of `events`:

| Event | What it does |
| --- | --- |
| `["log", agent, system, text]` | Line in the agent trace |
| `["step", cardId, "running" \| "done"]` | Moves a board card; `done` strikes through its "Today" pain |
| `["chat", sender, text, {file}]` | Teams message |
| `["card", sender, {title, text, facts, list, approval, callout, guardrail}]` | Adaptive card. With `approval`, the run waits for a click |
| `["open", "commander" \| "incident"]` | Switches or creates the Teams chat |
| `["system", text]` | Grey Teams system line |
| `["tick", essential]` | Ticks an incident essential |
| `["map", {segment, cutKm, bandM, rawKm, tech, techAt, crew, crewLabel, pins, protectionActive}]` | Updates the route map |

After editing, rebuild the single-file copy with `python build.py`.

## Sources

- Rogers CBO workshop on fibre-cut detection and response, 8 December 2026: Teams transcript, Mural board, future-vision concept deck.
- Draft Forward Deployed Engineering SOW (Epics 1–3, value outcomes, value model).

## Next steps

- Swap in a Rogers data pack: a real route with OTDR traces, alarm samples, cut volumes and cost per hour.
- Optional live AI: route selected agent answers through an Azure AI Foundry endpoint behind a small API (never put keys in the browser).
- Real Teams cards: post the approval cards through a Teams bot or Power Automate.
