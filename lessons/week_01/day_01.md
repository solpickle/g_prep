# GP-W01-D01 — Algorithmic Invariants and First-Principles Problem Solving

## Metadata

- **Week/day:** Week 01, Day 01
- **Tracks:** A — DSA foundations; D — AI-native code verification
- **Estimated time:** 45 minutes
- **Difficulty:** Foundational
- **Prerequisites:** Basic Python and familiarity with lists

## Learning objectives

By the end, you should be able to:

- Translate a short problem into preconditions, postconditions, and edge cases.
- State and use a loop invariant to reason about correctness.
- Distinguish an algorithm's termination argument from its correctness argument.
- Construct a counterexample and choose tests from the specification.
- Explain binary search's logarithmic time and constant auxiliary space.

## Conceptual teaching

### 1. Start with a contract

An implementation is only correct relative to a specification. A useful first step is to write a contract with three parts:

- **Preconditions:** What must be true before the function runs?
- **Postconditions:** What must be true when it returns?
- **Edge cases:** Which smallest or boundary inputs expose ambiguity?

For example, consider searching a nondecreasing integer list `values` for a value `target`. A precise contract might require that `values` is sorted and return the smallest index `i` with `values[i] == target`; if there is no such index, return `-1`. Saying “find target” is not enough when duplicates exist: any occurrence and the first occurrence are different contracts.

### 2. An invariant is a claim that stays true

A loop invariant is a statement about program state that is true at a particular point in every iteration. To prove a loop correct, establish:

1. **Initialization:** It is true before the first iteration.
2. **Maintenance:** If it is true at an iteration's start and the loop continues, it remains true at the next start.
3. **Use at termination:** Combined with the loop's stopping condition, it implies the required result.

An invariant is stronger than “the loop seems to make progress.” The invariant describes what the current state still guarantees about the original problem.

For a binary search over a sorted list, a useful interval formulation is to maintain a candidate interval and discard only indices proven unable to contain the answer. The sorted order supplies the proof: when `values[mid] < target`, every index at or left of `mid` is too small. For a first-occurrence search, the predicate `values[i] >= target` is monotonic: once true, it stays true at every larger index. The algorithm can find the first true position, then verify equality.

### 3. Termination is a separate proof

Correctness also requires that the loop finishes. Choose a nonnegative integer measure that strictly decreases on each iteration. For binary search on a half-open interval `[left, right)`, the interval width `right - left` is such a measure. Each iteration must shrink it; when it reaches zero, the loop stops.

This gives two distinct questions:

- **Safety:** Did we preserve the invariant and avoid discarding a valid answer?
- **Progress:** Did each iteration shrink the search space so termination is guaranteed?

### 4. Complexity follows from the state change

If an input has length `n`, scanning one element at a time takes `O(n)` time. Binary search halves the remaining interval each iteration. After `k` iterations its width is at most `n / 2^k`. It becomes less than one when `2^k > n`, so `k` is on the order of `log₂ n`: time is `O(log n)`. The algorithm stores a fixed number of indices, so auxiliary space is `O(1)`.

Asymptotic complexity describes growth, not wall-clock time for every input. It is useful alongside constraints, data layout, and constant costs. An `O(log n)` search is only valid if the ordering precondition holds and the implementation's boundary logic is correct.

### 5. How to inspect AI-generated code

Treat generated code as a proposed proof, not as proof. Independently restate the contract. Then name the invariant, inspect each branch against it, and test the boundaries implied by the contract. A test suite can reveal a violation; passing a few examples does not establish correctness. A counterexample is especially useful because it gives a concrete input where the code and contract disagree.

## Worked teaching example (solved)

Find the minimum element of a nonempty list. Maintain the invariant that the minimum of all values seen so far is stored in `best`. Initially, `best = values[0]`, which is the minimum of the one-element prefix. On each iteration, update `best = min(best, values[i])`; this is the minimum of the prefix extended by the new item. After the final index, the prefix is the whole list, so `best` is the global minimum. The loop visits `n` items, giving `O(n)` time and `O(1)` auxiliary space.

This example is solved for teaching. The exercises below are not solved.

## Practice exercises

### Exercise 1 — Contract and invariant (10 minutes)

Write a contract for a function that returns the first index of `target` in a sorted list of integers, or `-1` if absent. Explicitly decide whether duplicates are allowed. Then give a loop invariant for an implementation that searches a half-open interval `[left, right)`. Explain initialization, maintenance, termination, and what must be checked after the loop.

### Exercise 2 — Inspect the generated implementation (20 minutes)

Review [`buggy_binary_search.py`](../../exercises/week_01/buggy_binary_search.py) against the Exercise 1 contract. The implementation intentionally contains undisclosed logical defects. Do not assume ordinary examples cover them.

1. Predict its behavior without executing it.
2. State the loop invariant you believe it attempts to maintain.
3. Construct the smallest counterexample you can for each distinct failure mode.
4. Run the contract tests in [`test_buggy_binary_search.py`](../../exercises/week_01/tests/test_buggy_binary_search.py), recording actual failures.
5. Add at least two tests of your own, including a duplicate or boundary case.
6. Propose the smallest correction and explain why it restores the invariant.
7. State time and auxiliary-space complexity.

Do not edit the starter until you have written down a prediction and counterexample. Keep your corrected version in a scratch copy so the intentionally flawed exercise remains available.

### Exercise 3 — Complexity as an engineering choice (5 minutes)

For lists of length `n = 8`, `1,000`, and `1,000,000`, compare a linear scan and binary search qualitatively. What data precondition does binary search require, and when might sorting solely to perform one search be a poor trade-off?

### Busy-day minimum (15–20 minutes)

Write the first-index search contract, then inspect the loop's interval updates and identify one input you would test first. Save the full test/debug exercise for another day.

## Verify, debug, and defend

1. Derive expected behavior from the contract independently.
2. Identify the interval invariant and the progress measure.
3. Construct counterexamples before relying on test output.
4. Use boundary and duplicate tests, then add a regression test for each defect found.
5. Explain the root cause and minimal correction without changing the contract.
6. Defend the `O(log n)` / `O(1)` analysis and identify its sorted-input assumption.

## Revision

- **Recall now:** What are the three parts of a loop proof? What is the difference between an invariant and a termination measure?
- Revisit this lesson tomorrow, in about a week, and in about a month if scheduling permits. Future lessons will add cumulative prompts as relevant.

## Submission

Submit your contract, invariant, counterexamples, additional tests, diagnosis, minimal correction, and complexity defense for review. Do not publish personal assessments or employer-specific examples.
