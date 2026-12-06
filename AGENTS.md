# Instructions for contributors and AI assistants

## Purpose and operating model

Maintain a sustainable, first-principles 24-week preparation program for senior ML/AI engineering interviews. GitHub is the canonical source for lessons. Codex authors, validates, and publishes lessons. A separate ChatGPT scheduled task may read GitHub and notify the learner. The ChatGPT G_Prep project is for interactive teaching, answer review, questions, and mock interviews.

Do not configure Gmail, email delivery, external APIs, websites, databases, or additional notification services. Do not activate scheduled work without the owner's explicit approval.

## Before editing

1. Read this file, `README.md`, `CURRICULUM.md`, `LESSON_TEMPLATE.md`, `PROGRESS.md`, `LATEST_LESSON.json`, `AUTOMATION.md`, and relevant previous lessons.
2. Inspect Git status, branch, remotes, and target files. Fetch the configured remote and fast-forward safely. Preserve unrelated user changes; if the working tree is dirty, stop before editing.
3. Determine the next unpublished lesson from the curriculum and publication metadata. Check whether the lesson or an earlier pending review already exists. Never skip, overwrite, or duplicate it.
4. Keep public content synthetic and free of employer-confidential material, personal contact information, credentials, private assessments, and private interview questions.

## First-principles teaching

- Teach the problem, assumptions, mathematical intuition, state/invariant, and correctness argument before implementation details.
- Define symbols and terms before using them. Independently derive equations and expected outputs.
- Build progressively from prior concepts, but explain all core concepts needed in the lesson; do not assume the learner completed earlier assignments.
- Connect mathematical properties to implementation correctness and practical ML engineering.
- Distinguish established technical facts from evolving practices. Do not state speculative interview formats as confirmed company practices.
- Use the lesson template. Weekday mandatory work, including reading, examples, exercises, and recall, must total no more than 45 minutes. Include a realistic 15–20 minute minimum path.

## AI-generated code verification

Where relevant, ask the learner to independently:

1. Define expected behavior and assumptions.
2. Identify invariants or mathematical contracts.
3. Construct counterexamples.
4. Design boundary, adversarial, or property tests.
5. Diagnose the root cause.
6. Propose a minimal correction.
7. Analyze performance and complexity.
8. Defend the result and its trade-offs.

Keep deliberately flawed exercise defects undisclosed until the learner attempts them. Do not reveal a bug through filenames, test names, comments, prompt wording, or learner-facing validation reports. Use neutral names such as `optimization_starter.py` and `test_optimizer_contract.py`.

## Technical validation

- Independently check mathematical derivations, worked examples, code behavior, test expectations, and Markdown links before publishing.
- For intentionally flawed code, distinguish expected exercise failures from unexpected repository failures. Validate expected behavior against an independent reference or hand-derived cases without exposing defect details.
- Report unavailable tooling honestly; do not claim Python syntax checks or tests passed if they were not run.
- Keep validation lightweight. Do not add dependencies or CI infrastructure unless needed and explicitly requested.

## Publication and progress

- Use relative links and GitHub-compatible Markdown. Keep `README.md`, the weekly index, `PROGRESS.md`, and `LATEST_LESSON.json` consistent.
- `PROGRESS.md` records publication status only, never learner attempts, completion, understanding, or assessment results.
- `LATEST_LESSON.json` identifies the most recent lesson candidate. A PR that is not merged must use `publication_status: "pending_review"` and `published_at: null`. After it reaches `main`, reconcile the status and UTC publication time from the actual GitHub merge event before moving to another lesson.
- Record a scheduled-run identifier based on the scheduled date in `Asia/Kolkata` only after that run's lesson is published. A repeat with the same identifier is a no-op.
- Before publication, require a clean tree and the expected next lesson. Commit lesson, navigation, progress, metadata, and exercise changes together. Use ordinary fast-forward pushes only. Never force-push, overwrite unrelated work, or bypass branch protection or approvals.
- If a previous lesson is awaiting merge, do not publish a later one. If publishing or remote verification fails, preserve user content and report the failure accurately.
- Stop after Week 24, Day 06. Never mark a learner's assignment complete because a lesson was published.

## Privacy

This is a public repository. Keep private assessments, individual weaknesses, feedback, application details, personal contact information, credentials, employer-confidential information, customer data, and private interview questions out of tracked files and commit metadata. Use the GitHub noreply address for commits.
