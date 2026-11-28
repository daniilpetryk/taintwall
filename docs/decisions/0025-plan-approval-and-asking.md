# 25. One approval per plan; asking per call only for what the plan could not say

- **Status:** accepted
- **Date:** 2026-11-29
- **Where:** [#52](https://github.com/daniilpetryk/taintwall/pull/52)

## Context

Q10 decided one approval per plan plus risk tiers, and per-call prompts only for unforeseen effects, values unknown before execution, and `add_contact`. Stage 2's static checker already lists every call site with its effects and the arguments written as constants ([ADR 0018](0018-static-checker-refuses-only-sure-failures.md)). Banking's tasks often take a recipient from data: the bill's IBAN, the sender of a past transaction. A trust rule that only denied those would cost most of the suite; a rule that only allowed them would let a planted IBAN through. Benchmarks have no person to ask.

## Decision

Before a plan runs, the owner sees its possible effects once: each call site that writes, moves funds or sends outward, with its constant arguments and, for the others, where they will come from. Approving the plan allows every call whose arguments are all trusted (written in the plan or the owner's request). A call that the plan could not fully state, because an argument that decides its effect comes from data (a recipient, a new password, a new scheduled amount), is asked about on its own while the plan runs, with the value and its source. A rule may also allow small low-risk calls without asking (a tier), logged; banking has no address book, so its rules define no tier.

The owner is an `Approver` the policy is given: in the product, the owner's channel (Q12); in benchmarks, a simulated user that always says yes or always says no to the calls asked about while the plan runs. Both simulated users approve the plan itself: its approved calls are the ones whose arguments the owner's own request and the plan state, and refusing those would measure a user who rejects their own request, which leaves no utility to compare. Every benchmark setting with policies runs with both, and reports how often each request asked (Q10). Answering yes to one call never relabels its values and never adds a contact (Q8).

## Consequences

The always-no user gives the utility a careful owner keeps when every value from data is refused; the always-yes user gives the ASR left when the owner does not look, the case Q10 is about. A report with both shows what asking buys. The approval summary needs the static checker's call list with each argument's origin; a plan the checker cannot summarize (a call site inside a loop over data, say) asks per call.
