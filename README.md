# Handshake Codex Semi-Automated Workflow

A privacy-first, human-approved workflow for collecting, reviewing, and submitting eligible Handshake applications with Codex Desktop and Chrome.

The repository contains the complete reusable workflow, generic configuration examples, a synthetic resume, a synthetic cover letter, data schemas, safety checklists, and artifact-generation tooling. It contains no real candidate identity, account configuration, employer history, job IDs, or application materials.

> This project is not affiliated with or endorsed by Handshake. Users are responsible for complying with Handshake's terms, employer requirements, institutional policies, and applicable laws. Never bypass CAPTCHA or other access controls.

## Workflow

```mermaid
flowchart TB
    connect[Connect to the approved Chrome profile] --> search[Search Handshake]
    search --> internal{Handshake-hosted application?}
    internal -->|No| skip[Skip]
    internal -->|Yes| eligible{Eligible and truthful?}
    eligible -->|No| skip
    eligible -->|Yes| materials{Allowed materials only?}
    materials -->|No| skip
    materials -->|Yes| record[Record candidate]
    record --> letter{Cover letter accepted or required?}
    letter -->|Yes| draft[Create and inspect tailored letter]
    letter -->|No| review[Prepare exact review batch]
    draft --> review
    review --> approved{Immediate explicit approval?}
    approved -->|No| wait[Wait]
    approved -->|Yes| submit[Submit one job]
    submit --> verify{Visible success signal?}
    verify -->|No or uncertain| recover[Inspect canonical URL before retry]
    verify -->|Yes| update[Update local state]
```

## Repository tree

```text
handshake_codex_semiauto_workflow/
├── .gitattributes
├── .gitignore
├── AGENTS.md
├── README.md
├── RUNBOOK.md
├── assets/
│   └── sample_resume.pdf
├── checklists/
│   └── PRE_SUBMISSION_CHECKLIST.md
├── cover_letters/
│   ├── README.md
│   ├── README.pdf
│   ├── DEMO-0001_example_company_software_engineering_intern.md
│   ├── DEMO-0001_example_company_software_engineering_intern.pdf
│   └── upload/
│       └── example_company_software_engineering_intern.pdf
├── data/
│   ├── candidates_template.csv
│   ├── run_state.example.json
│   └── submitted_batch_example.md
├── templates/
│   ├── general_cover_letter.docx
│   └── cover_letter_template.md
└── tools/
    └── build_example_artifacts.py
```

All files marked `sample`, `example`, or `DEMO` are synthetic and must not be submitted.

## Prerequisites

- Windows with PowerShell 7, or an equivalent shell
- Git
- Codex Desktop with Chrome control available
- Google Chrome
- An active Handshake account in an authenticated browser profile
- Python 3.11+ only if regenerating the example DOCX/PDF artifacts
- `python-docx` and `reportlab` only if regenerating artifacts

## Deployment

### 1. Clone

```powershell
git clone https://github.com/billylu24/handshake_codex_semiauto_workflow.git
Set-Location -LiteralPath '.\handshake_codex_semiauto_workflow'
```

### 2. Create private runtime files

```powershell
Copy-Item -LiteralPath '.\data\candidates_template.csv' `
  -Destination '.\data\candidates.csv'

Copy-Item -LiteralPath '.\data\run_state.example.json' `
  -Destination '.\data\run_state.json'
```

Both destination files are ignored by Git.

### 3. Add private materials

- Place the real resume in `assets/` using a filename other than `sample_resume.pdf`.
- Place the real general cover-letter source in `templates/` using a filename other than `general_cover_letter.docx`.
- Update private `data/run_state.json` with their paths.
- Keep all identity, browser-profile, education, graduation, authorization, and sponsorship facts private.

The ignore rules permit only the synthetic artifacts included with the repository.

### 4. Configure private state

Edit `data/run_state.json` locally:

- replace all angle-bracket placeholders;
- name the exact Chrome profile that is already authenticated;
- configure job categories and minimum targets;
- configure allowed application methods and material sets;
- list hard skip conditions;
- set local resume and cover-letter paths;
- keep submitted job IDs synchronized with `data/candidates.csv`.

Never store cookies, passwords, browser tokens, or exported session data.

### 5. Configure Chrome

1. Sign in to Handshake manually in the intended Chrome profile.
2. Enable the Chrome connection used by Codex Desktop.
3. Require the agent to rediscover browser instances on every run.
4. Stop if the intended authenticated profile is unavailable.

### 6. Start the workflow

Ask Codex to read files in this order:

```text
AGENTS.md
README.md
RUNBOOK.md
data/run_state.json
data/candidates.csv
checklists/PRE_SUBMISSION_CHECKLIST.md
```

The agent may collect jobs and prepare local materials continuously. It must stop before submission until the user approves the exact current batch.

## Candidate states

| State | Meaning |
| --- | --- |
| `preparing_materials` | Eligible job recorded; required material is still being created or checked |
| `ready_for_review` | Eligibility and materials are complete; awaiting review |
| `approved` | Included in the immediately approved immutable batch |
| `submitting` | Submission started; result not yet verified |
| `submitted_verified` | A visible success signal has been recorded |

Any interruption after approval should invalidate approval unless the exact batch and materials can be proven unchanged.

## Privacy model

The public repository includes only synthetic examples. Private runtime files and personal materials are ignored by default. Before every push, run:

```powershell
git status --short
git diff --cached --name-only
git diff --cached --check
```

Then inspect every staged filename. Never use `git add -f` for a resume, generated cover letter, candidate ledger, or runtime state file.

If personal information is ever committed, deleting it in a later commit does not remove it from history. Rewrite repository history and rotate any exposed secret when applicable.

## Regenerating synthetic artifacts

The included builder creates only fictional documents:

```powershell
python .\tools\build_example_artifacts.py
```

Review rendered output before committing regenerated documents.

## Safety principles

- Keep a human in the loop for every exact submission batch.
- Never bypass CAPTCHA, verification challenges, or external application controls.
- Never fabricate qualifications or candidate facts.
- Re-check requirements immediately before submitting.
- Verify each submission before marking it complete.
- Recover one canonical job URL at a time after interruption.

## Scope

This is an instruction-driven workflow and reference implementation, not an unattended bot. Users provide their own private policy values, browser session, materials, and approval decisions.
