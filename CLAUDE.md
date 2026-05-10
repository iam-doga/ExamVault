# ExamVault — Project Handoff Document

> This file is the complete context for continuing the ExamVault build. Read it entirely before doing anything.

## User Profile

- **Name**: Nitish, 23, male, OBC category
- **Background**: MBA (tier-3), 3 years as a derivatives trader, financial investigative writer (portfolio at nitishadhikari.com)
- **ADHD**: Medicated, manageable. Friction kills momentum. Tends toward overoptimization. Needs systems that push toward DOING, not organizing.
- **Not a programmer**: Explain everything in plain English. Trust their visual instinct.
- **Communication style**: Direct, impatient with fluff, values sharp analytical thinking and strategic pushback
- **Study style**: Reads on laptop, learns by solving/writing (NOT note-taking). Answer writing is their primary learning method. 4-6 hours/day.

## Exam Priority

1. **IRDAI Grade A** (MOST URGENT — notification could drop any day, May-Jul 2026)
2. **SEBI Grade A** (notification expected Oct-Nov 2026, Phase 1 Dec 2026)
3. **NABARD Grade A** (notification Jul-Aug 2026)
4. RBI Grade B (skipping 2026 cycle)

## Subject Strengths & Weaknesses

- **Strong**: Management (MBA), Markets/Derivatives/Math (3yr trading), Microeconomics, English writing
- **Mid**: Finance (strong on math/markets, weak on policy/inclusion), Economics (micro good, macro weak)
- **Weak**: Commerce & Accountancy (weakest), Macro-economics
- **Starting from zero**: Insurance, Agriculture, ESI (Economic & Social Issues)

## What's Already Built in This Vault

### Content (213 markdown files):
- **154 concept notes** in `01-Concepts/` — one per topic across 9 subjects (Insurance 18, ESI 23, Finance 20, Economics 17, Management 10, Commerce 23, Costing 15, Company Law 9, Agriculture 19). Each has `irdai_probability`, `sebi_probability`, and `answer_practiced` in frontmatter.
- **26 model answer files** in `03-Practice/Essay-Bank/IRDAI-Model-Answers/` — 15 Paper II long answers + 1 short answers compilation (20 answers) + 5 Paper III insurance + 5 Paper III management
- **1 case study practice file** in `03-Practice/Essay-Bank/IRDAI-Case-Study-Practice.md` — 5 case studies (Paytm, Kerala floods, Star Health, Tata AIA, PMFBY)
- **9 flashcard decks** in `03-Practice/Flashcards/` — 170 cards in `question::answer` format
- **421 mindmap images** in `_assets/mindmaps/` — extracted from coaching PDFs at 200 DPI
- **IRDAI predictions** in `02-PYQ/IRDAI-Predictions.md` — every syllabus topic mapped to probability tier
- **Raw PYQ database** in `02-PYQ/_Raw-PYQ-Database.md` — every actual question from IRDAI 2017/2023/2024 + RBI 2023/2024
- **IRDAI selection strategy** in `05-Daily/_Selection-Strategy.md` — selection math, score targets, Bloom's taxonomy analysis, question predictions, tactical playbook
- **SEBI selection strategy** in `05-Daily/_SEBI-Selection-Strategy.md` — MCQ strategy, subject distribution (406 PYQs analyzed), "30-40-30" attempt rule
- **8-week IRDAI study plan** in `05-Daily/IRDAI-Study-Plan.md`
- **Practice workflow** in `03-Practice/_Practice-Workflow.md`
- **Onboarding guide** in `START HERE.md`
- **9 subject MOCs** in `00-Subjects/` — all linked to concept notes
- **4 templates** in `_templates/` — daily note, concept note, PYQ, current affairs

### Installed Plugins:
- Dataview v0.5.68
- Templater v2.20.3
- Spaced Repetition v1.14.1
- Calendar v2.0.0
All in `.obsidian/plugins/`, enabled in `community-plugins.json`.

### Verified Current Data:
File at `/tmp/fact_verification_may2026.md` contains May 2026 verified facts with sources:
- Insurance penetration 3.7%, density $95, 74 insurers (IRDAI Annual Report 2024-25)
- Insurance Amendment Act 2025: Act No. 40, assent 20 Dec 2025, NOT YET COMMENCED
- Bima Sugam launched 17 Sep 2025, transactional Dec 2025, Rs 500 crore
- RBI repo rate 5.25%, CRR 3%, SLR 18% (April 2026 MPC)
- GDP growth 7.4% FY26, fiscal deficit 4.4%
- PMFBY Rs 12,200 crore (Budget 2026-27)
- Ayushman Bharat 43.52 crore cards, 60 crore+ covered
- SEBI Mutual Fund Regulations 2026 effective April 1, 2026
Copy this file into the vault or reference it.

### Downloaded Resources (in ~/Study_Material/IRDAI_Downloaded/):
- IC-38 Life Insurance Agents (485 pages)
- IC-38 General Insurance Agents (449 pages)
- Insurance Amendment Bill 2025 actual text (66 pages)
- IRDAI Annual Report 2024-25 (207 pages)
- IRDAI 2024 Phase 2 Official Paper (4 pages)
- SEBI 2025 Phase 2 Official Handout (10 pages)
- SEBI 2024 Recruitment Notification (28 pages)

### Converted Coaching Material:
1,062 markdown files in `/tmp/exam_converted/` organized by subject. These are EduTap, Testbook, Olive Board coaching chapters converted from PDF. Need to be moved to a permanent location (currently in /tmp).

## THE REDESIGN PLAN (What Needs to Be Built)

### The Problem With Current Vault
The vault was built as a REVISION system (reference notes for someone who already knows the material). But the user is a BEGINNER on insurance/IRDAI topics and INTERMEDIATE on others. The notes are uninviting, bland, written in reference-manual language, and assume expert Obsidian navigation. The user has ADHD — bland + friction = abandoned.

### The New Vision: Gamified Level-Based Learning System

Transform the vault from a library into a GAME. Each topic becomes a "level" that TEACHES through a briefing, TESTS through a challenge question, and REWARDS through XP/progress tracking.

#### Core Design Principles:
1. **Learn by doing** — answer writing IS the learning method, not note-taking
2. **Zero navigation** — open vault → Dashboard appears → click "Start Today's Level" → do it → done
3. **Game mechanics** — XP, levels, streaks, progress bars, achievements
4. **Teaching voice** — briefings use the user's mental models (trading analogies, plain English, exam traps highlighted)
5. **Self-sufficient** — works without Claude running. Claude enhances when available.
6. **Dark mode, clean minimalism** — NOT trading terminal vibes. Think: modern, elegant, Notion-meets-game-UI
7. **Every level is self-contained** — briefing → challenge → reveal answer → self-score → complete

#### The Level Structure (180 total — 135 Phase 2 + 45 Phase 1 CA):

**Month 1 (45 levels) — Foundation:**
- Week 1-2 (14 levels): Insurance fundamentals
- Week 3 (7 levels): Insurance regulation & current developments
- Week 4 (7 levels): ESI basics (fiscal, monetary, GDP, inflation)
- Week 5 (7 levels): Management core (motivation, leadership, communication, HRD)
- Week 6 (7 levels): Finance essentials (bonds, derivatives, RBI, markets)
- Buffer (3 levels): Review/catch-up

**Month 2 (45 levels) — Application:**
- Same topics at ANALYSIS level — case studies, cross-connections, data interpretation
- Current affairs integration heavy
- SEBI MCQ practice begins

**Month 3 (45 levels) — Mastery:**
- Full mock answers at exam difficulty
- Timed challenges
- Surprise questions from unexpected angles

#### Each Level Note Template:
```markdown
---
level: [number]
title: [topic]
subject: [subject]
exam: [IRDAI/SEBI/ALL]
difficulty: [1-5]
xp: [value]
completed: false
score: 0
date_completed: null
---

> [!level-header]
> Level [X] | [Title] | [★★★☆☆] | [XP] XP
> [Exam] | [Probability tier]

> [!briefing] The Briefing
> [400-600 words teaching the concept in plain language with trader analogies, examples, exam traps, current data points]

> [!challenge] Your Challenge
> [The exam-style question]
> ⏱ [time] minutes | [marks] marks

> [!tip]- Model Answer (click to reveal)
> [The 10/10 answer with data anchors and structure]
> 
> **Score Yourself:**
> - [ ] Did I include [key point 1]?
> - [ ] Did I include [key point 2]?
> - [ ] Did I use a current data point?
> - [ ] Did I structure with numbered points?
> - [ ] Did I end with a forward-looking statement?

> [!deep-dive]- Go Deeper (click to expand)
> 📖 Coaching chapter: [[path to coaching material]]
> 📋 Revision card: [[path to concept note]]
> 🗺️ Mindmap: ![[mindmap path]]
```

#### Plugin Stack to Install:
1. **Minimal theme** (by @kepano) — clean, dark, customizable
2. **Style Settings** — customize Minimal without writing CSS
3. **Homepage** (by mirnovov) — auto-open Dashboard on every launch
4. **Dataview** (already installed) — progress queries
5. **Meta Bind** (by mProjectsCode) — interactive buttons, sliders, toggles IN notes for frictionless progress tracking
6. **Templater** (already installed) — level templates
7. **Spaced Repetition** (already installed) — flashcards
8. **Calendar** (already installed) — visual streak tracking
9. **Custom CSS snippet** for: custom callout types (level-header, briefing, challenge, deep-dive), progress bars, card layouts, game UI elements

#### Dashboard Design:
- Auto-opens on launch (Homepage plugin)
- Shows: streak flame, current level/XP bar, today's level card, subject mastery progress rings, quick actions (flashcards, random challenge, current affairs)
- Powered by Dataview queries reading level frontmatter
- Dark mode, clean minimalism, elegant not flashy

#### Gamification System (Duolingo-inspired):
- **XP**: Each level awards XP based on difficulty (★ = 10 XP, ★★ = 20, ★★★ = 30, ★★★★ = 40, ★★★★★ = 50)
- **Streak**: Maintained by ANY vault activity (completing a level, reviewing flashcards, adding current affairs). Easy to maintain even on bad days. Duolingo research shows this prevents the "I can't do a full session so I skip entirely" ADHD trap.
- **Progress bars**: Visual bars per subject showing % of levels completed
- **Mastery rings**: Circular progress indicators on Dashboard
- **Boss battles**: Certain levels are marked as "boss" (comprehensive challenges) worth 3x XP
- **Scoring**: Self-assessment 1-5 on each level via Meta Bind slider. No manual YAML editing.

#### Color Scheme:
- Dark mode ONLY
- NOT trading terminal vibes
- Clean, modern, elegant — think Notion dark mode or Linear dark mode
- Accent color: user rejected teal/cyan trading terminal feel. Suggest warm accent — soft amber/gold or muted purple/lavender. ASK THE USER.
- Custom callout colors: blue-tinted for briefings, amber for challenges, green for completions, muted for deep-dive sections

#### Content Sources for Writing Levels:
- The 154 existing concept notes (facts, PYQ counts, comparisons)
- The 26 model answer files (challenge answers)
- The coaching material at /tmp/exam_converted/ (teaching examples, explanations)
- The verified data at /tmp/fact_verification_may2026.md (current numbers)
- The predictions at 02-PYQ/IRDAI-Predictions.md (probability tiers)
- The strategies at 05-Daily/_Selection-Strategy.md and _SEBI-Selection-Strategy.md

#### What to Do With Existing Content:
- Move concept notes to `Reference/Concepts/` — they become the "deep dive" reference, not the primary learning material
- Move model answers to `Reference/Model-Answers/` — they get embedded in levels as the "reveal" section
- Move strategies, predictions, PYQ database to `Reference/Strategy/`
- Move coaching material to `Reference/Coaching/` (copy from /tmp/exam_converted/)
- The `Levels/` folder becomes the primary user-facing content
- Flashcards stay in `Practice/Flashcards/`
- Keep _assets/mindmaps/ where they are

## Key Strategic Context

### IRDAI Exam Insights (from deep PYQ analysis):
- Bloom's taxonomy escalation: 2017 recall → 2023 analysis → 2024 regulatory thinking → next exam = synthesis/creation
- Insurance Amendment Act 2025 is near-certain to be asked
- Bima Trinity (Sugam/Vistaar/Vahaak) is near-certain (was short note in 2023, now live)
- Management 20-mark essay rotates: Communication(2023) → Leadership(2024) → HRD or Corporate Governance(next)
- Case studies with real companies are now standard (Zomato 2024)
- Data/graph interpretation in descriptive papers confirmed (2023 + 2024)
- Phase 2 = 85% of final merit. Paper III is 65% Management, 35% Insurance.
- The user's writing ability (Paper I) is worth 20+ marks over average candidates

### SEBI Exam Insights:
- Paper 2 is MCQ (100 marks, 90 min, 1/4 negative marking) with 2/3 weight
- Finance is 29% of MCQ paper — user's trading background is a structural advantage
- Lean System & Innovation had 20 SEBI questions historically — most tested single topic in Costing
- Company Law is SEBI-specific (42 SEBI questions vs 0 RBI questions)
- OBC cutoff 2024: 63.83/100 weighted (Phase 2). 14 OBC seats.

## CONCRETE DESIGN SPECIFICATION (Opus 4.7 needs exact specs, not vague descriptions)

### Color Palette (Dark Mode Only)
```
Background primary:    #1a1b23 (deep charcoal, not pure black)
Background secondary:  #22232d (slightly lighter, for cards/callouts)
Background tertiary:   #2a2b37 (hover states, active elements)
Text primary:          #e8e6e3 (warm off-white, easy on eyes)
Text secondary:        #9a9a9a (muted for labels/metadata)
Accent color:          ASK THE USER — they rejected teal/cyan. Suggest 3 options:
                       Option A: #E8A87C (warm amber/peach — sophisticated, not gaming)
                       Option B: #B4A0E5 (muted lavender — calm, modern)
                       Option C: #7EC8A0 (sage green — grounded, natural)
Briefing callout bg:   #1e2433 (blue-tinted dark)
Challenge callout bg:  #2d2517 (amber-tinted dark)
Success/complete:      #2d4a3e (green-tinted dark)
Deep-dive callout bg:  #1a1b23 (same as background, subtler)
Progress bar fill:     [accent color]
Progress bar track:    #2a2b37
```

### Typography
```
Body font:             "Inter", -apple-system, sans-serif (NOT serif, NOT Georgia)
Heading font:          "Inter", sans-serif (same family, different weight)
Monospace:             "JetBrains Mono", monospace
Body size:             17px
Line height:           1.7
Heading weight:        600
```

### Custom Callout Types (CSS needed)
```
[!level-header]    — full-width card with gradient accent border at top, level number + title + stars + XP
[!briefing]        — blue-tinted background, book icon, teaching content
[!challenge]       — amber-tinted background, trophy icon, the exam question
[!tip]-            — foldable/collapsible, used for "Reveal Model Answer"
[!deep-dive]-      — foldable, muted style, contains reference links
[!score]           — green-tinted when complete, contains Meta Bind slider + complete button
[!progress]        — horizontal progress bar, rendered via CSS
```

### Layout Principles
```
Max content width:     750px (readable line length)
Card border radius:    8px
Card padding:          20px
Card spacing:          16px
Sidebar width:         260px (left), 260px (right)
No visible borders on cards — use subtle background color difference instead
Shadows: none (flat design, not Material)
```

## IMPORTANT NOTES FOR THE NEW SESSION

1. **Coaching material already moved** — it's at `~/ExamVault/Reference/Coaching/` (1,256 files). Verified facts at `~/ExamVault/Reference/fact_verification_may2026.md`.
2. **Ask the user about accent color** — show the 3 options above. They rejected teal/cyan.
3. **The user has Claude Code till June 1** — design the system to be self-sufficient after that.
4. **Don't overengineer** — the user explicitly warned against this multiple times.
5. **The user doesn't believe in note-taking** — don't build systems that require them to write notes. Answer writing IS their learning method.
6. **The coaching material (EduTap) is "boring but good"** — use it as deep-dive reference, not primary content.
7. **Each level briefing should be written in the user's voice** — trading analogies, plain English, direct, no academic fluff.

## OPUS 4.7 EXECUTION NOTES

Based on Anthropic's official prompting best practices (https://platform.claude.com/docs/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices):

1. **Opus 4.7 follows instructions LITERALLY.** Do not use vague language like "make it pretty" — use the exact hex codes and CSS specs above.
2. **Opus 4.7 spawns FEWER subagents by default.** You MUST explicitly tell it to spawn subagents for parallel level writing: "Spawn 5 subagents, each writing ~27 levels. Do this in a single message with multiple Agent tool calls."
3. **Opus 4.7 uses tools LESS often.** Explicitly instruct: "Use the Write tool to create each file. Do not describe what you'll write — WRITE IT."
4. **Opus 4.7 has warm cream/serif design defaults.** The color spec above overrides this — follow it exactly.
5. **Use xhigh effort** for this task. It's the best setting for agentic coding work.
6. **Set max output tokens to 64k+** if configurable.
7. **Be explicit about scope.** "Apply this formatting to EVERY level note, not just the first one."
