# Instructions for contributors and AI assistants

## Purpose

Maintain a sustainable, high-quality 24-week interview preparation program for a senior ML/AI engineer. GitHub Markdown is the canonical public learning source. Teach transfer, correctness, and engineering judgment rather than memorization or volume.

## Before editing

1. Read this file, `README.md`, `CURRICULUM.md`, `PROGRESS.md`, the lesson template, and relevant preceding lessons.
2. Inspect Git status, current branch, remotes, and the target files. Preserve unrelated user changes. Never assume publication, completion, or assessment status.
3. Identify the next unpublished lesson. Check for an existing lesson before creating anything; do not skip an unpublished lesson or overwrite existing completed material.
4. Keep public content synthetic and free of employer confidential information, personal email addresses, private assessments, and credentials.

## Teaching standards

- Start from the problem and its constraints. Define state and invariants before implementation; explain why the method is correct.
- Distinguish established facts from evolving practices. Do not claim speculative interview formats are confirmed company policy.
- Connect math to implementation and ML engineering. Favor realistic, senior-level scenarios.
- Keep weekday lessons achievable in 45 minutes and include a 15–20 minute minimum path. Avoid mandatory excess homework.
- Use the structure in `LESSON_TEMPLATE.md`. Include solutions only for worked teaching examples; keep exercise solutions out of daily lessons.
- For a deliberately flawed implementation, hide the defects and expected fix until the learner attempts it. Validate the hidden cases independently before publishing.
- Use Python, PyTorch, and pytest where they fit. Do not add dependencies or infrastructure without need.
- Use spaced recall at approximately 1, 7, and 30 days where it fits; every fourth week has a cumulative assessment.

## Repository hygiene and publication

- Use relative links and GitHub-compatible Markdown. Update the root lesson index and `PROGRESS.md` when a lesson is published.
- `PROGRESS.md` tracks publication only. Never mark a lesson attempted or completed based on publication.
- Validate links, code, and exercise tests appropriate to the change. For intentionally failing buggy starters, document which failures are expected and run a separate correct reference implementation or tests to validate expected behavior.
- Do not add a website, database, GitHub Actions workflow, or external service unless explicitly requested.
- Scheduled publication must be idempotent, preserve learner edits, and stop at the first unpublished lesson. A repeated run must not duplicate commits or email notifications.
- Do not activate recurring publication until GitHub publishing and notification capabilities have been verified and the owner approves the schedule. Initial publication uses a reviewable pull request. Never merge without explicit instruction.
- Report exactly what was validated and whether commit, push, PR, remote verification, and email actually succeeded. Never imply success when a step failed.

## Privacy

Keep individual strengths, weaknesses, feedback, assessment records, interview applications, employer details, and work examples with confidential details out of this public repository. Use synthetic examples.
