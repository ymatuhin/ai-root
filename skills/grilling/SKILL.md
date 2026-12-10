---
name: grilling
description: Пошаговое интервью раундами вопросов для уточнения требований до планирования и кода. Открывай всегда, когда в задаче на фичу, рефакторинг или дизайн есть недосказанность, граничные случаи или 2+ развилки решений; пропускай только для одного простого вопроса.
---

Skip this skill only for a single quick clarifying question — just ask directly. Use it whenever a feature, refactor, or design request leaves material behavior, constraints, or edge cases open (2+ decisions or branches).

Interview the user thoroughly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Default your `➡️` recommendation to the **simplest option** (minimum code, state, and new abstractions), not the most feature-complete one. Whenever a branch noticeably affects implementation size or complexity, state the **complexity cost** in 1 line inside the question (e.g., *"Option A: no new state, matches the existing feature; Option B: ~100 lines and a second async pipeline"*). Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), look it up yourself or delegate when subagents are available and useful; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for that exploration to finish; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when material behavior, constraints and scope are settled, with remaining assumptions explicit. Reuse previously agreed answers and confirm the shared understanding before implementation. Routine implementation details do not require an interview.
