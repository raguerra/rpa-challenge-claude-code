🌎 **Language:** **English** · [Português](README.pt-BR.md)

# RPA Challenge — Python + Playwright (and an honest comparison with UiPath)

A [RPA Challenge](https://rpachallenge.com/) solution in **Python + Playwright**, built to be robust
to the challenge's trick: the fields' **position** is shuffled on every round, so the bot locates each
input by its **label** (which is stable), never by position (which moves).

> **Where the idea came from:** I saw [Nandan Mullakara's post](https://www.linkedin.com/in/nandanmullakara/)
> showing Claude Code solve the RPA Challenge and framing the shift from traditional RPA to
> *"coded automation"*. I agree with the thesis — but I wanted to add what was missing: **ship the open,
> runnable code, plus the perspective of someone who built 50+ real RPA automations.** Less
> "look how amazing", more "here it is, run it yourself".

---

## What this repository does

1. Downloads `challenge.xlsx` straight from the site (10 records).
2. Clicks **Start**.
3. For each record, fills the 7 fields **locating them by label** and clicks **Submit**.
4. After the 10 rounds, prints the success rate and the time.

### The part that matters (the selector)

```python
# Robust to the shuffle: anchor on the label, not on position.
field = page.locator(f'xpath=//label[normalize-space(.)="{label}"]/following-sibling::input')
```

Practitioner details (found by inspecting the real data, not by guessing):

- The sheet holds **10 real records**, but comes with **many empty rows** at the end (the reader filters
  them out). Even so, the bot **stops when the form disappears** — no hardcoded "10".
- The **phone** comes as a **number** in the sheet; we normalize it to text (otherwise it'd become `123.0`).
- There's an **empty trailing column** (null header) — we filter it.

This is the kind of detail that separates a demo automation from a production one.

---

## How to run

```bash
pip install -r requirements.txt
playwright install chromium
python rpa_challenge.py
```

(To run without a window: `solve(headless=True)`.)

---

## 📄 Documentation (PDD & SDD)

Because real automation isn't just the script — it's the discipline around it. This repo includes
documentation in the same standard I used on enterprise RPA projects:

- **[PDD — Process Definition Document](docs/PDD-RPA-Challenge.pdf)** — the AS-IS/TO-BE process,
  business rules, exceptions and acceptance criteria. *(In Portuguese.)*
- **[SDD — Solution Design Document](docs/SDD-RPA-Challenge.pdf)** — architecture, components,
  the selector strategy, error handling and risks. *(In Portuguese.)*

---

## 🔍 Claude Code × UiPath — the honest comparison

When I was a Digital Solutions Consultant at Capgemini, we had an in-house RPA training program, the
Automation Academy, where I had the pleasure of mentoring many professionals who wanted to learn or
move into RPA. Even though the company had its own training path (straight from Capgemini University),
I liked to give the [RPA Challenge](https://rpachallenge.com/) as a final test.

I've done this challenge myself both with UiPath and with Automation Anywhere v11. And I remember well
how the "hardest" part was always adjusting the selectors. In fact, to this day, in traditional RPA,
fixing a selector — web or desktop — is the biggest pain. Since I started, RPA has changed a lot. A few
days ago n8n shipped a version that automates SAP tasks; that reminded me of projects where we couldn't
script SAP and everything was done through image recognition and keyboard shortcuts.

The other day I saw a post about the RPA Challenge and wanted to do something similar. I asked Claude
Code for an automation that would finish the challenge. I didn't need elaborate prompts: I gave it the
link, described the challenge, and asked it to build the automation. Result: it finished on the first
try, with 100% accuracy.

I'm not saying tools like UiPath will die — but the point is that AI has (greatly) sped up the
automation process. Today, with Claude Code, you can read UiPath files and find errors that used to take
hours. Today, with tools like Playwright, you can map the process and automate it by building RPAs in
Python.

And the tools themselves are already embedding AI. UiPath itself builds complex assigns from a single
prompt. RPA won't disappear — not every solution needs AI — but AI has accelerated, and will keep
accelerating, RPA delivery with more agility and accuracy.

Another important point is documentation. Every change that impacts the bot should be documented, and in
the day-to-day rush many RPAs ended up with stale docs. With Claude Code reading the RPA code, updating
the documentation is now a matter of minutes — sometimes seconds.

My comparison:

| Dimension | UiPath (traditional RPA) | Claude Code (coded automation) |
|---|---|---|
| First version | Fast for simple flows (visual, drag-and-drop) | Very fast: I describe the intent, it plans, tests and iterates on its own |
| Learning curve | Low (low-code) | Requires being able to **read and review** code |
| Robustness to UI change | Fragile selectors; break and need constant maintenance | Semantic/label-based location tends to adapt better |
| Maintenance & versioning | Hard (XAML doesn't produce readable diffs) | Plain Git: PRs, diffs, tests — real engineering |
| Cost | License per bot (heavy at scale) | Execution/token cost (variable, but no per-bot license) |
| Governance & orchestration | **Mature Orchestrator** (queues, SLAs, credentials, monitoring) | Still early — you build the guardrails |
| Legacy (mainframe, SAP, desktop) | **Strong** | Weak — RPA is still needed here |
| Web & API | Good | **Excellent** (Playwright/MCP) |

### My take, as someone who came from RPA

- **Web/API →** worth moving to *coded automation* with guardrails. Exactly the case in this challenge.
- **Legacy (mainframe/SAP/desktop) →** RPA/low-code still wins. Don't force AI where it doesn't fit.
- **Governance at scale →** UiPath's Orchestrator is still a real advantage (queues, SLAs, credentials).
- **What decides isn't the tool, it's who understands** specs, architecture and guardrails.
  Without that, AI becomes *slop* — and slop with access to systems is dangerous.

> **Real number:** here, filling the 10 rounds took **~1.0 s** (wall-clock, with the window open),
> at **100% accuracy**.
>
> ⚠️ Honesty: the "ms" timer the site shows is a **gamified metric of the challenge itself**, measured
> differently — it's not the bot's execution time. Comparing "9ms" to wall-clock seconds is comparing
> different things. The point here isn't to beat a ms record, it's **robustness**: zero dependency on
> position, and the same code passes even with the fields shuffled.

---

## Credits

- Challenge: [rpachallenge.com](https://rpachallenge.com/)
- Inspiration: **Nandan Mullakara's** post on Claude Code and coded automation.
- Author: **Rafael de Andrade Guerra** — RPA & AI Automation · [linkedin.com/in/guerraraffa](https://www.linkedin.com/in/guerraraffa/)

## License

[MIT](LICENSE) © 2026 Rafael de Andrade Guerra
