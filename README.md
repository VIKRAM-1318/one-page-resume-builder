# One-Page Resume Builder

## What it does

Paste your name, target role, contact line, summary, skills, experience,
projects and education as labelled lines, and get back a complete,
ready-to-use one-page resume in a plain ATS-friendly layout, plus checks
for missing sections, bullets with no number, and total words against the
450-550 word one-page budget.

## Who it's for

Job seekers, freshers and career changers who need a clean one-page resume
fast. Nothing to install, no account, no invented experience.

- Agensi (free): https://agensi.io/skills/one-page-resume-builder
- GitHub: https://github.com/VIKRAM-1318/one-page-resume-builder
- Creator: Vikram R — https://www.agensi.io/creators/agensi-io-creators-vikram-r

## Before / after (real verified sample)

Before (fictional sample): labelled notes for a customer support candidate
— 2 summary lines, 2 skill lines, 4 experience lines, 2 project lines, 1
education line and 1 unlabelled line.
After (verified dry run, `sample_data/expected_output.md`): a complete
resume with header, summary, skills, experience, projects and education;
202 total words (under the 450-550 word one-page budget), about 17 lines / 0.4 pages, 7 skills listed, 6 bullets with 2 containing no number, 1 line skipped, 0 fill-ins.
The honest finding: every section is present, yet at 202 words the page is
less than half full — there is room for roughly 250 more words of real
detail before it stops being one page. A minimal input with only a name,
role and one skill returned a 6-word skeleton with 4 fill-ins instead of an
invented career. An independent validator recomputes every section: 0
errors on both runs.

## How to run the demo

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/resume.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/resume.json
```

Python 3, standard library only. No dependencies.

## Project structure

`SKILL.md` (the skill), `scripts/` (pipeline + validator), `references/`
(decision matrix, failure modes), `templates/output_template.md`,
`sample_data/` (fictional input + verified expected output).

## Next steps

Weak bullets? **Resume Bullet Builder From Duties (free)** turns duty lines
into sharper bullets first — https://agensi.io/skills/resume-bullet-builder-from-duties
Resume done and want the cover letter too? **Job Posting Cover Letter
Writer ($5)** — https://agensi.io/skills/job-posting-cover-letter-writer

## Limits

It builds the page from your words; it does not invent experience or
promise interviews. Sample data is fictional and labelled. MIT licensed.
