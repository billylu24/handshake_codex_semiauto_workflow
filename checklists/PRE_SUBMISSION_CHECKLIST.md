# Pre-Submission Checklist

Use this checklist for every approved batch and every job. Values come from private local state.

## Batch-level checks

- [ ] The user just explicitly approved this exact batch.
- [ ] The immutable batch snapshot contains exact job IDs, employers, titles, URLs, and materials.
- [ ] Approval has not been invalidated by interruption or change.
- [ ] Every application is Handshake-hosted.
- [ ] Every material set is locally allowed.
- [ ] The active Chrome profile exactly matches private state.
- [ ] Candidate job IDs are unique.
- [ ] Every required cover letter is complete and visually checked.
- [ ] No public `sample`, `example`, or `DEMO` artifact is selected.

## Per-job checks before submit

- [ ] Canonical URL matches the approved snapshot.
- [ ] The page does not already show `Withdraw application`.
- [ ] Employer and title still match.
- [ ] The application has not changed to an external flow.
- [ ] There is no transcript, CAPTCHA, or unsupported attachment.
- [ ] There is no new complex required question.
- [ ] Every required answer is supported by private candidate facts.
- [ ] The selected resume is the intended private resume.
- [ ] The cover letter maps to this exact job.
- [ ] Uploaded-document conversion has completed.
- [ ] The submit button is enabled.

## Per-job checks after submit

- [ ] A supported visible success signal appeared.
- [ ] Status changed to `submitted_verified` only after verification.
- [ ] `verified_at` contains an ISO 8601 timestamp with timezone.
- [ ] Notes record the exact observed signal.
- [ ] The same job ID will not be submitted again.

## If anything changes

- [ ] Stop the affected job.
- [ ] Do not bypass CAPTCHA or verification.
- [ ] Do not continue to an external site.
- [ ] Do not upload an unsupported material.
- [ ] Invalidate approval for the changed job.
- [ ] Tell the user what was not submitted.
