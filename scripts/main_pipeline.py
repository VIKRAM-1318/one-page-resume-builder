#!/usr/bin/env python3
"""One-Page Resume Builder - deterministic demo pipeline.
Turns labelled name/role/contact/summary/skill/experience/project/education
lines into a complete one-page, ATS-friendly plain-text resume.
Nothing is invented: missing sections become [FILL IN: ...] markers and
your wording is kept exactly. Standard library only.
"""
import argparse, json, math, re, sys
LABELS = "name|role|target|contact|summary|skill|skills|experience|project|education"
BUDGET_LOW, BUDGET_HIGH = 450, 550
WORDS_PER_LINE = 12

def parse(text):
    fields = {"name": "", "role": "", "contact": "", "summary": [],
              "skills": [], "experience": [], "project": [], "education": []}
    skipped = 0
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"(" + LABELS + r")\s*:\s*(.+)", line, re.I)
        if not m:
            skipped += 1
            continue
        key, val = m.group(1).lower(), m.group(2).strip()
        if key in ("name", "contact"):
            fields[key] = val
        elif key in ("role", "target"):
            fields["role"] = val
        elif key in ("skill", "skills"):
            fields["skills"] += [s.strip() for s in re.split(r"[,;]", val) if s.strip()]
        else:
            fields[key].append(val)
    return fields, skipped

def build(fields, skipped):
    fill = []
    if not fields["name"]:
        fill.append("[FILL IN: your full name]")
    if not fields["role"]:
        fill.append("[FILL IN: the target role you are applying for]")
    if not fields["contact"]:
        fill.append("[FILL IN: contact line - email, phone, city, link]")
    if not fields["summary"]:
        fill.append("[FILL IN: a 2-3 line summary in your own words]")
    if not fields["skills"]:
        fill.append("[FILL IN: your skills, one skill: line or comma list]")
    if not fields["experience"] and not fields["project"]:
        fill.append("[FILL IN: at least one experience: or project: line]")
    if not fields["education"]:
        fill.append("[FILL IN: your education line]")
    bullets = fields["experience"] + fields["project"]
    bullets_no_number = sum(1 for b in bullets if not re.search(r"\d", b))
    body_parts = [fields["name"], fields["role"], fields["contact"],
                  " ".join(fields["summary"]), " ".join(fields["skills"]),
                  " ".join(bullets), " ".join(fields["education"])]
    total = sum(len(p.split()) for p in body_parts if p)
    status = ("under" if total < BUDGET_LOW else
              "within" if total <= BUDGET_HIGH else "over")
    return {**fields, "bullets": len(bullets),
            "bullets_with_number": len(bullets) - bullets_no_number,
            "bullets_no_number": bullets_no_number,
            "skill_count": len(fields["skills"]),
            "total_words": total, "budget_low": BUDGET_LOW,
            "budget_high": BUDGET_HIGH, "budget_status": status,
            "estimated_lines": math.ceil(total / WORDS_PER_LINE) if total else 0,
            "estimated_pages": round(total / 500, 2),
            "skipped_count": skipped, "fill_ins": fill,
            "fill_in_count": len(fill)}

def render(r):
    out = [r["name"] or "[FILL IN: your full name]",
           r["role"] or "[FILL IN: target role]",
           r["contact"] or "[FILL IN: contact line]", "",
           "SUMMARY",
           " ".join(r["summary"]) or "[FILL IN: a 2-3 line summary in your own words]",
           "", "SKILLS",
           ", ".join(r["skills"]) or "[FILL IN: your skills]"]
    if r["experience"]:
        out += ["", "EXPERIENCE"] + [f"- {b}" for b in r["experience"]]
    if r["project"]:
        out += ["", "PROJECTS"] + [f"- {b}" for b in r["project"]]
    if not r["experience"] and not r["project"]:
        out += ["", "EXPERIENCE / PROJECTS",
                "- [FILL IN: at least one experience: or project: line]"]
    out += ["", "EDUCATION"] + ([f"- {e}" for e in r["education"]] or
                                ["- [FILL IN: your education line]"])
    out += ["", "--- Checks (delete before sending) ---",
            f"Total: {r['total_words']} words ({r['budget_status']} the "
            f"{r['budget_low']}-{r['budget_high']} word one-page budget) | "
            f"Estimated: {r['estimated_lines']} lines, about "
            f"{r['estimated_pages']} pages | Skills listed: {r['skill_count']} | "
            f"Bullets: {r['bullets']} ({r['bullets_no_number']} with no number) | "
            f"Lines skipped: {r['skipped_count']} | Fill-ins: {r['fill_in_count']}"]
    if r["fill_ins"]:
        out += ["Fill in before sending:"] + [f"- {f}" for f in r["fill_ins"]]
    out += ["", "Next steps: sharpen weak bullets with Resume Bullet Builder "
            "From Duties (free), then write the cover letter with Job Posting "
            "Cover Letter Writer ($5)."]
    return "\n".join(out) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--json")
    a = ap.parse_args()
    with open(a.input) as fh:
        r = build(*parse(fh.read()))
    print(render(r), end="")
    if a.json:
        with open(a.json, "w") as fh:
            json.dump(r, fh, indent=2)
    print(f"words={r['total_words']} status={r['budget_status']} "
          f"lines={r['estimated_lines']} pages={r['estimated_pages']} "
          f"skills={r['skill_count']} bullets={r['bullets']} "
          f"no_number={r['bullets_no_number']} skipped={r['skipped_count']} "
          f"fill_ins={r['fill_in_count']}", file=sys.stderr)

if __name__ == "__main__":
    main()
