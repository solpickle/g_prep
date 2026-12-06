# GP-W01-D02 — Gradients, Loss Functions and Optimization from First Principles

## Metadata

- **Week/day:** Week 01, Day 02
- **Tracks:** B — ML and mathematical foundations; D — AI-native code verification
- **Estimated time:** 45 minutes total
- **Difficulty:** Intermediate
- **Prerequisites:** Basic algebra and derivatives are helpful. Day 01 is useful context, but all concepts needed here are introduced again.

## Learning objectives

By the end, you should be able to:

- Explain a derivative as local sensitivity and connect its sign to the direction of change.
- Derive the gradient of squared error for a one-parameter regression model.
- Compute a gradient-descent update by hand and explain the role of the learning rate.
- State the convergence range for the single-example scalar case and explain how a large step can destabilize it.
- Use a finite-difference check to separate a mathematical mistake from an implementation mistake.
- Independently verify a small generated optimization implementation with tests and counterexamples.

## 45-minute plan

| Activity | Time |
|---|---:|
| Recall from Day 01 | 3 min |
| Concept and derivative | 12 min |
| Worked example | 7 min |
| Interview questions | 4 min |
| Numerical check | 5 min |
| Code verification exercise | 12 min |
| Wrap-up | 2 min |

## Conceptual teaching

### 1. A derivative measures local sensitivity

For a scalar function `L(w)`, its derivative at `w` is the local rate at which the loss changes as the parameter changes. For a small change `Δw`,

```text
L(w + Δw) ≈ L(w) + (dL/dw) Δw
```

The derivative has a sign and a magnitude. A positive derivative means a small positive change in `w` tends to increase the loss locally; a negative derivative means it tends to decrease it. The magnitude describes sensitivity in the units of loss per unit of parameter. A derivative is a local approximation, not a guarantee about arbitrarily large steps.

For many parameters collected in a vector `w`, the gradient `∇L(w)` contains one partial derivative per parameter. Here we use one scalar parameter so the chain rule and update direction are visible without matrix notation.

### 2. Define the model and loss before differentiating

Use one observed input and target, `x` and `y`, and a model with one weight:

```text
prediction = w x
L(w) = 1/2 (w x - y)^2
```

The factor `1/2` is a convention that cancels the `2` from differentiating a square. It does not change which `w` minimizes the loss.

Apply the chain rule. Let the residual be `r = w x - y`. Then `L = 1/2 r²`, `dL/dr = r`, and `dr/dw = x`. Therefore:

```text
dL/dw = (w x - y) x = x (w x - y)
```

Writing the model, loss, and residual explicitly helps catch a common class of math errors: differentiating the loss while silently changing the model or omitting a factor from the chain rule.

### 3. Gradient descent chooses a local downhill step

For a positive learning rate `η`, gradient descent updates:

```text
w_next = w - η (dL/dw)
```

The minus sign moves against the local slope. `η` controls the step size. If it is too small, progress can be slow. If it is too large, the update can cross the minimum repeatedly and grow farther away. A zero gradient means the local first-order rule makes no update; that can indicate a minimum, a maximum, a saddle point in higher dimensions, or a flat region.

### 4. A stability result for this simple model

The loss is minimized at `w* = y/x` when `x ≠ 0`. Substituting the derivative into the update gives:

```text
w_next = w - η x (w x - y)
```

Let `e = w - w*` be the parameter's error from the optimum. Since `w x - y = x e`,

```text
e_next = (1 - η x²) e
```

The error shrinks in magnitude exactly when `|1 - η x²| < 1`, which gives `0 < η < 2/x²`. This bound assumes one scalar parameter, one fixed training example, this squared-error loss, and exact arithmetic. It is not a universal learning-rate rule for neural networks. It does show why feature scale matters: changing `x` changes the curvature and the stable step-size range.

### 5. Check a derivative numerically

A central finite difference approximates a derivative using nearby function values:

```text
g_fd(w) = (L(w + h) - L(w - h)) / (2h)
```

For a smooth function, this approximation improves as `h` gets smaller until floating-point roundoff becomes significant. A finite-difference comparison is a debugging tool: if it disagrees with the analytic derivative, investigate the derivation or implementation. It does not prove the whole optimizer is correct.

## Worked teaching example (solved)

Take `x = 2`, `y = 3`, and start at `w₀ = 0`. The loss is `L(w) = 1/2 (2w - 3)²`. Its derivative is `2(2w - 3)`, so at `w₀` the gradient is `-6`. With learning rate `η = 0.1`,

```text
w₁ = 0 - 0.1(-6) = 0.6
L(w₀) = 4.5
L(w₁) = 1/2 (1.2 - 3)² = 1.62
```

The parameter moved toward the optimum `w* = 1.5`, and the loss decreased. The error multiplier is `1 - 0.1 × 2² = 0.6`, so each exact update leaves 60% of the prior error. If `η = 0.5`, the multiplier is `-1`: the update reaches the same error magnitude on the opposite side rather than shrinking it. The stability derivation above explains why that boundary is not a convergent step.

This example is solved for teaching. The exercises below are unsolved.

## Practice exercises

### Exercise 1 — ML interview questions (4 minutes)

Answer briefly:

1. Why does gradient descent subtract the gradient?
2. What does the factor `1/2` change in the squared-error loss, and what does it leave unchanged?
3. Why does a learning rate that works for one feature scale fail after that feature is rescaled?

### Exercise 2 — Numerical verification (5 minutes)

For `x = 2`, `y = 3`, and `w = 0.4`, compute the analytic derivative from the loss above. Then approximate it with a central finite difference using `h = 10⁻⁵`. Compare the values and explain one reason they may differ slightly in a floating-point implementation.

### Exercise 3 — Inspect an optimization implementation (12 minutes)

Review [`optimization_starter.py`](../../exercises/week_01/optimization_starter.py) against its docstring contract and the tests in [`test_optimizer_contract.py`](../../exercises/week_01/tests/test_optimizer_contract.py).

1. Write down the expected result for zero, one, and multiple updates before running the tests.
2. State the derivative and update invariant you expect each iteration to satisfy.
3. Construct a small counterexample that distinguishes your expected behavior from the implementation.
4. Compare the derivative in the implementation with your finite-difference result.
5. Run the tests. Separate failures that the exercise is designed to expose from unexpected errors in the test environment.
6. Diagnose the cause, propose a minimal correction in a scratch copy, and analyze time and auxiliary space.
7. Defend what this scalar example does and does not establish about neural-network training.

Do not change the starter before recording your prediction. The exercise file and test names are intentionally neutral.

### Busy-day minimum (15–20 minutes)

Derive `dL/dw` for `L(w) = 1/2(wx-y)²`, compute the first update in the worked example, and answer: what changes if the learning rate is multiplied by ten? Save code inspection for another day.

## Verify, debug, and defend

1. Define the model, loss, assumptions, and expected update independently.
2. Check the derivative with the chain rule and a finite difference.
3. Use a counterexample and tests to inspect repeated updates.
4. Distinguish a wrong derivative from a wrong update loop.
5. Propose the smallest correction only after identifying the root cause.
6. Analyze `steps` updates for time and auxiliary space.
7. State the limits of the scalar convergence result and defend your step-size reasoning.

## Revision

- **Recall from GP-W01-D01 (3 minutes):** What does a loop invariant establish, and how is it different from a termination measure?
- Revisit the derivative and learning-rate stability result in about one day, one week, and one month when practical.

## Submission

Submit your derivative, finite-difference check, expected update sequence, counterexample, tests, diagnosis, minimal correction, complexity, and one limitation of the worked model. Keep personal assessment notes private.
