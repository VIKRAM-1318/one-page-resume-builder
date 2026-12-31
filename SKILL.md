---
name: one-page-resume-builder
description: Paste your name, target role, contact, summary, skills, experience, projects and education lines; get back a complete one-page ATS-friendly resume with missing-section flags and a word-budget check. Nothing is invented.
when_to_use: When a job seeker wants a complete one-page resume built from their own details in a few minutes, without a template site or sign-up.
allowed-tools: []
version: 1.0.0
---

# One-Page Resume Builder

## What it does

Paste your name, target role, contact line, summary, skills, experience,
projects and education as labelled lines, and get back a **complete,
ready-to-use one-page resume** in a plain ATS-friendly layout — header,
summary, skills, experience, projects, education — plus checks for
**missing sections, bullets with no number, and total words against the
450-550 word one-page budget**. Built from your words only, never invented.

This builds the full resume. It is different from **Resume Bullet Builder
From Duties** (free), which only turns duty lines into sharper bullets —
use that one first to strengthen weak bullets, then build the page here.

## Who it's for

Job seekers, freshers and career changers who need a clean one-page resume
fast and do not want a template site, an account, or invented experience.
Nothing to install: paste text in, get a finished resume back.

## How to use it

```text
name: <your full name>
role: <the job you are applying for>
contact: <email | phone | city | link>
summary: <2-3 lines in your own words>
skill: <comma list, or repeat skill: lines>
experience: <one bullet per line, with a number if you have one>
project: <one bullet per line>
education: <your education line>
```

`summary:`, `skill:`, `experience:`, `project:` and `education:` lines may
repeat; they are kept in order. `target:` works instead of `role:`.

## Gated stages

1. **Stage 1 - intake.** Missing name, role, contact, summary, skills,
   experience/projects or education become `[FILL IN: ...]` markers.
   Nothing is guessed. Lines with no known label are skipped, then counted.
2. **Stage 2 - build.** Your lines are placed, wording exact, into a plain
   ATS-friendly layout: header, SUMMARY, SKILLS, EXPERIENCE, PROJECTS,
   EDUCATION. No tables, columns or graphics for parsers to choke on.
3. **Stage 3 - checks.** Total words are checked against the 450-550 word
   one-page budget with an estimated line/page count, and experience and
   project bullets containing no number are counted so weak bullets stand
   out before a recruiter sees them.
4. **Stage 4 - next steps.** Sharpen weak bullets with the free **Resume
   Bullet Builder From Duties**, then write the cover letter with the paid
   next step **Job Posting Cover Letter Writer ($5)**.

## Hard rules

1. **Invent nothing.** No employer, job title, years, degree or number that
   was not in your input.
2. Your wording is kept exactly; only layout, counts and flags are added.
3. Replace every `[FILL IN: ...]` before sending, and delete the checks
   section at the bottom.

## Example session

Input (fictional sample, `sample_data/sample_input.txt`): a customer
support candidate with 2 summary lines, 2 skill lines, 4 experience lines,
2 project lines, 1 education line and 1 unlabelled line. Output (verified
dry run, full text in `sample_data/expected_output.md`): **complete resume,
202 total words (under the 450-550 word one-page budget), about 17 lines / 0.4 pages, 7 skills listed, 6 bullets with 2 containing no number, 1 line skipped, 0 fill-ins**; validator 0 errors. The honest finding: every section is present
yet the page is less than half full, so there is room for roughly 250 more
words of real detail. A minimal input with only a name, role and one skill
produced a 6-word skeleton with 4 fill-ins instead of an invented career,
also 0 validator errors.

## How it works

Fixed parsing rules plus deterministic counting, no guesswork. The package
includes a Python 3 (standard library only) demo of the same rules plus an
independent validator that recomputes every section and fails on altered
text.

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/resume.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/resume.json
# words=202 status=under lines=17 pages=0.4 skills=7 bullets=6 no_number=2 skipped=1 fill_ins=0 / 0 errors
```

## Honest limits

It builds the page from your words; it does not invent experience, tailor
itself to a specific job posting, or promise interviews. The word budget
and page estimate are guides, not a guarantee for every font and margin.
Sample data is fictional and labelled.
