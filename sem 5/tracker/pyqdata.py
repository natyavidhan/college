"""Load the verified PYQ data and shape it for the tracker.

Source of truth:
  source/papers/<paper_id>.json  one verified record per question paper
                                 (every part re-read from the scanned page)
  source/topics.json             syllabus units and topics per subject

Repeated questions are merged with the same rules the Markdown question banks
use, so a question asked in 2016, 2019 and 2024 is one item with three asks.
"""
import collections
import difflib
import json
import re
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source"

SUBJECTS = {
    "aads": {
        "code": "AADS",
        "title": "Algorithms and Advanced Data Structures",
        "short": "AADS",
        "dir": "AADS/PYQs",
        "line": "DSC-13 · UPC 2342013501 · topics follow the new guidelines",
        "pattern": "3 h · 90 marks · Q1 compulsory: 7 parts, 30 marks (2025: 3, 3, 4, 5, 5, 5, 5) · then any 4 of 6, each 7 + 8",
        "note": "Two AADS papers so far. The Nov-Dec 2025 paper (Sr. 5707) is the first set on the new guidelines, "
                "and every part of it is on the syllabus. The Dec 2024 paper (Sr. 1057) was set on the old syllabus, "
                "so its list and hashing questions are hidden under Outside syllabus. Brute-force matching has "
                "never had a part of its own: it comes inside 2024 Q2(a) and 2025 Q3(b).",
        "current": {"bsc-5-sem-computer-science-algorithms-and-advanced-data-structures-5707-2025"},
    },
    "se": {
        "code": "SE",
        "title": "Software Engineering",
        "short": "SE",
        "dir": "software/PYQs",
        "line": "DSC-15 · UPC 2342013503",
        "pattern": "3 h · 90 marks · Q1 compulsory: 10 parts × 3 · then any 4 of 6, each 7.5 + 7.5",
        "note": "Software Engineering moved from Semester IV to V with UGCF and the syllabus stayed close to "
                "Pressman, so the 2012-2024 Semester IV papers are fair practice.",
        "current": {
            "bsc-5-sem-computer-science-software-engineering-1114-2025",
            "ug-4-sem-software-engineering-4271-2025",
        },
    },
    "ml": {
        "code": "ML",
        "title": "Machine Learning",
        "short": "ML",
        "dir": "ML/PYQs",
        "line": "UGCF syllabus (DSC-17)",
        "pattern": "3 h · 90 marks · Q1 compulsory: 6 parts × 5 · then any 4 of 6, each 5 + 10 or 5 + 5 + 5",
        "note": "The 2025 paper (set for B.A. (Prog.) Semester V) is the only one on the UGCF syllabus. "
                "The 2019-2024 papers are B.Sc. (H) CS Semester VI papers of the older syllabus.",
        "current": {"ba-5-sem-machine-learning-2336-2025"},
    },
    "dp": {
        "code": "DP",
        "title": "Data Privacy",
        "short": "DP",
        "dir": "DSE/PYQs",
        "line": "DSE · UPC 2343010010",
        "pattern": "3 h · 90 marks · Q1 compulsory: 10 parts × 3 · then any 4 of 5, each 7 + 8",
        "note": "The paper is new: both papers so far are from 2025, and both are on your syllabus.",
        "current": {
            "bsc-5-sem-computer-science-data-privacy-1196-2025",
            "bsc-5-sem-computer-science-data-privacy-2427-2025",
        },
    },
}

QTYPE_NAME = {
    "define": "definition", "explain": "explain", "compare": "compare", "numerical": "numerical",
    "construct": "construct / design", "proof": "proof", "algorithm": "algorithm", "diagram": "diagram",
    "case-study": "case study", "short-notes": "short note", "justify": "justify", "mcq": "MCQ", "fill": "fill in",
}

# ---------------------------------------------------------------- repeats
# Same rules as the question-bank renderer: compare the words that carry
# meaning, and only merge numericals / case studies / figures when the
# numbers match too.
BOILER = re.compile(
    r"\b(differentiate|difference|differences|between|among|the|following|followings|write|attempt|any|four|two|three|"
    r"explain|briefly|brief|what|is|are|define|discuss|describe|state|give|with|help|of|a|an|suitable|example|in|and|"
    r"short|notes|note|on|your|answer|justify|how|why|do|you|mean|by|its|it|for|to)\b")


def _norm_words(q):
    t = (q["stem"] + " " + q["text"]).lower()
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    t = BOILER.sub(" ", t)
    return t.split()


def _digits(q):
    return re.findall(r"\d+(?:\.\d+)?", q["stem"] + " " + q["text"])


def _can_merge(a, b):
    r = difflib.SequenceMatcher(None, a["words"], b["words"]).ratio()
    data = {"numerical", "case-study", "construct"}
    if a["q"]["qtype"] in data or b["q"]["qtype"] in data or a["q"]["figure"] or b["q"]["figure"]:
        return r >= 0.92 and _digits(a["q"]) == _digits(b["q"])
    return r >= 0.75


def _cluster(entries):
    """Complete-link greedy clustering, newest first; one ask per paper per item."""
    clusters = []
    for e in entries:
        home = None
        for c in clusters:
            if any(x["d"]["paper_id"] == e["d"]["paper_id"] for x in c):
                continue
            if all(_can_merge(e, x) for x in c):
                home = c
                break
        if home is None:
            clusters.append([e])
        else:
            home.append(e)
    return clusters


# ---------------------------------------------------------------- marks
def _estimates(paper):
    """Marks for every part, estimating the few that are not printed per part.

    Returns {label: (marks, approx)}. Rules come from each part's marks_note:
    open-book papers split 75/4 = 18.75 over a question's parts; "N for the
    whole group" splits N over the parts that share that note.
    """
    qs = paper["questions"]
    per_q = collections.Counter(q["q"] for q in qs)
    same_note = collections.Counter(q["marks_note"] for q in qs if q["marks"] is None)
    out = {}
    for q in qs:
        if q["marks"] is not None:
            out[q["label"]] = (q["marks"], False)
            continue
        note = q["marks_note"]
        m = re.search(r"(\d+(?:\.\d+)?) each", note)
        if m:
            v = float(m.group(1))
        elif "18.75" in note:
            v = 18.75 / per_q[q["q"]]
        elif "most likely (5)" in note:
            v = 5.0
        else:
            m = re.search(r"carries \(?(\d+(?:\.\d+)?)\)?", note) or re.search(r"= (\d+(?:\.\d+)?) marks", note)
            v = float(m.group(1)) / same_note[note] if m else 0.0
        out[q["label"]] = (round(v, 2), True)
    return out


# ---------------------------------------------------------------- papers
def _course_short(d):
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


def paper_file(d, cfg):
    """Repo-relative path of a paper's PDF: the record's "file" field if it has
    one, else sem 5/<subject dir>/<paper_id>.pdf."""
    return d.get("file") or f"sem 5/{cfg['dir']}/{d['paper_id']}.pdf"


def images_dir(d, cfg):
    """Figure crops sit next to the PDF: <folder>/images/<pdf name without .pdf>/."""
    folder, name = paper_file(d, cfg).rsplit("/", 1)
    return f"{folder}/images/{name[:-4]}"


def file_url(rel):
    return "/files/" + urllib.parse.quote(rel)


def paper_kind(d, cfg):
    """Short tag for a paper of a different course ("DAA"), "" for the subject's own papers."""
    name = d["paper_name"].lower()  # 2011 prints "Paper 301— ALGORITHMS"
    for needle, tag in cfg.get("kinds", []):
        if needle.lower() in name:
            return tag
    return ""


def _paper_view(d, cfg):
    bits = [_course_short(d)]
    if d["scheme"] and d["scheme"] != "DSE/GE":
        bits.append(d["scheme"])
    if d["upc"]:
        bits.append(f"UPC {d['upc']}")
    return {
        "id": d["paper_id"],
        "year": d["year"],
        "sr": d["sr_no"],
        "set": d["set"],
        "name": d["paper_name"],
        "kind": paper_kind(d, cfg),
        "about": " · ".join(bits),
        "current": d["paper_id"] in cfg["current"],
        "coverage": d["coverage"],
        "max": d["max_marks"],
        "duration": d["duration"],
        "exam": d["exam_type"],
        "pdf": file_url(paper_file(d, cfg)),
    }


def _short_unit(title):
    # "Unit 5 · More on Graphs: Bellman-Ford; ..." -> "More on Graphs"
    t = title.split("·", 1)[-1].strip()
    return t.split(":", 1)[0].strip()


def _slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ---------------------------------------------------------------- build
def build(slug):
    cfg = SUBJECTS[slug]
    topics_all = json.loads((SOURCE / "topics.json").read_text(encoding="utf-8"))
    T = topics_all[cfg["code"]]
    papers = []
    for f in sorted((SOURCE / "papers").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d["subject"] == cfg["code"]:
            papers.append(d)
    papers.sort(key=lambda d: (-d["year"], d["paper_id"]))
    pidx = {d["paper_id"]: i for i, d in enumerate(papers)}
    est = {d["paper_id"]: _estimates(d) for d in papers}
    titles = {tid: title for tid, _, title in T["topics"]}

    entries = []
    for d in papers:
        for i, q in enumerate(d["questions"]):
            entries.append({"d": d, "q": q, "i": i, "words": _norm_words(q)})

    in_syl = collections.defaultdict(list)
    outside = collections.defaultdict(list)
    for e in entries:
        q = e["q"]
        if q["relevance"] == "outside" or q["topic"].startswith("x:"):
            name = titles.get(q["topic"]) or (q["topic"][2:] if q["topic"].startswith("x:") else q["topic"])
            outside[name].append(e)
        else:
            in_syl[q["topic"]].append(e)
    unknown = set(in_syl) - set(titles)
    if unknown:
        raise SystemExit(f"{slug}: questions tagged with unknown topics {sorted(unknown)}")

    def img_url(d, name):
        return file_url(f"{images_dir(d, cfg)}/{name}")

    def make_items(tid, es):
        es = sorted(es, key=lambda e: (-e["d"]["year"], e["d"]["paper_id"], e["i"]))
        clusters = _cluster(es)
        clusters.sort(key=lambda c: (-len(c), -max(x["d"]["year"] for x in c)))
        items = []
        for c in clusters:
            first = c[0]
            fq, fd = first["q"], first["d"]
            base = (fq["stem"] + "\n" + fq["text"]).strip().lower()
            asks = []
            for x in c:
                q, d = x["q"], x["d"]
                v, approx = est[d["paper_id"]][q["label"]]
                a = {
                    "key": f"{d['paper_id']}#{q['label']}",
                    "p": pidx[d["paper_id"]],
                    "label": q["label"],
                    "marks": q["marks"],
                    "est": v,
                    "approx": approx,
                    "page": q["page"],
                    "section": q["section"],
                    "choice": q["choice"],
                }
                notes = [s.strip() for s in (q["marks_note"], q["note"]) if s and s.strip()]
                if notes:
                    a["notes"] = notes
                if x is not first and (q["stem"] + "\n" + q["text"]).strip().lower() != base:
                    a["stem"] = q["stem"]
                    a["text"] = q["text"]
                    if q["figure"]:
                        a["figure"] = q["figure"]
                    if q["images"]:
                        a["images"] = [img_url(d, n) for n in q["images"]]
                asks.append(a)
            items.append({
                "id": asks[0]["key"],
                "topic": tid,
                "qtype": QTYPE_NAME.get(fq["qtype"], fq["qtype"]),
                "related": fq["relevance"] == "related",
                "stem": fq["stem"],
                "text": fq["text"],
                "figure": fq["figure"],
                "images": [img_url(fd, n) for n in fq["images"]],
                "asks": asks,
            })
        return items

    topics, items = [], []
    for order, (tid, unit, title) in enumerate(T["topics"]):
        topics.append({"id": tid, "unit": unit, "title": title, "order": order, "outside": False})
        items += make_items(tid, in_syl.get(tid, []))
    for k, (name, es) in enumerate(sorted(outside.items(), key=lambda kv: (-len(kv[1]), kv[0]))):
        tid = "x-" + _slug(name)
        topics.append({"id": tid, "unit": "X", "title": name, "order": 1000 + k, "outside": True})
        items += make_items(tid, es)

    years = [d["year"] for d in papers]
    return {
        "slug": slug,
        "code": cfg["code"],
        "title": cfg["title"],
        "short": cfg["short"],
        "line": cfg["line"],
        "pattern": cfg["pattern"],
        "note": cfg["note"],
        "others": cfg.get("others", ""),
        "years": [min(years), max(years)],
        "units": [{"id": u, "title": _short_unit(t), "full": t} for u, t in T["units"].items()],
        "papers": [_paper_view(d, cfg) for d in papers],
        "topics": topics,
        "items": items,
        "parts": len(entries),
    }


def build_all():
    return {slug: build(slug) for slug in SUBJECTS}


if __name__ == "__main__":
    import time
    t0 = time.time()
    data = build_all()
    for slug, p in data.items():
        n_asks = sum(len(i["asks"]) for i in p["items"])
        approx = sum(1 for i in p["items"] for a in i["asks"] if a["approx"])
        size = len(json.dumps(p, ensure_ascii=False))
        print(f"{slug}: {len(p['papers'])} papers, {p['parts']} parts -> {len(p['items'])} items "
              f"({n_asks} asks, {approx} estimated marks), {len(p['topics'])} topics, {size // 1024} KB")
    print(f"built in {time.time() - t0:.2f}s")
