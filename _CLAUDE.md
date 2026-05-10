# ExamVault Schema

## Purpose
This is an exam preparation knowledge base for Indian financial regulatory exams:
- **IRDAI Grade A** (most urgent — prep started May 2026)
- **SEBI Grade A** (General stream)
- **NABARD Grade A**
- **RBI Grade B**

All four share overlapping syllabi in Economics, Finance, Management, and ESI. Exam-specific subjects: Insurance (IRDAI), Agriculture (NABARD), Company Law and Costing (SEBI/RBI), Commerce & Accountancy (SEBI/RBI/NABARD).

## Architecture

### 00-Subjects/
Maps of Content (MOCs) — one per subject. Each MOC links to all concept notes in that subject. These are navigation hubs, not content pages. When a new concept note is created, add a wikilink to the relevant MOC.

### 01-Concepts/
One note per concept, organized by subject folder. Each note is a MERGED synthesis from multiple coaching sources (EduTap, Testbook, Olive Board, etc.). Never duplicate a concept — merge into existing note.

**Required note structure:**
- Frontmatter: subject, topic, subtopics, exams, pyq_count, priority, last_reviewed
- Quick Summary (2-3 sentences, exam-focused)
- Core Concepts (what the examiner wants you to know)
- Key Comparisons (tables — frequently tested in prelims)
- PYQ Patterns (frequency, year-wise trends, trick patterns)
- Active Recall Questions (3-5 self-test prompts)
- Related Concepts (wikilinks to other concept notes)
- Exam Relevance table (which exam, which phase, how often)

**Priority levels:**
- `critical` — top 20% by PYQ frequency, appears in 3+ exams
- `high` — regular PYQ appearances, core syllabus topic
- `medium` — occasional PYQ appearances, supplementary topic
- `low` — rarely asked, edge-case topic

### 02-PYQ/
Previous Year Questions database. Two views:
- `by-topic/` — all PYQs for a concept collected in one file (e.g., `by-topic/Monetary-Policy-PYQs.md`)
- `by-exam/` — questions from a specific exam+year (e.g., `by-exam/IRDAI-2023-Phase1.md`)
- `_PYQ-Analysis.md` — frequency matrix, topic-wise heatmap, predictions, gap analysis

When adding PYQs, update both views and increment `pyq_count` in the relevant concept note frontmatter.

### 03-Practice/
- `Flashcards/` — Spaced repetition cards in `question::answer` format (one file per topic, compatible with Obsidian Spaced Repetition plugin)
- `Essay-Bank/` — Descriptive questions + model answers organized by subject, probable topics for upcoming exams

### 04-Current-Affairs/
Daily news notes linked to syllabus topics. One file per day. Format: date, headlines, wikilinks to relevant concept notes. Focus on: RBI circulars, IRDAI regulations, SEBI orders, Union Budget updates, agricultural policy, insurance sector developments.

### 05-Daily/
Daily study notes and plans.
- `IRDAI-Study-Plan.md` — the master 8-week plan (most urgent exam)
- Daily notes follow the `_templates/daily-note.md` template

### _assets/
Images only — mindmap PNGs, diagrams, screenshots of important tables. Referenced via `![[filename.png]]` syntax. No PDFs (keep vault lightweight).

### _templates/
Templater-compatible templates for note creation. Used with the Templater community plugin.

## Conventions

### Linking
- All wikilinks use `[[Note Name]]` format (not full paths)
- MOCs link to concept notes; concept notes link to related concepts and PYQ files
- Every concept note must be reachable from its subject MOC

### Frontmatter
- YAML format, always present
- Dates in `YYYY-MM-DD` format
- Arrays use `[]` inline syntax for short lists

### Tags
- Subject: `#subject/economics`, `#subject/finance`, `#subject/management`, `#subject/commerce`, `#subject/costing`, `#subject/company-law`, `#subject/agriculture`, `#subject/insurance`, `#subject/esi`
- Exam: `#exam/irdai`, `#exam/sebi`, `#exam/nabard`, `#exam/rbi`
- Priority: `#priority/critical`, `#priority/high`, `#priority/medium`, `#priority/low`
- Type: `#type/concept`, `#type/pyq`, `#type/flashcard`, `#type/essay`, `#type/current-affairs`, `#type/daily`
- Phase: `#phase/prelims`, `#phase/mains`, `#phase/both`

### Filenames
- Use Title-Case-With-Hyphens for concept notes (e.g., `Monetary-Policy.md`)
- No emojis in filenames
- PYQ files: `{Topic}-PYQs.md` (by-topic) or `{Exam}-{Year}-{Phase}.md` (by-exam)

## Operations

When Claude Code is run in this vault:

### Ingest workflow
User provides a file (PDF, image, text) from coaching material:
1. Read the file content
2. Identify which concepts are covered
3. For each concept: create new note OR merge into existing note in `01-Concepts/{Subject}/`
4. Update the subject MOC in `00-Subjects/` with new wikilinks
5. If PYQs are present: add to both `02-PYQ/by-topic/` and `02-PYQ/by-exam/`
6. Generate flashcards in `03-Practice/Flashcards/`
7. Report: what was added, what was merged, what needs review

### Study guidance
User asks "what should I study today?":
1. Read `05-Daily/IRDAI-Study-Plan.md` — check current week's topics
2. Scan `01-Concepts/` frontmatter for `last_reviewed` dates — find stale topics
3. Check `priority` levels — surface critical topics not reviewed in 5+ days
4. Suggest: 2 new topics to learn, 3 topics to revise, 1 essay topic to practice

### Concept query
User asks about a topic:
1. Search `01-Concepts/` for matching notes
2. Synthesize answer with PYQ patterns and exam relevance
3. Suggest related concepts for deeper study
4. If no note exists: offer to create one

## User Context
- Has ADHD — keep friction LOW. Don't suggest complex workflows or multi-step processes.
- Strong: Management (MBA background), Markets/Derivatives (3 years as a trader), Microeconomics
- Weak: Commerce & Accountancy (new), Insurance (new), Agriculture (new), ESI (new)
- Studies 4-6 hours/day on laptop only
- Learns best by: reading synthesized notes, then solving PYQs immediately after
- Not a programmer — explain any technical steps in plain English
- Current priority: IRDAI Grade A (most urgent), then SEBI, then NABARD/RBI
