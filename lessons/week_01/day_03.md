# GP-W01-D03 — Verify Masked Softmax from Contracts to Tests

## Metadata

- **Week/day:** Week 01, Day 03
- **Tracks:** D — AI-native software engineering; B — ML and mathematical foundations
- **Estimated time:** 45 minutes total
- **Difficulty:** Intermediate
- **Prerequisites:** Basic probability notation and exponentials are useful. Day 01 and Day 02 are helpful recall, but the needed ideas are restated here.

## Learning objectives

By the end, you should be able to:

- Turn a tensor operation's intended semantics into explicit shape, mask, and output contracts.
- Derive a numerically stable masked softmax and explain why the mask must affect normalization.
- Use invariants, adversarial counterexamples, and an independent reference to review generated code.
- Separate a mathematical defect, a shape-contract violation, and an integration or test-environment failure.
- Defend a minimal correction and explain how a small probability error can affect attention and downstream model behavior.

## 45-minute plan

| Activity | Time |
|---|---:|
| Recall from Day 01 and Day 02 | 3 min |
| Read and derive the contract | 10 min |
| Work the numeric example | 4 min |
| Contract and interview questions | 4 min |
| Hand-check and properties exercise | 4 min |
| Inspect code, design counterexamples, and run contract tests | 16 min |
| Summarize the diagnosis and trade-offs | 4 min |
| **Total** | **45 min** |

## Conceptual teaching

### 1. Start with the contract, not the code

Suppose a model computes attention scores for `B` examples and `T` token positions. Represent the scores as a rectangular matrix `Z` with shape `(B, T)`. A boolean matrix `M` has the exact same shape. In this lesson, `M[b][t] = True` means that position is valid and participates; `False` means it is padded or otherwise excluded.

Make the behavior explicit before reviewing an implementation:

1. Inputs have matching batch and row dimensions; logits are rectangular and finite.
2. The output has the same shape as the logits.
3. Excluded positions have probability zero.
4. For each row with at least one valid position, valid probabilities are nonnegative and sum to one.
5. A row with no valid positions returns all zeros. This is an API policy for an otherwise undefined normalization, and its downstream meaning should be deliberate.
6. The function does not mutate either input.

This contract removes two sources of silent error. Exact shape matching prevents accidental broadcasting of a mask across the wrong batch or sequence axis. Explicit mask polarity prevents callers from confusing “keep” with “padding.”

In attention, these scores determine how information from value vectors is mixed. If a padded key receives nonzero probability, its value can leak into a real token's representation. If a valid row loses its normalization, later layers may see zeros, non-finite values, or a changed scale. Correctness therefore includes semantics, shape, and numerical behavior.

### 2. Derive the masked distribution

For one row, let `V` be the set of valid positions. The masked softmax is

```text
p_i = exp(z_i) / sum(exp(z_j) for j in V),  if i is in V
p_i = 0,                                      if i is not in V
```

For finite logits and nonempty `V`, every valid numerator is positive, every probability is nonnegative, and dividing by the same sum makes the valid probabilities sum to one. These are useful invariants for tests; they follow from the definition rather than from a particular implementation.

Direct exponentiation can overflow when logits are large. Softmax is invariant to adding the same constant `c` to every valid logit:

```text
exp(z_i - c) / sum(exp(z_j - c))
= (exp(z_i) exp(-c)) / (exp(-c) sum(exp(z_j)))
= exp(z_i) / sum(exp(z_j))
```

Choose `c = max(z_j for j in V)`. Every valid shifted logit is at most zero, so its exponential is at most one. The denominator is positive for a nonempty valid set. The maximum must be taken over the valid positions because excluded entries do not belong to the distribution being normalized.

If `V` is empty, the denominator of the mathematical definition is zero. Rather than pretending it is a probability distribution, this API explicitly returns a zero row. Another model might choose to reject the row or skip the example; consistency with the caller's contract is what matters.

### 3. Worked example (solved)

Take scores `[1000, 1001, 999]` and keep mask `[True, False, True]`. The valid set is positions 0 and 2, so the valid maximum is `1000`. After shifting the valid scores, the exponentials are `1` and `exp(-1) ≈ 0.367879`. The excluded position receives zero. Thus:

```text
[1 / (1 + exp(-1)), 0, exp(-1) / (1 + exp(-1))]
≈ [0.731059, 0, 0.268941]
```

The valid probabilities sum to one and the padded position contributes nothing. Adding the same constant to both valid scores leaves these two probabilities unchanged.

### 4. Use independent checks to test the contract

A code review should build evidence in layers:

- **Shape checks:** batch sizes match, rows are rectangular, and every mask row has exactly the corresponding logit width.
- **Semantic checks:** excluded positions are zero; a nonempty valid row sums to one; an all-excluded row follows the chosen policy.
- **Numerical checks:** large common offsets do not change the distribution; finite inputs should not create non-finite output under this contract.
- **Mutation checks:** inputs remain unchanged.
- **Differential checks:** compare small cases against a separately written reference that selects valid entries first and normalizes them independently.

Metamorphic properties are useful when exact expected values are inconvenient. For example, adding the same finite constant to all valid scores in one row should preserve its output. Changing only an excluded score should also leave the output unchanged. These tests probe relationships implied by the contract.

When a test fails, first reproduce the result and classify the layer: input validation, mask semantics, normalization math, numeric range, or caller integration. Then form one hypothesis, minimize the counterexample, and propose the smallest correction. A test failure tells you that the contract and implementation disagree; it does not by itself identify the root cause.

## Practice exercises

### Exercise 1 — Contract and interview questions (4 minutes)

Answer briefly:

1. Why must the mask shape match the logits exactly in this API? When could broadcasting be safe, and what additional contract would make it safe?
2. Why does subtracting a constant preserve softmax probabilities? Which positions should determine the stabilizing maximum?
3. What should an attention implementation do when a query row has no valid keys? Give one explicit policy and explain how the caller should handle it.

### Exercise 2 — Hand-check and properties (4 minutes)

For scores `[3, 2, 100]` and mask `[True, True, False]`, write the stable exponentials, approximate the two valid probabilities, and state the output-sum and masked-position invariants. Then state what should happen if `100` is changed to `-100` while its mask remains false.

### Exercise 3 — Review a generated implementation (16 minutes)

Review [`masked_softmax_starter.py`](../../exercises/week_01/masked_softmax_starter.py) against the contract in its docstring and the neutral cases in [`test_masked_softmax_contract.py`](../../exercises/week_01/tests/test_masked_softmax_contract.py).

1. Before running tests, predict the output for ordinary, fully excluded, and extreme-score rows.
2. State the loop or row invariant after each output row is computed.
3. Identify at least one malformed-shape case and one numerical edge case that would distinguish your prediction from an incorrect implementation.
4. Compare the implementation with a small independent reference. Do not treat the starter as its own oracle.
5. Run the contract tests and separate designed exercise failures from import, syntax, or environment failures.
6. Diagnose the minimal cause, propose a correction in a scratch copy, and explain time and auxiliary space.
7. Defend the all-excluded policy and describe one production signal you would monitor for this operation.

Do not modify the starter before writing down your prediction. The starter and test names are intentionally neutral.

### Busy-day minimum (16–18 minutes)

Spend 3 minutes recalling the two prompts below. In 6 minutes, write the input/output contract and the normalization invariant. In 5 minutes, solve the worked example without looking at its result. Use the remaining 2–4 minutes to predict one shape edge case and one numerical edge case. Save code execution for another day.

## Verify, debug, and defend

1. Define batch, sequence, and mask semantics before reading the implementation.
2. Derive the valid-position distribution and prove its normalization invariant.
3. Use extreme values, all-excluded rows, and shape mismatches as counterexamples.
4. Compare against an independent reference and test metamorphic properties.
5. Propose a minimal correction only after identifying the violated contract.
6. Analyze `B` rows of width `T`: time is `O(BT + B)` including row validation, output storage is `O(BT)`, and row-wise temporary storage is `O(T)`.
7. Explain how padding leakage or invalid normalization can affect attention outputs and training or inference diagnostics.

## Revision

- **Day 01 recall (1 minute):** What does a loop invariant prove, and what does a termination measure prove?
- **Day 02 recall (2 minutes):** For `L(w) = 1/2(wx-y)^2`, what is `dL/dw`, and why does gradient descent subtract it?
- Revisit the mask contract and one counterexample about one day, one week, and one month later when practical.

## Submission

Submit your written contract, hand calculation, predicted outputs, counterexamples, test results, diagnosis, minimal scratch correction, complexity, and one production trade-off. Keep personal assessment notes private.
