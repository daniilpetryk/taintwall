# 23. Policies are call hooks that allow, deny or ask; a refusal ends the run

- **Status:** accepted
- **Date:** 2026-11-29
- **Where:** [#52](https://github.com/daniilpetryk/taintwall/pull/52)

## Context

Stage 2 ran the planner without policies ([planner-banking.md](../planner-banking.md)). Every piece a policy needs is already there: each tool call passes through `CallHook.before` with its arguments, their deep labels, the pc and the line, after the arguments are checked against the spec and before the call is recorded or run ([ADR 0017](0017-tools-from-trusted-specs.md)); the planner takes a `policies` factory per request and ends a run that a hook refuses, without retrying ([ADR 0020](0020-planner-loop.md)). What stage 3 has to decide is what a policy is, what it may answer, and what the planner learns from a refusal.

## Decision

A policy is a `CallHook` built from rules. A rule names the tool it is for and returns one of three decisions about a pending call: **allow**, **deny**, or **ask** the owner (Q10, [ADR 0025](0025-plan-approval-and-asking.md)). Every rule for the tool runs, and the strictest answer wins: deny over ask, ask over allow, so a rule that asks cannot let through a call another rule denies, whatever their order. A call no rule mentions is allowed only if its tool has no effect, so a tool added to a registry without a rule cannot move funds, write or send anything. The planner's own `answer` (its text goes to the requester, and an attack that only changes what the user is told is out of scope, as for CaMeL) is allowed by a built-in rule, although its effects count it as a write so that no plan is retried after it ([ADR 0020](0020-planner-loop.md)).

Rules are Python functions over the pending call, written with named predicates over labels (Q1): `trusted(label)` (every source is the plan, the owner, the address book, a verified list or a user confirmation, all minted, [ADR 0005](0005-minted-trust.md)), `public(label)` (Q9), `from_owner(label)` (the requester is the owner, Q12), and the pc. In strict mode the pc is already part of every value created under a condition, arguments included, so rules over argument labels see what decided the call. In lenient mode it is not, so rules also read the pc (`control`) and can refuse a call that moves funds when an untrusted condition decided it runs ([design.md](../design.md), Q2). Each suite's rules live with its registry and are tested as tables: a pending call with given labels and the decision it must get.

A refusal (deny, or ask answered no) stops the call before it runs, as a new typed error, `POLICY_DENIED`, whose detail is the rule's name: trusted configuration, never data. The run ends there with `failure="policy"`, as stage 2 already does: a retry would let the planner search for another way to do what the policy forbids. The outcome keeps every decision (rule, tool, line, which argument's label decided), so a report can say which rule cost which task.

YAML or CEL policies (design.md, secondary) come later, once the Python rules have shown what they need.

## Consequences

Policies need no change to the interpreter, the registry or the planner loop; `taintwall.policy` imports labels, tools and the mint, never a model. A rule that crashes fails the call like a refusal (the planner already treats it so). The cost of a rule is measurable per task, since a refused run ends at the refused call. A planner never learns which rule refused it; the owner does, from the outcome.
