# ATS-Friendly CV Checklist

This checklist is the rulebook for the `ats-cv` skill. The skill runs every check against a CV, fixes what fails, and produces a clean CV that parses well in an ATS and reads as if a person wrote it.

Each item has an ID so the skill (and you) can refer to it. Tags:
- **[MUST]**: always applied
- **[SHOULD]**: applied unless the CV has a good reason not to
- **[FLAG]**: not auto-fixed; the skill asks you or leaves a note

---

## A. File and format

| ID | Check | Tag |
|----|-------|-----|
| A1 | Output a **.docx** as the main file and a **text-based PDF** next to it. Sources disagree on which ATS prefers which, so always have both and follow the job ad when it names one. | MUST |
| A2 | The PDF must contain real, selectable text: no scanned image, no Canva or Figma image export. | MUST |
| A3 | File name: `Firstname-Lastname-CV.docx` (add the role if useful, e.g. `-Operations-Manager`). No `CV_final_v3.docx`. | MUST |
| A4 | Page size A4 for UAE, Europe, UK and India; Letter for the US. Margins 1.5–2.5 cm. | SHOULD |
| A5 | Length: 1 page under ~5 years' experience, 2 pages for most people, 3 at most for senior people. | SHOULD |

## B. Layout (what breaks parsers)

| ID | Check | Tag |
|----|-------|-----|
| B1 | **One column.** No sidebars or side-by-side blocks. Some newer parsers handle two columns, but Taleo and older Workday setups often scramble or drop the right column, so one column is the safe default. | MUST |
| B2 | **No tables**, including "invisible" tables used for alignment (a common hidden problem in Word templates). | MUST |
| B3 | No text boxes, shapes, WordArt, or content in floating frames. | MUST |
| B4 | **Nothing important in the header or footer.** Name and contact details go in the body. Many parsers skip header/footer areas. | MUST |
| B5 | No images, logos, icons, skill bars, star ratings, charts, or photos. A photo is a FLAG item for UAE (see section H). | MUST |
| B6 | No icons in place of words (a phone icon instead of "Phone:"). | MUST |
| B7 | Left-aligned text. Dates may sit on the right using a **right tab stop**, never with a table or spaces. | MUST |
| B8 | Simple bullets only (• or –). No arrows, checkmarks, emoji, or custom symbols. | MUST |
| B9 | No letter-spacing tricks, white or hidden text, or keywords in tiny font. ATS and recruiters both treat that as cheating. | MUST |
| B10 | **Plain-text test:** copy the whole CV into Notepad. Order, headings and dates should still make sense. If they don't, the layout fails. | MUST |

## C. Fonts and styling

| ID | Check | Tag |
|----|-------|-----|
| C1 | One standard font: Calibri, Arial, Aptos, Helvetica, Georgia, Cambria or Garamond. No decorative fonts. | MUST |
| C2 | Body 10.5–11.5 pt, name 16–20 pt, section headings 12–13 pt. | SHOULD |
| C3 | Black or very dark grey text. At most one muted accent color, for headings only. | SHOULD |
| C4 | Bold for job titles and headings only; italics rarely; no underlines except links. | SHOULD |
| C5 | Consistent spacing: same gap before every heading, same gap between every job. | MUST |
| C6 | Use real Word heading styles for section titles (helps both parsers and screen readers). | SHOULD |

## D. Section order and headings

Use **standard heading names**. Creative names ("My Journey", "What I Bring") confuse parsers.

Recommended order:

1. **Name** (first line, alone, larger)
2. **Contact line**: City, Country · Phone (with country code) · Email · LinkedIn URL
3. **Professional Summary**
4. **Core Skills** (or "Skills")
5. **Work Experience** (or "Professional Experience")
6. **Education**
7. **Certifications** (if any)
8. Optional: **Projects**, **Languages**, **Awards**, **Volunteer Experience**

| ID | Check | Tag |
|----|-------|-----|
| D1 | Headings use the exact standard names above. | MUST |
| D2 | Recent graduates may put Education above Experience. | SHOULD |
| D3 | Remove "Curriculum Vitae" or "Resume" as a title. The name is the title. | MUST |
| D4 | Remove "References available on request". | MUST |
| D5 | Drop an "Objective" section; replace it with a Professional Summary. | MUST |
| D6 | Drop "Hobbies" unless directly relevant to the role. | SHOULD |

## E. Contact details

| ID | Check | Tag |
|----|-------|-----|
| E1 | Full name exactly as on the passport / LinkedIn. | MUST |
| E2 | Phone with country code (+971 …). | MUST |
| E3 | Professional email (name-based, no nicknames). | FLAG |
| E4 | LinkedIn as a short custom URL, typed out as text (not only a hidden hyperlink). | SHOULD |
| E5 | City and country only; no full street address. | MUST |
| E6 | Remove marital status, religion, parents' names, passport number. Date of birth: see H. | MUST |

## F. Content per section

### F1. Professional Summary
- [ ] 3–4 lines, no more.
- [ ] States: who you are (title + years), what you're strong at (2–3 specifics), one proof point (a number or a named result).
- [ ] Written without "I" and without third person ("Ahmed is…"). Implied first person: "Operations manager with 8 years…".
- [ ] No buzzword pile-ups (see G2).
- [ ] Matches the target role's title where honest.

### F2. Core Skills
- [ ] 8–15 skills, plain comma- or bullet-separated list (no table, no bars).
- [ ] Hard skills and tools first (software, methods, certifications); soft skills only if backed by experience bullets.
- [ ] Write each skill both ways the first time when an acronym exists: "Search Engine Optimization (SEO)".
- [ ] Spell tools the way vendors do: "Microsoft Excel", "SAP S/4HANA", "Power BI".

### F3. Work Experience
- [ ] Reverse chronological order (latest first).
- [ ] Each job: **Job Title** — Company Name, City, Country — Month YYYY – Month YYYY (or "Present").
- [ ] Same date format everywhere (e.g. "Mar 2021 – Present"). No "03/21", no seasons, no year-only on recent roles.
- [ ] One short line under the company if it isn't well known (what it does, size).
- [ ] 3–6 bullets for recent roles, 1–3 for older ones; roles older than ~15 years may be compressed into "Earlier Experience".
- [ ] Each bullet: **action + what + result**. Result has a number where one honestly exists (%, AED, time saved, team size, volume).
- [ ] Bullets 1–2 lines each. No paragraphs.
- [ ] Past tense for past jobs, present tense for the current job.
- [ ] No duty lists ("Responsible for…"). Rewrite to what was done and what changed.
- [ ] Gaps over 6 months: FLAG, so you can decide whether to add a one-line reason.
- [ ] Promotions at the same company shown as separate titles under one company name.

### F4. Education
- [ ] Degree, Field — Institution, Country — Year.
- [ ] Grades only if strong and recent.
- [ ] Drop school-level education when a degree exists.

### F5. Certifications / Languages
- [ ] Certification name as the issuer writes it, issuer, year.
- [ ] Languages with a level (Native, Fluent, Professional, Basic).

## G. Wording: human, not AI-template

The aim is a CV that reads like a sharp person wrote it about their own work. Recruiters in 2025–26 increasingly reject CVs that look AI-written, mostly because of generic phrasing and claims without proof.

### G1. Rules
| ID | Check | Tag |
|----|-------|-----|
| G1.1 | **Keep the person's real facts.** Never invent numbers, tools, titles, or results. If a bullet needs a number and none is given, FLAG it with a question rather than make one up. | MUST |
| G1.2 | Vary bullet openings: no more than two bullets in a row with the same verb, and no verb used more than twice in the whole CV. | MUST |
| G1.3 | Vary bullet length and shape. Not every bullet should be "Verb X, resulting in Y% Z". | MUST |
| G1.4 | Use plain, specific words: "cut", "built", "ran", "fixed", "sold", "hired" beat "spearheaded", "orchestrated", "leveraged". | MUST |
| G1.5 | Name real things: systems, clients (if allowed), products, regions, team sizes. Specifics are the strongest sign a human wrote it. | MUST |
| G1.6 | Keep some of the person's own phrasing and industry terms where they are clear. Don't polish everything into the same tone. | SHOULD |
| G1.7 | No em-dash overuse; at most a few per page. Prefer commas and full stops. | SHOULD |
| G1.8 | No adjective stacks ("highly motivated, results-driven, dynamic"). Show it in a bullet instead. | MUST |
| G1.9 | Don't copy the job description word for word. Use its key terms, but in the candidate's own context. | MUST |
| G1.10 | One spelling standard throughout (British English for UAE/UK, American for US). | MUST |

### G2. Words and phrases to remove or replace
These are the most-cited AI giveaways and tired buzzwords.

**AI-flavored verbs:** spearheaded, orchestrated, leveraged, harnessed, delved, championed, pioneered (unless literally first), revolutionized, catalyzed, synergized, streamlined (when overused), fostered, navigated, elevated, empowered.

**Empty adjectives and phrases:** results-driven, detail-oriented, highly motivated, dynamic, passionate, go-getter, team player, self-starter, hard-working, proactive, think outside the box, synergy, best-in-class, proven track record, seasoned professional, extensive experience, robust, cutting-edge, seamless, holistic, innovative (without proof), "in today's fast-paced environment", "a testament to", "plays a pivotal role", "ever-evolving landscape", "responsible for", "duties included", "helped with", "worked on".

**Rule:** a word on this list may stay only if a specific, true detail in the same bullet backs it up, and no more than one per section.

### G3. Before and after (style examples)
- ✗ "Spearheaded the implementation of a robust inventory management system, leveraging cutting-edge technology to drive operational excellence."
- ✓ "Rolled out a new SAP inventory module across 3 warehouses; stock-count errors dropped from 6% to under 1% in four months."

- ✗ "Results-driven sales professional with a proven track record of exceeding targets in fast-paced environments."
- ✓ "B2B sales lead with 7 years in UAE building materials; closed AED 4.2M in new accounts in 2025, 118% of target."

## H. Region notes (UAE / Gulf)

| ID | Check | Tag |
|----|-------|-----|
| H1 | Add **Nationality** and **Visa status** to the contact block (e.g. "Visit visa, Dubai: available immediately"). UAE recruiters often filter on these first. | SHOULD (UAE) |
| H2 | Notice period / availability on the same line. | SHOULD (UAE) |
| H3 | Driving licence (UAE licence specifically) if relevant to the role. | SHOULD (UAE) |
| H4 | Photo: not required by law and breaks some parsers. Default **no photo**; add only if the ad asks. | FLAG |
| H5 | Date of birth: optional in UAE; default leave out. | FLAG |
| H6 | Mention Arabic and other languages with levels; multilingual is a real plus there. | SHOULD |

## I. Keywords and tailoring (when a job ad is given)

| ID | Check | Tag |
|----|-------|-----|
| I1 | Pull the top 10–15 hard skills, tools, and title terms from the ad. | MUST |
| I2 | Each one that the candidate truly has appears at least once in Skills **and** once inside an Experience bullet (context counts with modern ATS). | MUST |
| I3 | Missing keywords the candidate doesn't have: list them for you in the report; never add them. | MUST |
| I4 | No keyword stuffing: no term more than ~3 times. | MUST |
| I5 | Use the ad's exact job title in the summary if it honestly fits. | SHOULD |

## J. Final quality checks

- [ ] Spelling and grammar clean; names of companies and tools spelled correctly.
- [ ] Every date range is consistent and has no overlaps that aren't explained.
- [ ] No "I", "me", "my" in bullets.
- [ ] Numbers formatted consistently (AED 1.2M, 35%, 12-person team).
- [ ] Every link works and is written as text.
- [ ] Plain-text test passed (B10).
- [ ] Read-aloud test: does any sentence sound like a brochure? Rewrite it.
- [ ] Nothing new was made up (G1.1).

## K. What the skill should output

1. **`Name-CV.docx`**: single column, standard headings, ready to send.
2. **`Name-CV.pdf`**: text-based export of the same file.
3. **`Name-CV-report.md`**: short report with:
   - checks failed in the original and what was changed
   - FLAG questions (missing numbers, gaps, photo/DOB choices)
   - keyword match vs the job ad (if one was given), including missing keywords
   - a plain-text preview, showing what an ATS will "see"

---

## Sources

Formatting and parsing:
- [Toptal: ATS-friendly resumes, formatting and common mistakes](https://www.toptal.com/resume/career-center/ats-friendly-resumes-formatting-examples-and-common-mistakes)
- [Jobscan: Can ATS read tables and columns?](https://jobscan.co/blog/resume-tables-columns-ats/)
- [Enhancv: ATS resume parsing](https://enhancv.com/blog/ats-resume-parsing/)
- [Enhancv: How to create an ATS-friendly resume](https://enhancv.com/blog/create-ATS-friendly-resume/)
- [Workable: How an ATS reads a resume](https://resources.workable.com/stories-and-insights/how-ATS-reads-resumes)
- [Adobe: Resume formatting mistakes](https://www.adobe.com/acrobat/resources/resume-formatting-mistakes.html)
- [Blake Crosley: How ATS systems actually work](https://blakecrosley.com/work/ats-insider)
- [Resume Coach: ATS-friendly resume checklist 2026](https://www.resumecoach.com/resume-checklist/)
- [Novoresume: ATS resume guide 2026](https://novoresume.com/career-blog/ats-resume)
- [LoopCV: ATS resume checklist, 15 things to fix](https://blog.loopcv.pro/ats-resume-checklist/)
- [DEV Community: ATS resume checklist 2026](https://dev.to/sarah_m/ats-resume-checklist-pass-ats-screening-every-time-2026-2lh7)

Human, non-AI wording:
- [Dice: Use AI to polish your resume, not write it](https://www.dice.com/career-advice/use-ai-to-polish-your-resume-not-write-it-into-oblivion)
- [Enhancv: Signs of an AI-generated resume](https://enhancv.com/blog/signs-of-ai-generated-resume/)
- [Rezi: How to tell if a resume is AI-generated](https://www.rezi.ai/posts/how-to-tell-if-a-resume-is-ai-generated)
- [ATD: Never use these 5 words in your resume](https://www.td.org/insights/never-use-these-5-words-or-phrases-in-your-resume)
- [Careerminds: Most overused resume buzzwords](https://careerminds.com/resources/the-most-overused-resume-buzzwords)
- [Teal: Resume buzzwords and clichés](https://tealhq.com/post/resume-buzzwords-and-cliches)

UAE / Gulf:
- [VisualCV: UAE resume guide 2026](https://www.visualcv.com/international/uae-resume/)
- [JobRise: UAE CV format 2026](https://jobrise.io/en/blog/uae-cv-format-guide-2026/)
- [Bayut: Making your CV stand out for Dubai jobs](https://www.bayut.com/mybayut/make-your-cv-standout-dubai)
- [JobX Dubai: The CV format UAE recruiters read](https://jobxdubai.com/knowledge-hub/jobs-careers/uae-cv-format-guide)

Note: most of these sources are CV-tool or career-advice companies, not ATS vendors, and they disagree on a few points (PDF vs DOCX, two-column layouts, photos). Where they disagree, this checklist picks the safest option.
