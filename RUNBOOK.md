# Handshake Batch Application Runbook

This runbook describes a sequential, human-approved workflow. Private values live in ignored `data/run_state.json` and `data/candidates.csv` files.

## Phase 1: initialize

1. Read `AGENTS.md` completely.
2. Read private runtime state and the candidate ledger.
3. Build a set of known job IDs from both files.
4. Confirm that configured resume and template paths exist.
5. Confirm that no row has an unknown status.
6. Reconcile count differences before browser work; treat the candidate ledger as the row-level source of truth.

## Phase 2: connect to Chrome

1. Read the Chrome-control skill.
2. Discover available Chrome instances.
3. Select only the exact profile configured in private state.
4. Find or open `https://app.joinhandshake.com`.
5. Confirm that the intended Handshake account is logged in.

Stop if the expected profile, extension connection, or authenticated session is unavailable. Do not switch to another account.

## Phase 3: search and screen

Use the categories and search terms configured in private state. Record search coverage locally so an interrupted session can resume without silently skipping pages.

For each plausible result:

1. Open the job detail page.
2. Read the canonical job ID.
3. Skip IDs already present in the candidate ledger or submitted-ID set.
4. Confirm that the role is within the configured technical scope.
5. Check explicit mandatory eligibility requirements.
6. Open the application dialog only as needed to inspect method, materials, and questions.
7. Do not click submit during screening.

### Keep only when all conditions pass

- The application remains inside Handshake.
- The role can be applied to truthfully.
- Required materials exactly match an allowed local material set.
- There is no CAPTCHA or verification challenge.
- There are no unsupported attachments.
- There are no complex required questions outside the configured policy.

### Stop or skip

- External company or ATS application
- Transcript or unsupported additional attachment
- CAPTCHA or human-verification challenge
- Required answer not supported by private candidate facts
- Confirmed mandatory eligibility conflict
- Duplicate or already submitted job ID
- Application requirements cannot be determined

Do not invent an answer to keep a job eligible.

## Phase 4: record eligible jobs

Append eligible jobs to private `data/candidates.csv` using the public schema. The canonical URL must be:

```text
https://app.joinhandshake.com/jobs/<job_id>
```

Resume-only jobs enter `ready_for_review`. Jobs accepting or requiring a cover letter enter `preparing_materials` until the document is complete and checked.

## Phase 5: create cover letters

1. Keep the full job description available.
2. Read the private resume as the candidate-fact source.
3. Read the private general cover-letter source and `templates/cover_letter_template.md`.
4. Identify the most important responsibilities and skills.
5. Select only resume-supported evidence.
6. Draft a genuinely tailored letter.
7. Save an auditable source and rendered PDF with a job-ID prefix.
8. Visually inspect the rendered PDF.
9. Create a natural-name upload copy in `cover_letters/upload/`.
10. Record both paths locally if the private schema supports them.
11. Change status to `ready_for_review` only after checks pass.

Never reuse the public `DEMO` letter or synthetic resume for a real application.

## Phase 6: prepare an immutable review batch

Present a table containing:

- category;
- employer;
- title;
- canonical URL;
- exact materials;
- cover-letter filename, when applicable;
- concise notes.

Assign a private batch ID and save the exact reviewed job-ID set. Ask whether the user approves this exact batch. Without explicit approval, keep jobs in `ready_for_review` and do not submit.

## Phase 7: submit

For each job in the immediately approved batch:

1. Confirm that job ID, employer, title, URL, and materials still match the approved snapshot.
2. Open the canonical URL.
3. If `Withdraw application` is already visible, verify and record the existing application instead of resubmitting.
4. Open the internal application dialog.
5. Re-check materials and required questions.
6. Confirm the intended resume.
7. Upload the matching natural-name cover letter when applicable.
8. Wait until document conversion completes and submit becomes enabled.
9. Set local status to `submitting` immediately before the submit action.
10. Click submit.
11. Wait for a supported success signal.
12. Record the exact signal and ISO 8601 timestamp.

If requirements or materials change, invalidate approval for that job and stop.

## Phase 8: verify

Accepted signals are configured privately and should normally include:

- `Withdraw application`;
- `Application submitted!`; or
- duplicate-application protection followed by refreshed-page confirmation.

A button click, dialog close, spinner, toast disappearance, or navigation event alone is not proof.

## Phase 9: recover

After timeout, disconnect, or uncertain UI state:

1. Stop the batch loop.
2. Rediscover the correct Chrome profile.
3. Inspect every `submitting` or unverified row individually.
4. Open its canonical URL and look for an existing application.
5. Retry only after confirming that no application exists and requirements remain eligible.
6. Obtain fresh approval if the interruption broke immediacy or changed the batch.

## State invariants

- Job IDs are unique.
- `submitted_verified` rows have an exact verification signal and timestamp.
- Local counts equal counts derived from the candidate ledger.
- Every cover-letter path exists and maps to one job.
- `approved` rows belong to one current immutable batch.
- A changed job or material invalidates approval.
- Synthetic example artifacts are never used for real submission.
