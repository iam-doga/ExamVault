#!/usr/bin/env python3
"""
Classify parsed problems to user's existing 81 quant-subtype files.

Reads parsed JSONL from tg_parse.py output. For each problem:
  1. Inspect pdf_file (caption hint) and question text.
  2. Apply per-topic keyword rules to assign a subtype.
  3. If no rule matches, fall back to the topic's "general" bucket
     (which gets distributed to the dominant subtype later).

Output: one JSONL per subtype:
    ~/ExamVault/_tools/tg_staging/classified/<topic_dir>/<subtype_file>.jsonl
Plus a coverage report.

Topic dir name == ExamVault dir name (e.g. "04_ratios").
Subtype file name == ExamVault file basename WITHOUT .md (e.g. "a_simple_division").
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

# ---------------------------------------------------------------------------
# RULES
# ---------------------------------------------------------------------------

# Each entry: (regex pattern, subtype filename without .md)
# Order matters — first match wins. Patterns checked against pdf_file +
# first 300 chars of question text combined (case-insensitive).
TOPIC_RULES: dict[str, list[tuple[str, str]]] = {
    "01_simplification": [
        (r"\bbodmas\b|order of operation", "a_bodmas"),
        (r"approximat", "b_approximation"),
        (r"decimal|fraction", "c_decimals_fractions"),
        (r"\bsqrt\b|square\s*root|cube\s*root|root\s+approximation", "d_root_approximation"),
        # Default for simplification PDFs: bodmas (calculation drills)
        (r".*", "a_bodmas"),
    ],
    "02_number_series": [
        (r"missing[ _]term|missing[ _]number|find\s+the\s+missing", "j_missing_term"),
        (r"wrong[ _]number|wrong[ _]term|odd\s+one|find\s+the\s+wrong", "k_wrong_number"),
        (r"alphanumeric|alpha[- ]?numeric|letter\s+series", "i_alphanumeric"),
        (r"fibonacci", "h_fibonacci"),
        (r"factorial|\bn!\b", "g_factorial"),
        (r"prime\s+series|prime\s+number\s+series", "f_prime_series"),
        (r"cube\s+(?:based|series)|cubic\s+series|cube\s+root\s+series", "e_cube_based"),
        (r"square\s+(?:based|series)|square\s+root\s+series", "d_square_based"),
        (r"alternating|alternat", "c_alternating"),
        (r"ratio\s+series", "b_ratio"),
        (r"difference\s+series|arithmetic\s+series", "a_difference"),
        # Default for number_series content
        (r".*", "j_missing_term"),
    ],
    "03_percentages": [
        (r"successive|consecutive\s+percentage", "b_successive"),
        (r"population", "c_population"),
        (r"mixture|concentration|alligation", "d_mixture_concentration"),
        (r"profit|loss|discount|marked", "e_pl_discount"),
        (r"salary|expenditure|income(?!\s*tax)|saving", "f_salary_expenditure"),
        (r"marks|exam|pass|fail|score", "g_marks_passing"),
        (r"geometric|area|length|breadth|side", "h_geometric_area"),
        (r"comparison|ratio.*percentage|percentage.*ratio", "i_comparison_ratio"),
        (r"reverse|original\s+price", "j_reverse"),
        (r"percentage\s+point|pp[-_\s]vs|change\s+vs\s+percentage", "k_pp_vs_change"),
        (r"\btax\b|income\s*tax", "l_tax_income"),
        (r"weighted", "m_weighted"),
        (r".*", "a_basic"),
    ],
    "04_ratios": [
        (r"chain\s*proportion|fourth\s+proportional|three\s+ratios", "b_chain_proportion"),
        (r"compound\s+ratio|duplicate\s+ratio|triplicate\s+ratio", "c_compound"),
        (r"inverse\s+ratio|inversely\s+proportional", "d_inverse"),
        (r"componendo|dividendo", "e_componendo_dividendo"),
        (r"directly\s+proportional|indirectly\s+proportional|direct\s+and\s+inverse", "f_direct_indirect"),
        # Most "Based_On_*" GUIDELY PDFs are simple-division ratio problems
        (r".*", "a_simple_division"),
    ],
    "05_averages": [
        (r"weighted\s+average", "b_weighted"),
        (r"odd|even\s+number", "c_odd_even"),
        (r"harmonic\s+mean", "d_harmonic"),
        (r"replac|moving\s+average|new\s+person|leaves|joins", "e_moving_replacement"),
        (r".*", "a_simple"),
    ],
    "06_profit_loss": [
        (r"partnership.*withdraw|withdraw.*partnership", "h_partnership_withdrawal"),
        (r"compound\s+partnership|time[ _-]ratio.*invest", "g_partnership_compound"),
        (r"partnership", "f_partnership_simple"),
        (r"break[ _-]?even", "e_break_even"),
        (r"wholesale|retail", "d_wholesale_retail"),
        (r"dishonest|cheat|false\s+weight|fake\s+(?:weight|measure)", "c_dishonest_seller"),
        (r"marked\s+price|MRP|discount", "b_marked_price_discount"),
        (r".*", "a_basic_pl"),
    ],
    "07_si_ci": [
        (r"deferred|annuity", "h_deferred_annuity"),
        (r"rate\s+reversal|reversed\s+rate|interchange.*rate", "g_rate_reversal"),
        (r"instal?ment|equal\s+yearly|EMI", "f_instalment"),
        (r"two\s+rate|two\s+different\s+rate|2\s+rates", "e_two_rate"),
        (r"fractional\s+time|fraction\s+of\s+(?:a\s+)?year|half[- ]?year(?:ly)?\s+compound", "d_fractional_time"),
        (r"difference.*ci.*si|ci\s*-\s*si|ci\s+minus\s+si", "c_ci_si_difference"),
        (r"compound\s+interest|\bCI\b", "b_ci_direct"),
        (r"simple\s+interest|\bSI\b", "a_si_direct"),
        (r".*", "a_si_direct"),
    ],
    "08_mixtures": [
        (r"replac|removed|withdrawn", "c_replacement_removal"),
        (r"alternate\s+cross|cross\s+method|alligation", "b_alternate_cross"),
        (r"concentration", "d_concentration"),
        (r"three\s+(?:liquids|mixtures)|multi[- ]?component", "e_multi_component"),
        (r".*", "a_medial"),
    ],
    "09_tsd_boats_trains": [
        (r"two\s+boats|boats?\s+meet", "f_two_boats"),
        (r"upstream|downstream|stream", "d_upstream_downstream"),
        (r"still\s+water", "e_still_water"),
        (r"train.*train|two\s+trains", "h_train_train"),
        (r"pole|platform|tunnel|bridge.*train", "g_train_pole_platform"),
        (r"variable\s+speed|changing\s+speed|different\s+speed", "c_variable_speed"),
        (r"average\s+speed", "b_average_speed"),
        (r"multi[- ]?route|relay", "i_multi_route"),
        (r".*", "a_basic_dst"),
    ],
    "10_time_work_pipes": [
        (r"alternat.*(?:pipe|inlet|outlet)|alternating\s+pipe", "h_alternating_pipe"),
        (r"leak", "g_leak"),
        (r"LCM\s+method|combined\s+work", "f_lcm_combo"),
        (r"inlet|outlet|cistern|tank|pipe", "e_inlet_outlet"),
        (r"alternat.*day|alternat(?:e|ing)\s+work", "c_alternating_days"),
        (r"men\s*invariant|same\s+number\s+of\s+(?:men|workers)", "d_men_invariant"),
        (r"efficiency", "b_efficiency_ratio"),
        (r".*", "a_basic_rate"),
    ],
    "11_quadratic": [
        (r"age|years\s+ago|years\s+hence", "c_age_based"),
        (r"reverse\s+roots|sum\s+and\s+product\s+of\s+roots|find\s+the\s+equation", "d_reverse_roots"),
        (r"factor", "b_direct_factoring"),
        # Most quadratics are "compare X and Y" two-equation problems (the IRDAI standard)
        (r".*", "a_pair_comparison"),
    ],
}

# Hard-drop patterns. Problems matching these are excluded entirely from
# the verified bank. The reason: they reference DI charts/tables/graphs
# that aren't present in the markdown — unusable without the visual.
# Match against the underscore-flattened filename + question text.
HARD_DROP_DI_PATTERNS = re.compile(
    r"\bpie[- ]?chart\b|\bbar\s+graph\b|\bline\s+graph\b|\btable\s+chart\b|\bcaselet\b"
    r"|\bmissing\s+table\b|\bcumulative\s+di\b|\bfunnel\b|\bradar\b"
    r"|\bbubble\s+chart\b|\bdouble\s+bar\b|\bpie\s+and\s+bar\b|\bbar\s+and\s+line\b",
    re.IGNORECASE,
)
# Question text DI-context phrases (table/graph references)
HARD_DROP_QUESTION_PATTERNS = re.compile(
    r"study\s+the\s+(?:following|given)\s+(?:table|graph|pie|bar|chart|information)"
    r"|the\s+(?:following|given)\s+(?:table|pie\s+chart|bar\s+graph|line\s+graph|chart)"
    r"|in\s+the\s+(?:given\s+)?(?:table|pie|bar|line\s+graph)"
    r"|as\s+(?:shown|given)\s+in\s+the\s+(?:table|graph|chart|figure)"
    r"|the\s+graph\s+(?:above|below|shows|represents)"
    r"|refer\s+to\s+the\s+(?:table|chart|graph)",
    re.IGNORECASE,
)


def classify_problem(problem: dict, source_topic: str) -> str | None:
    """
    Returns "<topic_dir>/<subtype_file>" path component, or None to DROP.

    Drop cases:
      - Filename indicates DI source (chart/graph/table/caselet)
      - Question text references an absent DI table/graph
    """
    pdf_file = problem.get("pdf_file", "") or ""
    question = problem.get("question", "") or ""
    # Underscore-flatten so filename keywords match space-separated regexes
    haystack_filename = pdf_file.replace("_", " ").lower()
    haystack_combined = f"{haystack_filename}\n{question[:400].lower()}"

    # Hard drops first — DI-context problems are unusable without chart visual
    if HARD_DROP_DI_PATTERNS.search(haystack_filename):
        return None
    if HARD_DROP_QUESTION_PATTERNS.search(question):
        return None

    # Apply within-topic rules
    rules = TOPIC_RULES.get(source_topic, [])
    for pat, subtype in rules:
        if re.search(pat, haystack_combined, re.IGNORECASE):
            return f"{source_topic}/{subtype}"
    return f"{source_topic}/_unclassified"


# Map parsed JSONL filename (without .jsonl) -> topic dir
PARSED_TO_TOPIC: dict[str, str] = {
    "simplification":   "01_simplification",
    "number_series":    "02_number_series",
    "percentages":      "03_percentages",
    "ratios":           "04_ratios",
    "averages":         "05_averages",
    "profit_loss":      "06_profit_loss",
    "si_ci":            "07_si_ci",
    "mixtures":         "08_mixtures",
    "tsd":              "09_tsd_boats_trains",
    "time_work":        "10_time_work_pipes",
    "quadratic":        "11_quadratic",
    # batch_2 supplementary pulls
    "partnership":      "06_profit_loss",
    "boats":            "09_tsd_boats_trains",
    "trains":           "09_tsd_boats_trains",
    "pipes":            "10_time_work_pipes",
    "proportion":       "04_ratios",
}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--parsed-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()

    parsed_dir = Path(args.parsed_dir).expanduser().resolve()
    out_dir = Path(args.out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    # subtype_path -> list of problems (deduped by question hash)
    by_subtype: dict[str, list[dict]] = {}
    seen_questions: set[str] = set()
    stats: dict[str, dict[str, int]] = {}  # topic -> {subtype: count}

    for jsonl in sorted(parsed_dir.glob("*.jsonl")):
        topic = PARSED_TO_TOPIC.get(jsonl.stem)
        if not topic:
            print(f"SKIP unknown parsed file: {jsonl.name}")
            continue
        stats.setdefault(topic, {})

        with jsonl.open() as f:
            for line in f:
                p = json.loads(line)
                if "error" in p:
                    continue
                # Dedupe by question fingerprint
                q_norm = re.sub(r"\s+", " ", (p.get("question") or "").lower()).strip()[:200]
                if q_norm in seen_questions:
                    continue
                seen_questions.add(q_norm)

                target = classify_problem(p, topic)
                if target is None:
                    stats.setdefault("_dropped_di", {})
                    stats["_dropped_di"]["count"] = stats["_dropped_di"].get("count", 0) + 1
                    continue
                p["assigned_subtype"] = target
                by_subtype.setdefault(target, []).append(p)
                topic_part, subtype_part = target.split("/", 1)
                stats.setdefault(topic_part, {})
                stats[topic_part][subtype_part] = stats[topic_part].get(subtype_part, 0) + 1

    # Write per-subtype JSONL
    for target, problems in by_subtype.items():
        topic_dir, subtype = target.split("/", 1)
        out_topic = out_dir / topic_dir
        out_topic.mkdir(parents=True, exist_ok=True)
        out_path = out_topic / f"{subtype}.jsonl"
        with out_path.open("w") as fout:
            for p in problems:
                fout.write(json.dumps(p, ensure_ascii=False) + "\n")

    # Coverage report
    report_path = out_dir / "_coverage_report.md"
    with report_path.open("w") as fr:
        fr.write("# Verified-bank coverage report\n\n")
        fr.write(f"Total unique problems (deduped): {sum(len(v) for v in by_subtype.values())}\n\n")
        for topic in sorted(stats):
            total = sum(stats[topic].values())
            fr.write(f"## {topic}  ({total} problems)\n\n")
            fr.write("| Subtype | Full+Partial |\n|---|---|\n")
            for subtype, count in sorted(stats[topic].items(), key=lambda t: -t[1]):
                fr.write(f"| {subtype} | {count} |\n")
            fr.write("\n")

    print(f"Classified {sum(len(v) for v in by_subtype.values())} unique problems into {len(by_subtype)} buckets")
    print(f"Coverage report: {report_path}")


if __name__ == "__main__":
    main()
