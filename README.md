# G_Prep — Senior ML/AI Engineering Interview Preparation

A 24-week, first-principles learning program for senior machine learning and AI engineering interviews. The program prioritizes durable reasoning, correctness, practical engineering judgment, and the ability to inspect and defend AI-generated code.

## Start here

- **Latest published on `main`:** [GP-W01-D01 — Algorithmic Invariants and First-Principles Problem Solving](lessons/week_01/day_01.md)
- **Next lesson in review:** [GP-W01-D02 — Gradients, Loss Functions and Optimization from First Principles](lessons/week_01/day_02.md)
- **Week 01 overview:** [Fundamental reasoning](lessons/week_01/README.md)
- **Full 24-week curriculum:** [CURRICULUM.md](CURRICULUM.md)
- **Latest-lesson metadata:** [LATEST_LESSON.json](LATEST_LESSON.json)
- **Lesson format:** [LESSON_TEMPLATE.md](LESSON_TEMPLATE.md)
- **Publication status:** [PROGRESS.md](PROGRESS.md)
- **Revision materials:** [revision/README.md](revision/README.md)
- **Publishing workflow:** [AUTOMATION.md](AUTOMATION.md)

## Learning approach

We derive algorithms from problem constraints, state, invariants, and proof before coding. We connect mathematical foundations to real ML systems, and repeatedly practice testing, debugging, profiling, and defending implementations. Exercises favor transfer and depth over problem counts. Undisclosed bugs stay undisclosed until the learner submits an attempt.

The public tracker records publication only. Attempt status, private feedback, job searches, and personal assessments belong outside this public repository.

## Weekly schedule

| Day | Focus | Time |
|---|---|---:|
| Monday | DSA foundations and invariants | 45 min |
| Tuesday | ML and mathematics | 45 min |
| Wednesday | Code verification and debugging | 45 min |
| Thursday | LLM and agentic AI | 45 min |
| Friday | DSA extensions and mixed questions | 45 min |
| Saturday | ML system design and weekly assessment | 90 min |
| Sunday | Rest; optional revision or backlog | Optional |

On a busy weekday, use the lesson's 15–20 minute minimum path and defer the remaining work. No Sunday work is required. Weekday lessons are scoped to 45 minutes.

## Lesson index

| Week | Theme | Lessons |
|---|---|---|
| 01 | Invariants, complexity, optimization | [Overview](lessons/week_01/README.md) · [Day 01](lessons/week_01/day_01.md) · [Day 02](lessons/week_01/day_02.md) (pending review) |

The Day 02 file is on the Step 02 review branch; `main` remains at Day 01 until that pull request is merged. The curriculum is a plan, not a claim that all 144 lessons are complete.

## Topic navigation

- DSA progression: [Curriculum, Track A](CURRICULUM.md#track-a--dsa-from-first-principles)
- ML foundations: [Curriculum, Track B](CURRICULUM.md#track-b--ml-and-mathematical-foundations)
- LLM engineering: [Curriculum, Track C](CURRICULUM.md#track-c--modern-llm-and-ai-engineering)
- AI-native engineering: [Curriculum, Track D](CURRICULUM.md#track-d--ai-native-software-engineering)
- Senior systems and interviews: [Curriculum, Track E](CURRICULUM.md#track-e--senior-ml-system-design-and-interview-readiness)

## Run practice exercises

The Week 01 flawed implementation is deliberately incorrect. Read the exercise prompt before inspecting the implementation; do not treat it as a reference solution. From the repository root, run:

```bash
python -m pytest exercises/week_01/tests
```

Some tests are expected to fail against the flawed starter. Create your own corrected implementation or tests in a scratch copy. Python and pytest are needed only for code exercises; the curriculum itself has no runtime dependencies.

## Submitting work for review

Submit your reasoning, invariants, test cases, minimal correction, and complexity analysis in the lesson conversation or a private note. Do not publish personal assessments, confidential employer information, customer data, credentials, or private interview questions.
