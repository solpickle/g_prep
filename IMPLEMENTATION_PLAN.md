# G_Prep Implementation Plan

## Step 01 — Establish the learning system

**Complete.** The repository is [solpickle/g_prep](https://github.com/solpickle/g_prep). It contains the 24-week curriculum, contributor guidance, lesson template, publication-only progress tracking, Week 01 overview, GP-W01-D01, and the first code-verification exercise. The initial setup was merged to `main` after review and the local checkout now tracks `origin/main`.

## Step 02 — Establish the daily publishing workflow

**In review.** The work in this step adds publication metadata, GP-W01-D02, stronger teaching and validation rules, and an inactive reusable automation plan. It is submitted as a feature branch and pull request. Do not merge it or activate recurring tasks without the owner's approval.

The architecture is:

- **Codex:** Author one lesson per scheduled run, validate it, and publish to GitHub after the workflow is approved.
- **GitHub:** Canonical source for lesson content and machine-readable latest-lesson metadata.
- **ChatGPT scheduled task:** Read the published metadata and lesson through the connected GitHub app and notify in ChatGPT once per new lesson.
- **ChatGPT G_Prep project:** Interactive teaching, response review, clarifications, and mock interviews.

Gmail and email delivery are out of scope.

## Publication safety

Before authoring, synchronize the clean checkout from `origin/main`, read `AGENTS.md` and the relevant curriculum and lessons, and determine the next unpublished lesson. Do not skip or overwrite an earlier lesson. Update the lesson, navigation, progress, and `LATEST_LESSON.json` together. Use a scheduled-run/date guard and lesson ID to make retries idempotent. Use ordinary pushes only; never force-push. Verify the lesson on GitHub and report actual results. Pending PR lessons remain pending until merged; reconcile their publication timestamp from GitHub before advancing to another lesson.
