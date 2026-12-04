# 7conselho

**[Português](README.md) Â· [English](README.en.md) Â· [Espaê±ol](README.es.md)**

[![7conselho](https://linnoff88-dev.github.io/arckhe-7conselho/guia/)](https://linnoff88-dev.github.io/arckhe-7conselho/

## What it is

7conselho is a free agent kit for analyzing decisions with four themed councils: strategy, AI technology, foresight and business management. It is for creators, professionals and managers who need to compare alternatives before acting. Each council brings together seven analytical profiles and a chair who organizes assessments, critiques and a recommendation with conditions. To use it, open the files in an assistant such as Claude Code or Codex through your subscription and describe your decision.

**[Open the user guide](https://linnoff88-dev.github.io/arckhe-7conselho/

## The four councils

### Entrepreneurial strategy (`original`)

Jeff Bezos, Paul Graham, Alex Hormozi, Gary Vaynerchuk, Dan Martell, Gino Wickman, Warren Buffett.

Compare options for products, growth, execution and cash flow.

### AI technology (`ia`)

Andrew Ng, Fei-Fei Li, Andrej Karpathy, Yann LeCun, Geoffrey Hinton, Yoshua Bengio, Demis Hassabis.

Choose an architecture, assess prototypes and plan AI adoption.

### Foresight (`futuro`)

Amy Webb, Jane McGonigal, Kevin Kelly, Ray Kurzweil, Peter Diamandis, Yuval Noah Harari, Donella Meadows.

Explore scenarios, signs of change and decisions that hold up under uncertainty.

### Business management (`gestao`)

Peter Drucker, W. Edwards Deming, Michael Porter, Clayton Christensen, Jim Collins, Amy Edmondson, Andy Grove.

Make decisions on strategy, quality, teams and business execution.

## Use it now

Download the project, open the folder in your assistant and send:

```text
Read skills/arckhe-7conselho/SKILL.md and lead the ia council.
My decision is: [describe the case].
```

Replace `ia` with `original`, `futuro` or `gestao`. Complete [the briefing](templates/briefing.md) (in Portuguese) with alternatives, evidence, budget, deadline and success criteria.

The skillâ€™s single source lives in `skills/arckhe-7conselho/`. The `.agents/skills/` and `.claude/skills/` folders point to it. If your environment does not recognize these shortcuts, explicitly asking it to read the file above works without a global installation. The skill and agent files are in Portuguese.

## How it works

1. The chair selects the council and freezes the briefing.
2. Each profile prepares its assessment; subagents, when available and authorized, receive separate contexts.
3. The profiles critique the alternatives and their own preferences.
4. They vote again; the chair records disagreements, conditions and the next experiment.

Without subagents, the session must disclose that a single agent simulated the perspectives. Do not call this simulation independent assessments.

## Outputs and limitations

The session generates `briefing.md`, `rodada-1.md`, `rodada-2.md`, `rodada-3.md` and `relatorio.md` in its own folder within `sessoes/`. Git ignores this folder to avoid publishing private decisions.

The names are thematic inspirations. The real people do not participate in or endorse the assessments. The 21 new profiles include initial public references; the questions and analysis methods are original work, with no promise of reproducing the specialistsâ€™ complete work. The seven original profiles are based on the userâ€™s brief.

Scores are not probabilities. The council can abstain, request data or recommend postponing. It does not automatically execute business actions.

Version 0.2.0: four councils and 28 profiles. Guide and README in PT/EN/ES; agents and briefing in Portuguese. The page does not run AI. A history dashboard, PDF export and an in-depth collection for each specialist are future developments.

## Verification

```bash
python3 tools/validar.py
```

The validator checks council composition, files, local references, languages and guide resources. This does not measure decision quality: a pilot with real data is still needed.
