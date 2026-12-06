# 24-Week Curriculum

This curriculum is a progression across five tracks, not 24 isolated subjects. The weekly schedule follows the repository README: Monday DSA, Tuesday ML/math, Wednesday verification, Thursday LLM/agentic AI, Friday DSA extension, and Saturday systems/practical assessment. A lesson may combine tracks when the connection is useful. Future lessons are not considered published until written and reviewed.

**Time budget:** 45 minutes each weekday, 90 minutes Saturday (5.25 hours total). Sundays are rest or optional backlog/revision. Busy-day minimum: 15–20 minutes using the recall prompt and the first exercise step.

## Track A — DSA from first principles

Build from invariants and complexity to hashing, prefix sums, two pointers, sliding windows, binary search over monotonic predicates, stacks, queues, heaps, trees, graph traversal, BFS/DFS, expanded state spaces, Dijkstra, topological sorting, union-find, greedy reasoning, and dynamic programming. Derive states and recurrences; extend known algorithms rather than memorize unrelated solutions.

## Track B — ML and mathematical foundations

Probability and statistics; linear algebra and shapes; optimization and gradient descent; loss functions and regularization; bias/variance; classification and calibration; ranking metrics; embedding and contrastive learning; distillation; attention mathematics; numerical stability; experimental design and A/B tests. Each topic connects a mathematical claim to implementation behavior, debugging, or evaluation.

## Track C — Modern LLM and AI engineering

Transformer architecture; MHA, MQA, GQA and RoPE; tokenization; MoE; pretraining and post-training; SFT, LoRA/QLoRA, RLHF, DPO and GRPO; reasoning and test-time compute; synthetic data and verifiable rewards; KV cache; FlashAttention and PagedAttention; continuous batching; speculative decoding; quantization; distributed training/inference; inference engines; advanced RAG; agents, MCP/tool calling, context engineering, memory/state, and evaluation. Revisit the plan periodically; update only when a change materially affects durable engineering practice.

## Track D — AI-native software engineering

Independently formulate problems, review invariants, construct counterexamples, and use differential, property-based, metamorphic, boundary, adversarial, and regression tests. Practice hypothesis-driven debugging; numerical, tensor-shape, gradient, and distributed synchronization correctness; profiling; memory/latency optimization; repository comprehension; AI-generated diff review; abstraction reduction; and decision defense. Buggy code exercises do not disclose the bug before an attempt.

## Track E — Senior ML system design and interview readiness

Web and enterprise search; hybrid/dense retrieval and ANN; ranking/reranking; embeddings; permission-aware retrieval; recommendation; distributed training; model serving/inference; latency, throughput, cost, evaluation and observability; agentic RAG; reliability, security and prompt injection; project deep dives; technical leadership and communication; and senior-level mock interviews. Start with search/ranking experience and progressively broaden.

## Week-by-week progression

| Week | Emphasis and progression | Saturday outcome |
|---:|---|---|
| 01 | Problem contracts, invariants, loop reasoning, complexity, probability/optimization vocabulary, tensor shape contracts | Explain and test a small algorithm from specification; identify a flawed implementation's failure mode |
| 02 | Arrays, hashing, frequency maps, prefix sums; expected vs worst-case costs; numerical and shape assertions | Design a robust feature aggregation path and analyze its correctness |
| 03 | Two pointers, sliding windows, binary search and monotonic predicates; gradient descent and loss intuition | Derive a predicate and boundary tests; connect optimization symptoms to hypotheses |
| 04 | Stacks, queues, heaps; cumulative assessment of weeks 1–3; review spaced recall | Cumulative assessment 1: invariants, complexity, testing, and a small ML debugging case |
| 05 | Trees, recursion, DFS/BFS; probability/statistics; attention as weighted aggregation | Trace traversal state and explain attention tensor dimensions |
| 06 | Unweighted shortest paths, grids, visited/distance invariants; transformer blocks and residual paths | Design a state model for grid routing and a simple transformer correctness check |
| 07 | Expanded state-space BFS: keys, resources, obstacle budgets; DP state and recurrence; positional information/RoPE | Compare state encodings and show why position changes attention behavior |
| 08 | Dijkstra, topological order, union-find; cumulative assessment; optimization and numerical stability | Cumulative assessment 2: state-space search plus transformer/math code review |
| 09 | Ranking metrics, calibration, experimental design; pairwise/listwise learning and distillation | Specify offline and online evaluation for a synthetic ranking change |
| 10 | Embeddings, contrastive objectives, negative sampling, distributed PyTorch basics | Debug a synthetic contrastive batch with shape and gradient checks |
| 11 | Greedy proofs and DP extensions; SFT, LoRA/QLoRA and post-training distinctions | Defend when a lightweight adaptation method is appropriate |
| 12 | Cumulative assessment; DPO/RLHF/GRPO at objective level; PyTorch gradient correctness | Assessment 3: ranking/embedding design and a code verification exercise |
| 13 | Hybrid retrieval, ANN trade-offs, query understanding; RAG retrieval and grounding | Design a retrieval evaluation set and failure taxonomy |
| 14 | Permission-aware enterprise retrieval, freshness, ACL filtering; agent/tool boundaries and MCP | Threat-model retrieval permissions and tool execution for synthetic data |
| 15 | Context engineering, state/memory, agentic RAG; evaluation and observability | Define a measurable agent workflow with stop conditions and trace signals |
| 16 | Reliability, security, prompt injection, serving SLOs; cumulative assessment | Assessment 4: system failure analysis and secure retrieval design |
| 17 | Unfamiliar repository comprehension; test design; differential/property/metamorphic testing | Review a small synthetic repository and propose a test plan |
| 18 | Distributed training correctness, synchronization, data partitioning; communication costs | Find a distributed correctness risk from logs and system assumptions |
| 19 | Inference performance, KV cache, batching, memory; profiling and latency decomposition | Analyze a serving bottleneck and choose a measurement before optimizing |
| 20 | FlashAttention/PagedAttention concepts, quantization, speculative decoding; cumulative assessment | Assessment 5: inference trade-offs plus implementation review |
| 21 | Mixed DSA under interview constraints; AI-assisted coding simulations with independent formulation | Complete a timed problem and defend invariants, edge cases, and complexity |
| 22 | ML system design: search/recommendation/serving; project deep dive and leadership | Present a synthetic end-to-end design and a concise project narrative |
| 23 | Mock interviews across coding, ML fundamentals, and systems; targeted revision | Identify evidence-backed topics to revisit; no invented score or completion status |
| 24 | Full mock loop, cumulative assessment, revision and ongoing maintenance plan | Assessment 6: integrated interview simulation and next-cycle plan |

The specific daily lesson titles are assigned as lessons are authored. The weekly emphasis and rhythm do not imply that every weekday must cover every track.

## Revision cadence

Recall a concept about one day, one week, and one month after first learning it when scheduling permits. The tracker records publication only; learner completion and personal review notes stay private. Weeks 4, 8, 12, 16, 20, and 24 contain cumulative assessments.

## Evolution policy

Foundational algorithmic, mathematical, and systems principles remain the curriculum spine. Review evolving LLM engineering topics periodically, consult current primary technical sources before claiming version-sensitive details, and revise only when the change affects concepts, trade-offs, or interview-relevant engineering judgment. Do not chase every framework release.
