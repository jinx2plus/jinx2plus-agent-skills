---
name: t3-orchestration
description: Coordinate parallel multi-provider agents inside T3 Code using delegate_task. Use for T3 orchestration, cross-model implementation and review, or requests to run Claude, Codex, Gemini or other connected providers together. 한국어 요청인 T3 병렬 위임, 다중 모델 협업, 여러 회사 모델 교차 검토에도 사용한다. Not for explicitly requested Orca orchestration or ordinary single-agent work.
---

# T3 Orchestration

Default for this task: load [token-budget](../token-budget/SKILL.md) and follow its [caveman](../caveman/SKILL.md) response default. Load each skill once. Ask each child for a concise evidence-first result with exact commands, paths, observed checks, and blockers. Preserve the full ownership and acceptance criteria.

Use the host’s native subagent tool for a same-provider child when it supports the requested model and settings. Use T3 delegate_task for a different provider, user-requested settings, background work, an isolated worktree, or when explicitly requested. Host instructions and live tool schemas take precedence.

## Discover and select

1. Discover `orchestrator_capabilities`, `delegate_task`, and `task_cancel` through the host tool catalog. Names may have an MCP prefix. Read their live schemas before constructing calls. If unavailable, report the missing capability; do not simulate delegation.
2. Call `orchestrator_capabilities` once per thread before the first delegation; reuse a result already obtained in this thread. Refresh after a tool error or a user-named provider change. Use its search parameter when a requested model is absent from the short catalog.
3. Honor explicitly named providers, models, effort, agent count, and budget. Check child-task and cross-provider support and constraints. If a chosen provider is disabled or unavailable, say so and request a choice only for the blocked portion; never silently substitute.
4. When the user requests multiple companies without naming them, choose the smallest useful set of available distinct providers, normally two. State the selected roles and models. Provider diversity is not necessarily model-vendor diversity: a provider may expose another company's models. Do not claim vendor independence without checking model identity.
5. Put effort and other tuning settings only in `target.options` (model identity belongs in `target.model`), using option IDs and values returned by capabilities. Do not invent prices, capability rankings, or fixed model IDs. Inherit runtime permissions unless the user requests supervision; a restricted runtime mode is not a read-only sandbox.

## Partition before starting

Choose parallel tasks with independent inputs. A reviewer of code that has not been written must wait for that code; parallel requirements or baseline analysis can start immediately. Keep sequential dependencies sequential.

Prefer one writer plus an independent read-only reviewer for overlapping code. Independent writers may share a checkout only with disjoint file ownership and compatible interfaces. Tell each writer it is not alone, must preserve others' edits, and must report unexpected overlap before touching it. Shared outputs and schema changes can conflict even when filenames differ.

For a separate checkout or PR per child, set `isolation: "worktree"`; let T3 create it. Worktrees start from the parent commit and omit uncommitted edits. If a child needs dirty working-tree changes, use a shared read-only review or provide the exact bounded patch as task input. Inspect the child's diff before integrating; creating a worktree does not integrate it.

## Give each child a complete brief

`delegate_task` transfers only `task`, not parent history. Include:

- Goal, relevant absolute workspace paths, inputs, and acceptance criteria.
- Ownership: allowed files, forbidden writes, and dependencies or interface contracts.
- Relevant user/project constraints and existing changes to preserve.
- Exact scope of permitted commands; review-only children must not edit, deploy, upload, or mutate databases.
- Required evidence: findings with file locations, actual changed files, commands and observed results, unresolved limitations. Distinguish tests actually run from recommendations.
- No recursive delegation unless explicitly assigned. No PR watches by children. For PR work, the final line must include full PR URL, head SHA, and checks/reviews state, following the host's PR rules.

Never include credentials or unrelated private material in briefs. A delegation request does not grant production-write, deployment, messaging, commit, push, or merge permission.

## Dispatch and receive

Use one `delegate_task` call per child with its selected `target.providerInstanceId`, `target.model`, appropriate `role`, and a self-contained `task`. Use `mode: "async"` for parallel work. Use `mode: "wait"` only when the current turn actually needs that result.

Start all ready independent children as a batch when the host permits, then follow returned `next`. If it says completion wakes this thread, end the turn after dispatching the batch. Do not poll `task_status`, sleep, run watcher scripts, or launch duplicate workers while waiting. An accepted child whose wait times out can keep running; do not retry or assume completion. A transport or dispatch timeout may leave acceptance unknown: preserve any receipt and use host recovery guidance before launching a replacement.

Retain taskId, returned link, provider/model, ownership, and dependency for each task in conversation context. Use existing task state for long jobs; create no ledger files for routine jobs. Mention a child thread using its returned link verbatim, never an invented URL or bare ID.

For questions, use the host's pending-request mechanism after reading its schema. Resolve only from existing authorization and evidence; permission prompts remain the user's decision. For delegated review or re-check work, start a new `delegate_task` with the findings and any objections. Fix small findings yourself instead of creating another reviewer.

If the user reduces the agent count, cancels, or changes direction, call `task_cancel` on excess or abandoned tasks. Never use thread interruption as a replacement. A cancellation request alone is not proof a worker stopped; do not concurrently reassign its writable files until terminal state is known. Do not silently change provider after a failure.

## Integrate evidence, not votes

Read terminal results and inspect the relevant artifact or diff. Report failed, partial, and unverified work as such. Agreement between models is not proof; resolve conflicting findings against source, specifications, or a focused real check. Give independent reviewers the raw artifact and acceptance criteria without the author's preferred verdict.

Run focused checks only where integration, missing evidence, or contradictions justify them. Never label help, dry-run, code review, or exit code zero as successful data generation, deployment, or DB promotion.

The final handoff states what changed or was found, which provider/model did each part, evidence actually checked, unresolved disagreements, and remaining work. Follow the host's PR link/watch requirements when applicable. Do not claim every task finished while any required child is running or blocked.

## Example requests

- `$t3-orchestration Codex가 구현하고 Claude가 완성된 diff를 독립 검토해. 수정은 Codex만 해.`
- `$t3-orchestration Claude와 Gemini가 이 설계를 서로의 답을 보지 않고 검토하고, 근거가 충돌하는 부분을 정리해.`
- `$t3-orchestration 두 공급자에게 서로 다른 모듈을 맡겨 병렬 구현해. 파일 소유권과 공통 인터페이스부터 정해.`

This adapts Orca orchestration's self-contained assignments, ownership, wake-driven completion, and evidence handoff to T3's live tool contracts. Orca dispatch IDs, inbox/check commands, worker reopening, and CLI flags do not apply here.
