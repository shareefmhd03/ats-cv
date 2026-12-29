---
name: ats-cv
description: Converts any CV or resume (.docx, .pdf, .txt or pasted text) into a clean, ATS-friendly CV that reads as if a person wrote it, not an AI template. Audits the original against a detailed ATS checklist, rewrites the wording in a plain human voice without inventing facts, optionally tailors it to a job ad, and outputs a single-column .docx, a text-based PDF and a short change report. Use this whenever the user wants to fix, rewrite, improve, check, format or "ATS-proof" a CV or resume, tailor a CV to a job posting, asks why their CV is not getting shortlisted, or mentions ATS, applicant tracking systems or CV parsing, even if they don't say "ATS".
---

# ATS CV

Turn any CV into one that (1) an applicant tracking system parses correctly and (2) a recruiter reads as the candidate's own writing. Both matter: a CV that parses but sounds like a ChatGPT template gets rejected by the human, and a beautiful two-column design gets scrambled by the ATS before a human ever sees it.

The full rulebook is `references/checklist.md` (IDs like B4, G1.2). Read it once at the start of every run; this file explains the workflow and the judgment calls.

## Defaults

Use these unless the user or the CV says otherwise:

| Setting | Default | Switch when |
|---|---|---|
| Spelling | British English (`en-GB`) | Target job/country is the US → `en-US` |
| Page | A4 | US job → Letter |
| Font | Calibri 10.5 pt | User asks for another standard font |
| Region fields (nationality, visa, notice period) | Include if the person is in or applying to the UAE/Gulf | Otherwise leave out |
| Photo, date of birth | Leave out | Job ad or user asks: then build both a no-photo and a photo version (see schema notes) |
| Job ad | Optional. If none given, ask once; if the user has none, do a general version | — |
| Missing details | Always ask first and wait (step 2). Nothing is written or built until the user answers | User explicitly says to go ahead without answers |

## Workflow

### 1. Read the original

- `.docx`: run `python scripts/check_cv.py text <file>` to get the body text in reading order (including text hidden in tables, text boxes, headers and footers), and `python scripts/check_cv.py audit <file>` to list the parsing problems in the original. Keep the audit output; it goes in the report.
- `.pdf`: read it with the Read tool. If it is a scanned image with no text, say so: that alone is an ATS failure (A2).
- Pasted text or `.txt`: use as is.

Collect every fact: titles, companies, locations, dates, tools, numbers, results, education, certifications, languages. These facts are the raw material. **Nothing may be added that is not in the source or given by the user** (G1.1). Inventing a metric is the fastest way to lose an interview when the candidate can't explain it.

### 2. Ask for missing items, then stop

Before writing anything, work out what is missing or unclear and ask for it. The CV is often for someone else (a friend or relative), so the user forwards these questions. Missing items usually include:

- employment start/end dates (month and year) and company city/country
- graduation year, certification years
- rough numbers that would strengthen bullets (volumes, team size, amounts, counts)
- for Gulf applications: nationality, visa status, notice period
- LinkedIn URL
- vague items in the original ("accounting software": which one?; "Driving": which licence?)
- whether there is a target job ad

Don't ask about something the CV already answers or that the user has already told you.

Reply with two things:
1. A short line for the user on the biggest problems you found in the original (layout, photo, wording), so they know what's coming.
2. The questions as a **short, numbered, copyable list inside a ```text code block**, written to the CV owner by first name ("Hi Sam, to finish your CV I need a few details…"). One line per question, answerable in a few words, at most ~10–12 items. Combine related items.

**Then stop and wait for the answers.** Do not write `cv.json`, build files, or produce a draft before the answers arrive. A draft built on gaps gets forwarded and used, and then has to be redone.

When the answers come back, use them. Anything still unanswered is left out, never guessed. If the user says to go ahead without answers, build with what you have and list the open gaps in the report.

### 3. If there is a job ad

Pull the 10–15 most important hard skills, tools and title terms (I1). For each, decide: does the candidate genuinely have it (stated or clearly implied by their work)? Use the ones they have in Skills and inside a relevant bullet (I2). Keep a list of the ones they don't have for the report (I3); never add them to the CV.

### 4. Rewrite into `cv.json`

Write the content as JSON following the schema below, in a working folder next to the output (e.g. `<output-dir>/cv.json`). This is where the writing happens, so take care here.

**Structure:** standard headings and order from checklist section D. Reverse chronological. Same date format everywhere: `Mon YYYY` (`Mar 2021`) or `Present`.

**Summary (F1):** 3–4 lines. Title + years, 2–3 real strengths, one proof point. Implied first person ("Operations manager with 8 years…"), no "I", no third person.

**Bullets (F3):** what they did and what changed. Turn duty lines ("Responsible for vendor management") into actions ("Managed 40 suppliers across the GCC; renegotiated 6 contracts and cut annual spend by AED 310K") — but only with facts from the source. If there is no number, a concrete specific works too ("…moved the team from spreadsheets to Zoho Inventory"). 3–6 bullets for recent roles, 1–3 for older ones; compress roles older than ~15 years into `earlier_experience`.

**Sounding human (section G)** — the core of this skill. AI-written CVs share a recognisable texture: every bullet starts with a grand verb, follows the same "Verb X, resulting in Y%" shape, and is padded with words like leveraged, spearheaded, robust, seamless, results-driven. Recruiters spot this instantly. To avoid it:

- Prefer plain verbs a person would say out loud: ran, built, cut, fixed, sold, hired, set up, moved, trained, wrote, handled, opened, closed.
- Vary the shape. Some bullets lead with the result, some are short, some name a system or client. Not every bullet needs a percentage.
- Name real things — the system, the region, the product, the team size. Specifics are the strongest signal of a human author.
- Keep the candidate's own industry terms and some of their phrasing where it's clear. The goal is their CV, cleaned up, not a new voice.
- No adjective stacks, no "in today's fast-paced environment", few em dashes.
- Don't copy the job ad word for word; use its terms inside the candidate's real context.

Before/after examples are in checklist G3.

### 5. Lint the wording

```
python scripts/check_cv.py lint <output-dir>/cv.json
```

This flags AI-giveaway words, repeated or consecutive bullet verbs, first-person pronouns, em-dash overuse, long bullets, inconsistent dates, and summary/skills length. Fix every WARN by rewriting (not by swapping one buzzword for a synonym), then run it again until it is clean or the remaining warnings are deliberate. Then read the whole CV once as the recruiter would: if any line sounds like a brochure, rewrite it.

### 6. Build the files

```
python scripts/build_cv.py <output-dir>/cv.json <output-dir>/Firstname-Lastname-CV.docx
powershell -ExecutionPolicy Bypass -File scripts/docx_to_pdf.ps1 <output-dir>/Firstname-Lastname-CV.docx
python scripts/check_cv.py audit <output-dir>/Firstname-Lastname-CV.docx
python scripts/check_cv.py text  <output-dir>/Firstname-Lastname-CV.docx
```

The builder produces a single-column document with real Word heading styles, right-aligned dates via tab stops (no tables), contact details in the body, standard bullets and a thin rule under headings. The PDF step uses Microsoft Word; if Word is not available, say so and deliver the .docx only. The audit must pass; the `text` output is the plain-text test (B10) — the order and headings should read cleanly.

Use absolute paths for the scripts (they are in this skill's folder). Save outputs where the user asked, otherwise next to the original CV.

### 7. Write the report

`Firstname-Lastname-CV-report.md`, short and scannable:

```markdown
# CV report: <Name>

## What was wrong with the original
- <audit findings and content problems, with checklist IDs>

## What changed
- <structure, wording, sections added/removed>

## Still open
- <questions that went unanswered, if any; otherwise omit this section>

## Job ad match (only if a job ad was given)
- Matched: ...
- Missing (not added, because you didn't mention them): ...

## What an ATS sees
<the plain-text output from check_cv.py text>
```

Then tell the user in a few lines where the files are, the 2–3 biggest changes, and anything still open.

## cv.json schema

```json
{
  "settings": {"page": "A4", "font": "Calibri", "body_size": 10.5, "lang": "en-GB",
               "order": ["summary", "skills", "experience", "education", "certifications", "extra"]},
  "name": "Ahmed Khan",
  "headline": "Supply Chain Manager",
  "contact": ["Dubai, UAE", "+971 50 123 4567", "ahmed.khan@email.com", "linkedin.com/in/ahmedkhan"],
  "details": ["Nationality: Pakistani", "Visa: Visit visa, available immediately", "UAE driving licence"],
  "summary": "Supply chain manager with 9 years in FMCG distribution across the UAE and Oman. ...",
  "skills": ["Demand Planning", "SAP S/4HANA", "Microsoft Excel (Power Query)", "Vendor Negotiation"],
  "experience": [
    {"title": "Supply Chain Manager", "company": "Al Noor Foods LLC", "location": "Dubai, UAE",
     "start": "Mar 2021", "end": "Present",
     "context": "Regional FMCG distributor, 600 staff",
     "bullets": ["...", "..."]}
  ],
  "earlier_experience": ["Inventory Controller, Gulf Retail Co., Sharjah (2012–2015)"],
  "education": [{"degree": "BBA, Supply Chain Management", "institution": "University of Karachi",
                 "location": "Pakistan", "year": "2012", "note": ""}],
  "certifications": ["APICS CSCP, ASCM, 2019"],
  "extra": [{"heading": "Languages", "items": ["English (Fluent)", "Urdu (Native)", "Arabic (Basic)"], "inline": true}]
}
```

- Photo version: when the user wants a photo, build **two** files from the same cv.json: the ATS copy without a photo (`Name-CV.docx`) for portals, and `Name-CV-Photo.docx` with `--photo <jpg>` for sending straight to recruiters (common in the UAE). The photo floats top right, keeps its aspect ratio, and the first heading is pushed below it; `settings.photo_cm` sets its width (default 2.4). Use the photo from the original CV if it has one: in a PDF it is usually a JPEG stream (`/DCTDecode`, sometimes wrapped in `/ASCII85Decode`), which can be decoded with Python `re` + `base64.a85decode` and saved with PIL; look at it before using it. The audit reports B5 as FAIL on the photo copy; that is expected.
- `settings.margin_tb_cm` (default 1.6): top/bottom margin; lower it (not below 1.0) to keep a near-fit CV on one page.
- `skills` may instead be grouped: `[{"group": "Tools", "items": ["SAP", "Power BI"]}, ...]`.
- Omit any key that has no content; `headline`, `details`, `context`, `earlier_experience`, `certifications`, `extra` are optional.
- For recent graduates put `"education"` before `"experience"` in `settings.order`.
- Several roles at one company: one entry per title, same company name, so each title and its dates parse.
