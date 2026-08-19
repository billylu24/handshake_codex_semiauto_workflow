# Handshake Batch Application Agent Entry Point

This file is the first instruction source for any agent entering the repository. All identity, account, browser-profile, resume, authorization, and application-history values must come from private local files and must never be inferred.

## Startup order

1. Read this file completely.
2. Read `README.md` for setup and repository structure.
3. Read `RUNBOOK.md` for the operational sequence.
4. Confirm that private `data/run_state.json` and `data/candidates.csv` exist.
5. Read `checklists/PRE_SUBMISSION_CHECKLIST.md` before any submission.

## Fixed workflow boundaries

- Process only Handshake-hosted `Quick apply` or `Apply` flows.
- Accept only the material combinations configured in private `data/run_state.json`.
- Skip external applications, CAPTCHA, transcripts, unsupported attachments, and complex required questions.
- Keep only technically relevant internships that can be applied to truthfully.
- Preference gaps alone are not automatic rejection reasons.
- Never invent identity, GPA, education, experience, projects, graduation date, availability, location, citizenship, work authorization, sponsorship, or security-clearance information.
- A position requiring an answer not supported by private candidate facts must be paused or skipped according to local policy.

## Browser and account safety

- Read the Chrome-control skill before controlling Chrome.
- Discover available browser instances on every run; never hard-code a temporary instance ID.
- Select only the exact profile named in private `data/run_state.json`.
- Stop if the expected authenticated profile is unavailable or Handshake is logged out.
- Never read or export cookies, passwords, local storage, tokens, or other authentication secrets.

## Candidate and material rules

- Use the canonical job ID as the deduplication key.
- Add only eligible jobs to private `data/candidates.csv`.
- If a cover letter is accepted or required, set status to `preparing_materials` and create it while the full job description is available.
- Use the private resume as the sole source for candidate facts.
- Store an auditable, job-ID-prefixed source file and a natural-name upload copy.
- Do not place a job in an approval batch until all required materials have been checked.
- After uploading a document, wait until conversion finishes and the submit button is enabled.

## Approval boundary

The agent may search, screen, record eligible jobs, and draft local materials without submission approval. Clicking `Submit Application` requires all of the following:

1. The review table contains exact job IDs, employers, titles, canonical URLs, and materials.
2. The user explicitly approves that exact batch immediately before submission.
3. No job or material has changed since approval.
4. Any interruption, material change, or new required question invalidates the approval.

Earlier general authorization does not satisfy this requirement.

## Verification and recovery

A submission is successful only after a visible signal such as:

- `Withdraw application`;
- `Application submitted!`; or
- a duplicate-application protection message followed by a refreshed page that confirms an existing application.

After interruption, inspect affected canonical URLs one at a time. Never rerun an uncertain batch blindly. Update private state only after verification.

## Public example warning

Files containing `DEMO`, `sample`, `example`, angle-bracket placeholders, or the name `Sample Candidate` are synthetic documentation artifacts. They must never be submitted to an employer.
