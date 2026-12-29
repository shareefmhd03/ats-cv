# ats-cv

A [Claude Code](https://claude.com/claude-code) skill that turns any CV or resume into a clean one that applicant tracking systems (ATS) can read and that still sounds like the person who wrote it.

It audits the original against a detailed [checklist](references/checklist.md), asks for missing details, rewrites the wording without inventing facts, can tailor the CV to a job ad, and produces a single-column `.docx`, a text-based PDF and a short report of what changed.

## Install

```
git clone https://github.com/shareefmhd03/ats-cv ~/.claude/skills/ats-cv
pip install python-docx pillow
```

On Windows PowerShell, use `"$HOME/.claude/skills/ats-cv"` as the target folder.

The PDF step uses Microsoft Word on Windows. Without Word you still get the `.docx`.

## Use

In Claude Code, attach or point to a CV and ask, for example:

- "Make this CV ATS-friendly"
- "Tailor my CV to this job ad"
- "Why is my CV not getting shortlisted?"

Defaults are British English, A4 and Calibri, with extra notes for UAE and Gulf applications. They are listed at the top of [SKILL.md](SKILL.md) and easy to change.

## Scripts

They also work on their own:

```
python scripts/check_cv.py audit my-cv.docx     # layout problems that break parsers
python scripts/check_cv.py text  my-cv.docx     # what an ATS sees
python scripts/check_cv.py lint  cv.json        # AI-sounding or repeated wording
python scripts/build_cv.py cv.json My-CV.docx   # build the document
```

The scripts run on your computer and send nothing anywhere. Claude itself reads the CV you give it.

## License

MIT, see [LICENSE](LICENSE).
