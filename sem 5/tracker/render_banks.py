#!/usr/bin/env python3
"""Render the topic-wise PYQ question banks (Markdown) from the verified records.

    python3 render_banks.py            # AADS only (the default)
    python3 render_banks.py AADS SE    # any of AADS, SE, ML, DP

Reads   source/papers/*.json and source/topics.json (the same data the tracker uses)
Writes  sem 5/<subject folder>/PYQs/<bank>.md, and for AADS, SE and DP the paper-by-paper
        <transcribed>.md next to it.

A paper's PDF is the record's "file" (repo-relative), else sem 5/<subject folder>/<paper_id>.pdf;
its figure crops are in <pdf folder>/images/<pdf name>/. A bank holds only its own subject's papers.
"""
import collections
import datetime
import difflib
import json
import os
import re
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
SOURCE = HERE / "source"
TOPICS = json.loads((SOURCE / "topics.json").read_text(encoding="utf-8"))
TODAY = datetime.date.today().isoformat()

SUBJECTS = {
    "SE": {
        "dir": "software/PYQs",
        "bank": "SE_PYQ_Question_Bank.md",
        "transcribed": "SE_PYQs_Transcribed.md",
        "title": "Software Engineering",
        "code_line": "B.Sc. (Hons.) Computer Science · Semester V · DSC-15 · UPC 2342013503 · University of Delhi (UGCF 2022)",
        "current": {
            "bsc-5-sem-computer-science-software-engineering-1114-2025": "the Semester V DSC-15 paper itself",
            "ug-4-sem-software-engineering-4271-2025": "the UGCF DSE/GE version of Software Engineering",
        },
        "scope": "every Software Engineering paper in the clghub dataset: the 2025 Semester V paper, the Semester IV papers of the older schemes (2012-2024), the 2025 DSE/GE paper and a 2015 B.Tech paper. Software Engineering moved from Semester IV to Semester V with UGCF, and the syllabus stayed close to Pressman throughout, so the old papers are fair practice.",
    },
    "ML": {
        "dir": "ML/PYQs",
        "bank": "ML_PYQ_Question_Bank.md",
        "transcribed": "ML_PYQs_Transcribed.md",
        "title": "Machine Learning",
        "code_line": "B.Sc. (Hons.) Computer Science · UGCF 2022 syllabus (DSC-17 for earlier batches; a Semester V paper for 2024 admissions) · University of Delhi",
        "current": {
            "ba-5-sem-machine-learning-2336-2025": "the 2025 UGCF Machine Learning paper (set for B.A. (Prog.) Semester V)",
        },
        "scope": "every Machine Learning paper in the clghub dataset: the 2025 UGCF paper (B.A. (Prog.) Semester V) and the B.Sc. (H) CS Semester VI papers of the older LOCF/CBCS syllabus (2019-2024). The 2025 B.Sc. file is the same paper as 2024 and is counted once.",
    },
    "DP": {
        "dir": "DSE/PYQs",
        "bank": "Data_Privacy_PYQ_Question_Bank.md",
        "transcribed": "Data_Privacy_PYQs_Transcribed.md",
        "title": "Data Privacy",
        "code_line": "B.Sc. (Hons.) Computer Science · Semester V · DSE · UPC 2343010010 · University of Delhi (UGCF 2022)",
        "current": {
            "bsc-5-sem-computer-science-data-privacy-1196-2025": "a 2025 Semester V paper on the current syllabus",
            "bsc-5-sem-computer-science-data-privacy-2427-2025": "a 2025 Semester V paper on the current syllabus",
        },
        "scope": "both Data Privacy papers that exist (2025, Sr. Nos. 1196 and 2427). The paper is new, so there are no older ones.",
    },
    "AADS": {
        "dir": "AADS/PYQs",
        "bank": "AADS_PYQ_Question_Bank.md",
        "transcribed": "AADS_PYQs_Transcribed.md",
        "title": "Algorithms and Advanced Data Structures",
        "code_line": "B.Sc. (Hons.) Computer Science · Semester V · DSC-13 · UPC 2342013501 · University of Delhi (UGCF 2022)",
        "current": {
            "bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025": "the first AADS paper set on the new guidelines",
        },
        "guidelines": "sem 5/AADS/Guidelines_Algo_AdvancedDS.pdf",
        "ocr": "a first machine transcription",
        "source": "the clghub PYQ dataset (dudelhi.com scans) for 2024 and Ramanujan College library's website for 2025",
    },
}

ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6}
QTYPE_NAME = {
    "define": "definition", "explain": "explain", "compare": "compare / differentiate", "numerical": "numerical",
    "construct": "construct / design", "proof": "proof", "algorithm": "algorithm", "diagram": "diagram",
    "case-study": "case study", "short-notes": "short note", "justify": "justify / comment", "mcq": "MCQ", "fill": "fill in",
}
BOILER = re.compile(
    r"\b(differentiate|difference|differences|between|among|the|following|followings|write|attempt|any|four|two|three|"
    r"explain|briefly|brief|what|is|are|define|discuss|describe|state|give|with|help|of|a|an|suitable|example|in|and|"
    r"short|notes|note|on|your|answer|justify|how|why|do|you|mean|by|its|it|for|to)\b")


# ---------------------------------------------------------------- files and links
def paper_file(subj, d):
    return d.get("file") or f"sem 5/{SUBJECTS[subj]['dir']}/{d['paper_id']}.pdf"


def images_dir(subj, d):
    folder, name = paper_file(subj, d).rsplit("/", 1)
    return f"{folder}/images/{name[:-4]}"


def also_file(subj, d, other_id):
    """A second filing of the same paper sits next to the first one."""
    return f"{paper_file(subj, d).rsplit('/', 1)[0]}/{other_id}.pdf"


def link(subj, rel):
    """Relative Markdown link target from the subject's PYQ folder to a repo-relative path."""
    rel_path = os.path.relpath(REPO / rel, REPO / "sem 5" / SUBJECTS[subj]["dir"])
    return "/".join(urllib.parse.quote(part) for part in Path(rel_path).parts)


def check_files(subj, papers):
    missing = []
    for d in papers:
        for f in [paper_file(subj, d)] + [also_file(subj, d, x) for x in d.get("also_filed_as", [])]:
            if not (REPO / f).is_file():
                missing.append(f)
        for q in d["questions"]:
            for im in q["images"]:
                if not (REPO / images_dir(subj, d) / im).is_file():
                    missing.append(f"{images_dir(subj, d)}/{im}")
    if missing:
        raise SystemExit(f"{subj}: missing files:\n  " + "\n  ".join(missing))


# ---------------------------------------------------------------- papers
def load():
    papers = collections.defaultdict(list)
    for f in sorted((SOURCE / "papers").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d["subject"] in SUBJECTS:
            papers[d["subject"]].append(d)
    for s in papers:
        papers[s].sort(key=lambda d: (-d["year"], d["paper_id"]))
    return papers


def kind(subj, d):
    """Course tag (AADS / DAA / Algorithms) where a subject mixes courses, else ""."""
    name = d["paper_name"].lower()
    for needle, tag in SUBJECTS[subj].get("kinds", []):
        if needle.lower() in name:
            return tag
    return ""


def own(subj, d):
    return kind(subj, d) in ("", "AADS")


def course_short(d):
    c = d["course"]
    if "Tech" in c:
        base = "B.Tech CS"
    elif "B.A." in c:
        base = "B.A. (Prog.)"
    elif c.startswith("DSE/GE"):
        base = "DSE/GE paper"
    else:
        base = "B.Sc. (H) CS"
    return f"{base} Sem {d['semester']}"


def paper_tag(d):
    """Short identity of a paper used in every entry."""
    bits = [course_short(d)]
    if d["scheme"] and d["scheme"] != "DSE/GE":
        bits.append(d["scheme"])
    if d["upc"]:
        bits.append(f"UPC {d['upc']}")
    if d["sr_no"]:
        bits.append(f"Sr. {d['sr_no']}" + (f" (set {d['set']})" if d["set"] else ""))
    elif d["set"]:
        bits.append(f"set {d['set']}")
    return " · ".join(bits)


def marks_str(q):
    m = q["marks"]
    if m is None:
        return "marks not printed separately"
    m = int(m) if float(m).is_integer() else m
    return f"{m} mark" + ("" if m == 1 else "s")


def label_str(q):
    lab = q["label"]
    if lab.endswith("-OR"):
        return f"Q{lab[:-3]} (OR choice)"
    return f"Q{lab}"


def ylab(e, multi):
    """Question label, with the paper's year in front when the bank has more than one paper."""
    return f"{e['d']['year']} {label_str(e['q'])}" if multi else label_str(e["q"])


def course_pre(subj, d):
    k = kind(subj, d)
    return f"{k} " if k else ""


def when(subj, d):
    pre = course_pre(subj, d)
    return f"{pre}{d['year']} · Sr. {d['sr_no']}" if d["sr_no"] else f"{pre}{d['year']} · {course_short(d)}"


def topic_title(subj, t):
    for tid, unit, title in TOPICS[subj]["topics"]:
        if tid == t:
            return title
    return t[2:] if t.startswith("x:") else t


# ---------------------------------------------------------------- repeats
def norm_words(q):
    t = (q["stem"] + " " + q["text"]).lower()
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = BOILER.sub(" ", t)
    return t.split()


def digits(q):
    return re.findall(r"\d+(?:\.\d+)?", q["stem"] + " " + q["text"])


def can_merge(a, b):
    r = difflib.SequenceMatcher(None, norm_words(a["q"]), norm_words(b["q"])).ratio()
    data = {"numerical", "case-study", "construct"}
    if a["q"]["qtype"] in data or b["q"]["qtype"] in data or a["q"]["figure"] or b["q"]["figure"]:
        return r >= 0.92 and digits(a["q"]) == digits(b["q"])
    return r >= 0.75


def cluster(entries):
    """Complete-link greedy clustering of entries (newest first)."""
    clusters = []
    for e in entries:
        best = None
        for c in clusters:
            if any(x["d"]["paper_id"] == e["d"]["paper_id"] for x in c):
                continue
            if all(can_merge(e, x) for x in c):
                best = c
                break
        if best is None:
            clusters.append([e])
        else:
            best.append(e)
    return clusters


# ---------------------------------------------------------------- Markdown pieces
def hard_breaks(md):
    """Turn single newlines into Markdown hard breaks (outside code fences) and
    make sure every table starts after a blank line."""
    out, fence = [], False
    lines = md.split("\n")
    for i, line in enumerate(lines):
        st = line.strip()
        if st.startswith("```"):
            fence = not fence
            out.append(line)
            continue
        if fence:
            out.append(line)
            continue
        if st.startswith("|") and out and out[-1].strip() and not out[-1].strip().startswith("|"):
            out[-1] = out[-1].rstrip()
            out.append("")
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        if st and nxt and not st.startswith("|") and not nxt.startswith("|") and not nxt.startswith("```") and not line.endswith("  "):
            out.append(line + "  ")
        else:
            out.append(line)
    return "\n".join(out)


def quote(md):
    return "\n".join("> " + line if line.strip() else ">" for line in md.strip("\n").split("\n"))


def body_md(subj, e):
    q, d = e["q"], e["d"]
    parts = []
    if q["stem"].strip():
        parts.append(q["stem"].strip())
    parts.append(q["text"].strip())
    if q["figure"].strip():
        parts.append("**Figure (described):** " + q["figure"].strip())
    for im in q["images"]:
        parts.append(f"![Q{q['label']} figure]({link(subj, images_dir(subj, d) + '/' + im)})")
    return hard_breaks("\n\n".join(parts))


def meta_md(e, subj):
    q, d = e["q"], e["d"]
    bits = []
    if not own(subj, d):
        bits.append(f"{d['paper_name']} (an older course)")
    bits.append(paper_tag(d))
    choice = q["choice"].strip()
    if q["section"] and "section" not in choice.lower():
        choice = f"Section {q['section']} · {choice}" if choice else f"Section {q['section']}"
    if choice:
        bits.append(choice)
    bits.append(QTYPE_NAME.get(q["qtype"], q["qtype"]))
    if q["relevance"] == "related":
        bits.append("related to the syllabus topic, not named in it")
    elif q["relevance"] == "outside":
        bits.append("outside the current syllabus")
    bits.append(f"[PDF p. {q['page']}]({link(subj, paper_file(subj, d))}#page={q['page']})")
    return "*" + " · ".join(b if b.startswith("[PDF") else b.replace("*", "\\*") for b in bits) + "*"


def head_md(e, subj, prefix=""):
    q, d = e["q"], e["d"]
    cur = " 🆕" if d["paper_id"] in SUBJECTS[subj]["current"] else ""
    return f"{prefix}**{when(subj, d)} · {label_str(q)} · {marks_str(q)}**{cur}"


def notes_md(e):
    q = e["q"]
    ns = [x.strip() for x in (q["marks_note"], q["note"]) if x and x.strip()]
    if not ns:
        return ""
    return "📝 " + " ".join(n if n.endswith(".") else n + "." for n in ns)


def entry_md(e, subj, same_as=None, prefix=""):
    out = [head_md(e, subj, prefix) + "  ", meta_md(e, subj), ""]
    if same_as is None:
        out.append(quote(body_md(subj, e)))
    else:
        out.append(f"> *(same wording as {when(subj, same_as['d'])} · {label_str(same_as['q'])})*")
    n = notes_md(e)
    if n:
        out += ["", n]
    out.append("")
    return "\n".join(out)


def stars(k, n, subj):
    if subj == "DP":
        return " ⭐" if k == n and n > 1 else ""
    r = k / n if n else 0
    return " ⭐⭐⭐" if r >= 0.75 else " ⭐⭐" if r >= 0.5 else " ⭐" if r >= 0.25 else ""


def year_span(years):
    ys = sorted(set(years), reverse=True)
    return ", ".join(str(y) for y in ys)


def topic_stats(entries):
    pids = {e["d"]["paper_id"] for e in entries}
    years = [e["d"]["year"] for e in entries]
    marks = sum(e["q"]["marks"] or 0 for e in entries)
    unmarked = sum(1 for e in entries if e["q"]["marks"] is None)
    return pids, years, marks, unmarked


def fmt_marks(m, unmarked, word=True):
    m = int(m) if float(m).is_integer() else m
    s = f"{m} marks offered" if word else f"{m}"
    if unmarked:
        s += f" (+{unmarked} part" + ("s" if unmarked > 1 else "") + " marked only as a group)"
    return s


def render_entries(subj, entries):
    lines = []
    clusters = cluster(sorted(entries, key=lambda e: (-e["d"]["year"], e["d"]["paper_id"], e["i"])))
    clusters.sort(key=lambda c: (-len(c), -max(x["d"]["year"] for x in c)))
    for c in clusters:
        if len(c) == 1:
            lines.append(entry_md(c[0], subj))
            continue
        apps = " · ".join(f"{course_pre(subj, x['d'])}{x['d']['year']}" + (f" (Sr. {x['d']['sr_no']})" if x['d']['sr_no'] else "")
                          + f" {label_str(x['q'])}" for x in c)
        lines.append(f"**🔁 Asked {len(c)} times:** {apps}")
        lines.append("")
        first = c[0]
        for k, x in enumerate(c):
            same = k > 0 and difflib.SequenceMatcher(None, norm_words(first["q"]), norm_words(x["q"])).ratio() >= 0.97 \
                and (x["q"]["stem"] + x["q"]["text"]).strip().lower() == (first["q"]["stem"] + first["q"]["text"]).strip().lower()
            lines.append(entry_md(x, subj, same_as=first if same else None, prefix="↳ " if k else ""))
    return lines


def render_topic_section(subj, title, entries, n_papers, level="###", star=True):
    pids, years, marks, unmarked = topic_stats(entries)
    lines = [f"{level} {title}" + (stars(len(pids), n_papers, subj) if star and subj != "AADS" else ""), ""]
    if subj == "AADS":
        asked = ", ".join(f"{ylab(e, n_papers > 1)} ({marks_str(e['q'])})" for e in entries)
        lines += [f"**Asked:** {asked} · {fmt_marks(marks, unmarked)}", ""]
        lines += render_entries(subj, entries)
        return "\n".join(lines)
    info = f"Asked in **{len(pids)} of {n_papers}** papers · {year_span(years)} · {fmt_marks(marks, unmarked)} · {len(entries)} question part" + ("s" if len(entries) != 1 else "")
    if any(e["d"]["paper_id"] in SUBJECTS[subj]["current"] for e in entries):
        info += " · 🆕 on a current-syllabus paper"
    lines += [info, ""]
    lines += render_entries(subj, entries)
    return "\n".join(lines)


# ---------------------------------------------------------------- AADS: syllabus section
AADS_SYLLABUS = [
    ("1", "Advanced analysis of algorithms: amortized analysis by the aggregate and accounting methods", "CLRS 16.1, 16.2", "10"),
    ("", "Intractability: polynomial-time reductions; efficient certification and the definition of NP; NP-complete problems up to theorem (8.12)", "KT 8.1, 8.3, 8.4 (up to 8.12)", ""),
    ("2", "String matching: brute force, KMP", "GTM 12.3.1, 12.3.3", "13"),
    ("", "Tries: standard, compressed and suffix tries; search engines", "GTM 12.5", ""),
    ("", "Network flows: the Ford-Fulkerson algorithm for max flow", "KT 7.1", ""),
    ("3", "More on trees: B-trees; 2-4 trees only up to the relation between height and number of nodes (no 2-4 insertion or deletion)", "Drozdek 7.1.1, 7.1.8", "16"),
    ("", "More on graphs: Bellman-Ford; Union-Find data structures, with Kruskal's algorithm as the application", "KT 6.8, 4.6", ""),
    ("4", "Randomization: randomized quicksort, randomized select; skip lists", "CLRS 7.3, 9.2; GTM 9.4 (intro, 9.4.1)", "6"),
]


def aads_syllabus_md(subj, papers):
    cfg = SUBJECTS[subj]
    multi = len(papers) > 1
    gone = [{"d": d, "q": q} for d in papers for q in d["questions"] if q["relevance"] == "outside" or q["topic"].startswith("x:")]
    rel = [{"d": d, "q": q} for d in papers for q in d["questions"] if q["relevance"] == "related"]
    L = ["## Syllabus (new guidelines)", ""]
    L.append(f"From [Guidelines_Algo_AdvancedDS.pdf]({link(subj, cfg['guidelines'])}) (Guidelines for B.Sc. (H) Computer Science "
             "Semester V, NEP UGCF 2022). The section numbers were checked against the books.")
    L.append("")
    L.append("| Unit | Topics | Read | Hours |")
    L.append("|---|---|---|---|")
    for u, t, r, h in AADS_SYLLABUS:
        L.append(f"| {u} | {t} | {r} | {h} |")
    L.append("")
    L.append("CLRS = Cormen et al., *Introduction to Algorithms* 4e. KT = Kleinberg and Tardos, *Algorithm Design*. "
             "GTM = Goodrich, Tamassia and Mount, *Data Structures and Algorithms in C++* 2e. Drozdek = *Data Structures and Algorithms in C++* 4e.")
    L.append("")
    L.append("**What changed from the old (tentative) syllabus**")
    L.append("")
    g = ", ".join(ylab(e, multi) for e in gone)
    L.append("- **Dropped:** List and Iterator ADTs (vectors, lists, sequences) and hash tables. "
             + (f"Questions on them ({g}) are at the end, under \"No longer in the syllabus\"." if gone else ""))
    L.append("- **Added:** amortized analysis by the aggregate and accounting methods (not the potential method or dynamic tables), "
             "and intractability: P, NP, NP-complete, and reductions among Independent Set, Vertex Cover, Set Cover and Set Packing. "
             "SAT, 3-SAT and Circuit-SAT proofs (KT 8.2, and (8.13) onwards) are not in.")
    L.append("- **2-4 trees:** only the structure and the height bound now; insertion and deletion are out. Drozdek draws 2-4 trees "
             "as red-black (vh) trees, so red-black height questions count, but red-black insertion and rotations do not.")
    L.append("- **Moved:** network flows are now in Unit 2; trees and graphs form Unit 3; randomization is Unit 4. "
             "Min cuts (KT 7.2) and the skip-list probability analysis (GTM 9.4.2) are not in.")
    if rel:
        L.append(f"- {', '.join(ylab(e, multi) for e in rel)} {'is' if len(rel) == 1 else 'are'} kept as *related*: answered with a syllabus method, "
                 "but the setting is no longer a listed section.")
    L.append("")
    return L


# ---------------------------------------------------------------- the bank
def build_bank(subj, papers):
    cfg = SUBJECTS[subj]
    T = TOPICS[subj]
    n_papers = len(papers)
    entries = []
    for d in papers:
        for i, q in enumerate(d["questions"]):
            entries.append({"d": d, "q": q, "i": i})
    by_topic = collections.defaultdict(list)
    outside = collections.defaultdict(list)
    for e in entries:
        if e["q"]["relevance"] == "outside" or e["q"]["topic"].startswith("x:"):
            outside[topic_title(subj, e["q"]["topic"])].append(e)
        else:
            by_topic[e["q"]["topic"]].append(e)
    unknown = set(by_topic) - {t[0] for t in T["topics"]}
    if unknown:
        raise SystemExit(f"{subj}: questions tagged with unknown topics {sorted(unknown)}")
    years = [d["year"] for d in papers]
    nq = len(entries)
    span = f"{min(years)}" if min(years) == max(years) else f"{min(years)}-{max(years)}"
    L = [f"# {cfg['title']} · PYQ Question Bank", "", f"**{cfg['code_line']}**", ""]

    if subj == "AADS":
        which = "the only AADS paper so far" if n_papers == 1 else "both AADS papers" if n_papers == 2 else f"all {n_papers} AADS papers"
        srs = ", ".join(d["sr_no"] for d in papers)
        L.append(f"Every question of **{which}** (Sr. {srs}, {nq} parts), sorted by the units and topics of the **new AADS guidelines**. "
                 "Parts on topics the new guidelines dropped are at the end, under *No longer in the syllabus*.")
    else:
        L.append(f"{nq} question parts from {n_papers} papers ({span}), sorted by syllabus unit and topic. Scope: {cfg['scope']}")
    L.append("")
    L.append(f"Every question was read off the scanned paper ({cfg.get('ocr', 'machine OCR from the clghub dataset')}, then checked line by line and mark by mark against the page images). "
             "Wording, spelling and printing slips are kept as printed.")
    L.append("")
    L.append("> **How to read this file**")
    if subj == "AADS":
        L.append("> - Each question starts with **year · Sr. No. · question · marks**. The italic line under it names the paper, "
                 "how the question is chosen, the question type and a link to its page in the PDF.")
        L.append("> - *related* = not literally a guideline section, but answered with a syllabus method.")
        if n_papers > 1:
            cur_d = [d for d in papers if d["paper_id"] in cfg["current"]]
            L.append("> - 🆕 = from " + ", ".join(f"the {d['year']} paper (Sr. {d['sr_no']})" for d in cur_d)
                     + ", set on the new guidelines. Lists like \"2025 Q3(b)\" give the year, then the question.")
    else:
        L.append("> - Each question starts with **year · question number · marks**. The italic line under it names the paper (course and semester, scheme, UPC, Sr. No. and set), how the question is chosen (compulsory, any 4 of 6, OR), the question type and the page in the PDF.")
        L.append("> - 🆕 = from a paper set on the **current** syllabus. 🔁 = the same question was asked in more than one paper; every appearance is listed under it, and ↳ marks the older ones.")
        if subj == "DP":
            L.append("> - ⭐ next to a topic = asked in **both** papers.")
        else:
            L.append("> - ⭐ next to a topic = asked in at least a quarter of the papers, ⭐⭐ in half, ⭐⭐⭐ in three quarters.")
    L.append("> - \"Marks offered\" counts optional questions too, so it is more than a paper's total.")
    L.append("> - 📝 lines are notes: marks printed for a whole group, printing mistakes, a second topic.")
    L.append("")
    if cfg["transcribed"]:
        L.append(f"Paper by paper, in exam order: [{cfg['transcribed']}]({cfg['transcribed']}).")
        L.append("")
    if subj == "AADS":
        L += aads_syllabus_md(subj, papers)

    # exam pattern
    cur = [d for d in papers if d["paper_id"] in cfg["current"]]
    L.append("## Exam pattern")
    L.append("")
    for d in cur:
        L.append(f"**{d['year']} · {d['paper_name']} · {paper_tag(d)}** ({cfg['current'][d['paper_id']]})")
        L.append("")
        L.append(f"- Duration {d['duration']}, maximum marks {d['max_marks']}.")
        L.append(f"- {d['pattern']}")
        for ins in d["instructions"]:
            if "roll no" in ins.lower():
                continue
            L.append(f"- Instruction: {ins}")
        L.append("")

    # papers table
    L.append("## Papers in this bank")
    L.append("")
    L.append("| Year | Paper (as printed) | Course · Sem | Scheme | UPC | Sr. No. · Set | Time · Marks | Parts here | PDF |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for d in papers:
        cov = "" if d["coverage"] == "full" else " (relevant only)"
        pdf = " ".join([f"[PDF]({link(subj, paper_file(subj, d))})"]
                       + [f"[copy]({link(subj, also_file(subj, d, x))})" for x in d.get("also_filed_as", [])])
        cur_m = " 🆕" if d["paper_id"] in cfg["current"] else ""
        cells = [str(d["year"]) + cur_m, d["paper_name"], course_short(d), d["scheme"] or "-"]
        cells += [d["upc"] or "-", f"{d['sr_no'] or '-'}{(' · ' + d['set']) if d['set'] else ''}",
                  f"{d['duration']} · {d['max_marks']}", f"{len(d['questions'])}{cov}", pdf]
        L.append("| " + " | ".join(cells) + " |")
    L.append("")
    L.append("### Paper details")
    L.append("")
    for d in papers:
        L.append(f"**{course_pre(subj, d)}{d['year']} · Sr. {d['sr_no'] or '-'} · {d['paper_name']}** ({course_short(d)})")
        L.append("")
        L.append(f"- Pattern: {d['pattern']}")
        if d["admissions"]:
            L.append(f"- Admissions: {d['admissions']}")
        L.append(f"- Exam: {d['exam_type']}")
        if d["coverage"] != "full":
            L.append("- Coverage: only the questions on the current syllabus are in this bank.")
        if d["year_note"]:
            L.append(f"- Year: {d['year_note']}")
        if d.get("also_filed_as"):
            L.append(f"- Same paper also filed as: {', '.join(x + '.pdf' for x in d['also_filed_as'])}")
        for n in d["notes"]:
            L.append(f"- Note: {n}")
        L.append("")

    # heat map
    L.append("## Topic heat map")
    L.append("")
    if subj == "AADS":
        L.append("Which topics come up, and for how many marks, by the units of the new guidelines.")
        L.append("")
        L.append("| Unit | Topic | Asked | Marks offered |")
        L.append("|---|---|---|---|")
        for tid, unit, title in T["topics"]:
            es = by_topic.get(tid, [])
            c1 = ", ".join(f"{ylab(e, n_papers > 1)} ({marks_str(e['q']).replace(' marks', '').replace(' mark', '')})" for e in es) or "-"
            pids, ys, m, um = topic_stats(es) if es else (set(), [], 0, 0)
            L.append(f"| {unit[1:]} | {title} | {c1} | {fmt_marks(m, um, word=False) if es else 'not asked yet'} |")
        for title, es in sorted(outside.items(), key=lambda kv: -len(kv[1])):
            pids, ys, m, um = topic_stats(es)
            c1 = ", ".join(ylab(e, n_papers > 1) for e in es)
            L.append(f"| - | *No longer in the syllabus:* {title} | {c1} | {fmt_marks(m, um, word=False)} |")
        L.append("")
    else:
        L.append("Which topics come up, how often, and for how many marks. Units and topics follow the official DU syllabus.")
        L.append("")
        L.append("| Unit | Topic | Papers | Years asked | Marks offered | 🆕 |")
        L.append("|---|---|---|---|---|---|")
        for tid, unit, title in T["topics"]:
            es = by_topic.get(tid, [])
            if not es:
                L.append(f"| {unit[1:]} | {title} | 0 | not asked yet | - | |")
                continue
            pids, ys, m, um = topic_stats(es)
            cur_flag = "🆕" if any(e["d"]["paper_id"] in cfg["current"] for e in es) else ""
            L.append(f"| {unit[1:]} | {title} | {len(pids)}/{n_papers}{stars(len(pids), n_papers, subj)} | {year_span(ys)} | {fmt_marks(m, um, word=False)} | {cur_flag} |")
        for title, es in sorted(outside.items(), key=lambda kv: -len(kv[1])):
            pids, ys, m, um = topic_stats(es)
            L.append(f"| - | *Outside syllabus:* {title} | {len(pids)}/{n_papers} | {year_span(ys)} | {fmt_marks(m, um, word=False)} | |")
        L.append("")

    # units
    for unit, utitle in T["units"].items():
        L.append(f"## {utitle}")
        L.append("")
        for tid, u, title in T["topics"]:
            if u != unit:
                continue
            es = by_topic.get(tid, [])
            if not es:
                L.append(f"### {title}")
                L.append("")
                L.append("Not asked in any paper yet. It is still in the syllabus.")
                L.append("")
                continue
            L.append(render_topic_section(subj, title, es, n_papers))
    if outside:
        if subj == "AADS":
            L.append("## No longer in the syllabus")
            L.append("")
            src = sorted({(e["d"]["year"], e["d"]["sr_no"]) for es in outside.values() for e in es}, reverse=True)
            L.append("These parts of the " + " and ".join(f"{y} paper (Sr. {sr})" for y, sr in src)
                     + " are on topics the new guidelines dropped. Skip them unless you have time.")
        else:
            L.append("## Outside the current syllabus")
            L.append("")
            L.append("These come from older papers and are not in the current DU syllabus. They are kept so the bank is complete; skip them unless you have time.")
        L.append("")
        for title, es in sorted(outside.items(), key=lambda kv: -len(kv[1])):
            L.append(render_topic_section(subj, title, es, n_papers, star=False))
    L.append("---")
    L.append("")
    L.append(f"Built {TODAY} with `sem 5/tracker/render_banks.py`. Source: {cfg.get('source', 'the clghub PYQ dataset (dudelhi.com scans, PaddleOCR-VL)')}, with every question "
             "checked against the page images. Question counts are leaf parts: 1(a), 1(b), ... each count once.")
    L.append("")
    return "\n".join(L), entries


# ---------------------------------------------------------------- paper by paper
def render_paper(subj, d, level="##"):
    cfg = SUBJECTS[subj]
    L = []
    cur = " 🆕" if d["paper_id"] in cfg["current"] else ""
    L.append(f"{level} {d['year']} · Sr. No. {d['sr_no'] or '-'}{(' · Set ' + d['set']) if d['set'] else ''} · {d['paper_name']}{cur}")
    L.append("")
    L.append("| Field | Value |")
    L.append("|---|---|")
    L.append(f"| Course | {d['course']} |")
    L.append(f"| Semester | {d['semester']} |")
    if d["scheme"]:
        L.append(f"| Scheme | {d['scheme']} |")
    if d["admissions"]:
        L.append(f"| Admissions | {d['admissions']} |")
    L.append(f"| Unique Paper Code | {d['upc'] or 'not printed'} |")
    L.append(f"| Duration · Max marks | {d['duration']} · {d['max_marks']} |")
    L.append(f"| Exam | {d['exam_type']} |")
    if d["year_note"]:
        L.append(f"| Year | {d['year_note']} |")
    pf = paper_file(subj, d)
    L.append(f"| PDF | [{pf.rsplit('/', 1)[1]}]({link(subj, pf)}) |")
    L.append("")
    if d["instructions"]:
        L.append("**Instructions to candidates**")
        L.append("")
        for k, ins in enumerate(d["instructions"], 1):
            L.append(f"{k}. {ins}")
        L.append("")
    L.append(f"**Pattern:** {d['pattern']}")
    L.append("")
    if d["notes"]:
        L.append("> **Notes on this paper**")
        for n in d["notes"]:
            L.append(f"> - {n}")
        L.append("")
    sec = None
    stem = None
    for q in d["questions"]:
        if q["section"] and q["section"] != sec:
            sec = q["section"]
            L.append(f"{level}# Section {sec}")
            L.append("")
            stem = None
        if q["stem"].strip() and q["stem"].strip() != stem:
            L.append(f"**Q{q['q']}.** {hard_breaks(q['stem'].strip())}")
            L.append("")
        stem = q["stem"].strip() or None
        mp = q["marks_printed"].strip().strip("()[] ")
        if mp:
            m = f"[{mp} mark" + ("" if mp == "1" else "s") + "]"
        elif q["marks"] is not None:
            m = f"[{marks_str(q)}]"
        else:
            m = ""
        topic = topic_title(subj, q["topic"])
        unit = q["unit"]
        if unit.startswith("U") and not q["topic"].startswith("x:") and q["relevance"] != "outside":
            tag = f"Unit {unit[1:]} · {topic}" + (" (related)" if q["relevance"] == "related" else "")
        else:
            tag = f"outside syllabus · {topic}"
        text = hard_breaks(q["text"].strip())
        first, _, rest = text.partition("\n")
        L.append(f"**{q['label'].replace('-OR', ' (OR)')}** {first}" + ("" if rest else f" **{m}**" if m else ""))
        if rest:
            L.append(rest)
            if m:
                L.append("")
                L.append(f"**{m}**")
        if q["figure"].strip():
            L.append("")
            L.append(f"*Figure (described):* {q['figure'].strip()}")
        for im in q["images"]:
            L.append("")
            L.append(f"![{q['label']} figure]({link(subj, images_dir(subj, d) + '/' + im)})")
        L.append("")
        tagline = f"{tag} · {QTYPE_NAME.get(q['qtype'], q['qtype'])}" + (f" · {q['marks_note']}" if q["marks_note"] else "")
        L.append("*" + tagline.replace("*", "\\*").replace("_", "\\_") + "*")
        L.append("")
    return "\n".join(L)


def build_transcribed(subj, papers):
    cfg = SUBJECTS[subj]
    L = [f"# {cfg['title']}: Previous Year Question Papers (Transcribed)", "", f"**{cfg['code_line']}**", ""]
    if subj == "AADS":
        L.append(f"{'The only AADS paper so far' if len(papers) == 1 else 'Every AADS paper, newest first'}, in full, as printed. Each part ends with its marks "
                 f"and its unit and topic under the new guidelines ([Guidelines_Algo_AdvancedDS.pdf]({link(subj, cfg['guidelines'])})). "
                 "Parts on topics the guidelines dropped are tagged *outside syllabus*.")
        L.append("")
        L.append(f"Sorted by topic instead: [{cfg['bank']}]({cfg['bank']}).")
        L.append("")
    else:
        L.append("Every paper in full, newest first, as printed (English text only; the Hindi in bilingual papers is left out). "
                 "Each part ends with its marks and a small tag naming its syllabus unit and topic. Figures are described in words and the cropped figure is shown where the scan had one.")
        L.append("")
        L.append(f"Sorted by topic instead: [{cfg['bank']}]({cfg['bank']}).")
        L.append("")
    for d in papers:
        L.append(render_paper(subj, d))
        L.append("---")
        L.append("")
    L.append(f"Built {TODAY} with `sem 5/tracker/render_banks.py` from {cfg.get('source', 'the clghub PYQ dataset')}, checked against the scans.")
    L.append("")
    return "\n".join(L)


def main(argv):
    want = [s.upper() for s in argv] or ["AADS"]
    bad = [s for s in want if s not in SUBJECTS]
    if bad:
        raise SystemExit(f"unknown subject(s) {bad}; pick from {list(SUBJECTS)}")
    papers = load()
    for subj in want:
        cfg = SUBJECTS[subj]
        ps = papers[subj]
        check_files(subj, ps)
        dest = REPO / "sem 5" / cfg["dir"]
        bank, entries = build_bank(subj, ps)
        (dest / cfg["bank"]).write_text(bank, encoding="utf-8")
        wrote = [cfg["bank"]]
        if cfg["transcribed"] and subj in ("AADS", "SE", "DP"):
            (dest / cfg["transcribed"]).write_text(build_transcribed(subj, ps), encoding="utf-8")
            wrote.append(cfg["transcribed"])
        print(f"{subj}: {len(ps)} papers, {len(entries)} parts -> {', '.join(wrote)}")


if __name__ == "__main__":
    main(sys.argv[1:])
