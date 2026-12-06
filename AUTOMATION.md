# G_Prep Publishing and Notification Automation

**Status: design only. No schedule has been created or activated.** The owner's approval is required before recurring execution starts.

## Architecture

- **Codex publisher:** Generates and validates one lesson, then publishes it to `solpickle/g_prep` after the workflow is approved.
- **GitHub:** Canonical source for lessons and `LATEST_LESSON.json`.
- **ChatGPT notifier:** Reads the `main` branch through the connected GitHub app and notifies in ChatGPT once for each newly published lesson.
- **ChatGPT G_Prep project:** Used for interactive teaching, reviewing answers, clarifying doubts, and mock interviews. The notifier should rely on GitHub, not local or project files.

No Gmail, email delivery, external API service, database, or additional notification service is part of this design.

## Proposed schedule

- **Codex publisher:** Monday–Saturday at 7:00 AM, `Asia/Kolkata`.
- **ChatGPT notifier:** Monday–Saturday at 7:15 AM, `Asia/Kolkata`, after the publisher has time to finish.
- **Sunday:** No new lesson and no scheduled notification check.

The 7:15 notification time is a proposed offset to avoid racing the publisher. Review both times before activation.

## Publication metadata

`LATEST_LESSON.json` describes the newest lesson candidate. Its fields are:

- `schema_version`: metadata format version.
- `lesson_id`, `week`, `day`, `title`, `path`, `estimated_minutes`, `difficulty`, and `tracks`: lesson metadata.
- `publication_status`: `pending_review` or `published`.
- `published_at`: UTC timestamp for the first commit/merge that publishes the lesson on `main`; null while the lesson is pending review or when its historical time cannot be established.
- `scheduled_run_id`: the scheduled occurrence date in `Asia/Kolkata` combined with the lesson ID. It remains null for manually authored work and is recorded only when a scheduled lesson is successfully published.

For a PR that has not merged, set `publication_status` to `pending_review`, `published_at` to `null`, and `scheduled_run_id` to `null`. After the PR reaches `main`, the next Codex run must reconcile its actual `merged_at` UTC value into `published_at`, change the status to `published`, update `README.md`, the weekly index, and `PROGRESS.md`, commit that reconciliation, verify `main`, and stop without creating another lesson in that occurrence.

For an existing lesson whose original time is unavailable, keep `published_at` null rather than guessing. GP-W01-D01's first GitHub commit records `2026-12-06T04:23:18Z`, so the current baseline uses that verified UTC commit timestamp.

## Idempotency and failure handling

Before every write, the Codex publisher must:

1. Fetch `origin/main`; verify the exact remote URL and a clean working tree.
2. Read this file, `AGENTS.md`, `CURRICULUM.md`, `PROGRESS.md`, `LATEST_LESSON.json`, the README, and the previous lesson.
3. Check for an unmerged pending lesson. If it is not on `main`, stop; do not skip it. If it has reached `main`, reconcile its publication metadata and stop for this run.
4. Compute today's scheduled date in `Asia/Kolkata` and the next sequential lesson ID. If `scheduled_run_id` already matches this date and lesson ID, treat the run as a no-op.
5. Check that the target lesson does not already exist on `main`. If the file exists but metadata is inconsistent, stop and report the discrepancy instead of overwriting it.
6. Generate exactly one lesson for this scheduled occurrence. Do not produce a backlog of missed days in one run.

Commit the lesson, exercises (if needed), navigation, progress, and metadata together. Push with a normal fast-forward update only. If a push fails, do not reset or force-push; preserve the local result and report the failure. On retry, inspect local and remote state first. If GitHub already has the commit, verify it and do not create a duplicate. If the local branch is ahead but remote state is ambiguous, stop for review.

The ChatGPT notifier must read `LATEST_LESSON.json` from `main` and confirm the referenced lesson is present. Notify only when `publication_status` is `published` and `(lesson_id, published_at)` differs from the last successfully notified key in that task's run history. Seed the first run with the current lesson and do not send a historical notification. Do not advance the notification key when GitHub cannot be read or notification delivery fails. A `pending_review` lesson is never announced.

After GP-W24-D06 is published, report that the curriculum is complete and stop creating lessons.

## Reusable Codex publisher prompt

> Work as the G_Prep lesson publisher for `https://github.com/solpickle/g_prep`. This prompt is for use only after the owner explicitly approves and activates the schedule. Use the existing local Git project `C:\Users\sanka\work\g_prep_v2`, whose remote must be `https://github.com/solpickle/g_prep.git`.
>
> Read `AGENTS.md`, `CURRICULUM.md`, `LESSON_TEMPLATE.md`, `PROGRESS.md`, `LATEST_LESSON.json`, `README.md`, `AUTOMATION.md`, the relevant week overview, and the previous lesson. Fetch `origin/main` and stop if the working tree is dirty, the remote differs, GitHub authentication is unavailable, or an earlier lesson is awaiting merge.
>
> Reconcile a merged pending lesson first using its actual GitHub merge timestamp; if you do so, update all navigation and publication metadata, commit and push the reconciliation, verify it on `main`, and stop for this occurrence. Otherwise compute today's date in `Asia/Kolkata`; enforce the `scheduled_run_id` guard; determine the next unpublished lesson in sequence; and stop if it already exists or if the final Week 24 Day 06 lesson is complete.
>
> Generate exactly one self-contained lesson and only useful exercise files. Teach from first principles, verify math and expected outputs independently, preserve hidden exercise bugs, keep all mandatory weekday work within 45 minutes, and include a 15–20 minute minimum path. Update README navigation, the week index, `PROGRESS.md`, and `LATEST_LESSON.json` consistently. Stamp a successful scheduled publication with the run date plus lesson ID and an accurate UTC publication timestamp.
>
> Validate Markdown links, Python syntax and tests when the tools are available, mathematical derivations, code behavior, expected exercise failures, lesson IDs, metadata, and privacy. Distinguish intentional exercise failures from other failures without disclosing hidden defects in public output. Commit all changes together and push with an ordinary fast-forward operation. Never force-push, overwrite unrelated work, merge a PR, configure email, or mark learner work complete. Verify the lesson URL on GitHub. If any required step fails, preserve existing content, stop, and report the actual failure rather than claiming success.

## Reusable ChatGPT notification prompt

> On each scheduled run, read `LATEST_LESSON.json` from the `main` branch of `solpickle/g_prep` using the connected GitHub app. This is a read-only notification task; do not edit the repository or access local/project files.
>
> Validate the JSON and confirm that its referenced lesson exists on `main`. If GitHub is unavailable, the JSON is invalid, or the lesson cannot be fetched, report the error and keep the prior notification state unchanged. If `publication_status` is not `published`, do not notify. If `published_at` is null, do not invent a date; include “publication time unavailable” only if a new published lesson is otherwise confirmed.
>
> Compare `(lesson_id, published_at)` with the last successfully notified key from this task's prior run history. On the first run, save the current latest key as the baseline and send no historical notice. If the key is unchanged, do nothing. If it is new, send one ChatGPT task notification containing the lesson ID and title, estimated study time, a short summary of its objectives and exercises, the direct GitHub lesson link, and the curriculum link. Record the new key only after successful notification. Never send Gmail or other email.

## Capability and activation notes

### Codex publishing

The current Codex app exposes a local cron automation mechanism that requires a local project ID. The project list identifies `g_prep_v2` at the path above as a Git repository. The current checkout has the correct `origin`; an interactive authenticated push has worked. However, unattended publishing is **not yet verified**: local Git writes and network access required elevated execution in this setup. Before activation, a paused dry run must confirm the scheduled execution context can read the checkout, see a valid `gh` credential with repository write scope, and push without a permission prompt. If it cannot, do not activate direct publishing.

Because Codex automation runs against a local project, the computer must be awake and the Codex desktop app available at run time. The app's local automation tool supports local cron schedules; do not substitute an OpenAI API automation or introduce a server for this repository workflow.

### ChatGPT notifications

ChatGPT Scheduled tasks can use supported connected apps, including GitHub, when that connection is available to the task. Scheduled tasks created in a Project cannot access files stored in that Project, so this notifier reads the remote repository through GitHub instead. It needs no local checkout and no local computer running. ChatGPT task notifications require the Scheduled feature and the user's chosen ChatGPT notification settings; no Gmail connection is needed.

The GitHub connector is available in this environment. Before relying on it in a Scheduled task, verify GitHub is selectable there and can read `solpickle/g_prep`. Account plan, workspace policy, app permissions, and notification settings can affect availability.

Official references: [Scheduled tasks in ChatGPT](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) and [Set up scheduled tasks](https://developers.openai.com/training/walkthroughs/scheduled-tasks).

### Activation checklist (after owner approval)

1. Review and merge the Step 02 pull request; let the next Codex run reconcile its merge timestamp before it attempts a later lesson.
2. Confirm `origin/main` is clean and current, `gh auth status` succeeds in the same local execution context, and `git push --dry-run origin main` does not request approval or credentials.
3. In Codex Automations, choose the local `g_prep_v2` Git project, select local execution, set Monday–Saturday at 7:00 AM in `Asia/Kolkata`, and create it paused first.
4. Run one paused/manual dry run that performs all read-only checks and produces no commit. Review the output, then explicitly approve enabling writes and activate the Codex schedule.
5. In ChatGPT Scheduled, create a separate read-only task using the GitHub app for `solpickle/g_prep`, scheduled Monday–Saturday at 7:15 AM in `Asia/Kolkata`. Seed its notification cursor from the current `main` metadata without sending a historical notification.
6. Verify ChatGPT notifications are enabled, run the task once against unchanged `main` to confirm it sends nothing, and review its next run time. Do not add email delivery.
7. If local Codex execution requires a permission prompt, the computer/app is unavailable, GitHub access expires, or the remote cannot be verified, pause the schedule and report the blocker rather than bypassing it.

No automation has been created or activated as part of Step 02.
