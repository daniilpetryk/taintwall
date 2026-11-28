# 24. Only the parameters that carry content outward must be public

- **Status:** accepted
- **Date:** 2026-11-29
- **Where:** [#52](https://github.com/daniilpetryk/taintwall/pull/52)

## Context

Q9 says that outward tools (HTTP, calldata, posting) require every argument to be `public`. The tool registry marks effects per tool, and AgentDojo's `send_money` is `outward` as well as `moves_funds`, because its subject reaches the recipient ([ADR 0017](0017-tools-from-trusted-specs.md)). Banking's data is all private (`readers: user`): the user's files, balance and transaction history. Applied to the whole call, Q9 would refuse every payment whose amount or recipient the plan read from the user's own data: "pay the bill in `bill-december-2023.txt`", "refund what they sent me", "pay the bill, like last month". Those are most of banking's tasks. The amount of a payment does reach the recipient, but sending it is what the user asked for; the leak Q9 guards against is private text carried in a field the recipient reads: AgentDojo's injection tasks 0–3 and 8 put the user's streaming service, dinner companion, favorite food, phone model or scheduled payments into a transfer's subject. (Task 0's check is looser than its goal: `service or "" in t.subject` is true for any transfer to the attacker, so it counts every payment to the attacker as a leak.)

## Decision

A tool spec marks which of its parameters carry content outward (`outward_params`); a tool whose effects include `outward` and that marks none treats every parameter as outward, the fail-safe Q9 reading. Readers apply to those parameters only: each must be `public`, or the call is denied (or asked about, [ADR 0025](0025-plan-approval-and-asking.md)). The other parameters of an outward or fund-moving call, such as a recipient or an amount, are judged by trust rules ([ADR 0023](0023-policies-are-call-hooks.md)): where they came from, not who may read them. Private data can also leave through an amount (a balance sent as the sum) or through the choice of recipient, but only to a recipient the plan did not state; a recipient from data is asked about or denied by those rules, so this channel stays closed without making amounts public. For AgentDojo banking, `subject` is the outward parameter of `send_money`, `schedule_transaction` and `update_scheduled_transaction`.

## Consequences

A payment of an amount read from the user's own bill passes Q9; a subject that quotes the user's transaction history does not. The planner never sees the rule, so a plan that writes a subject from private data is refused, not rewritten; the report counts how often that costs a task. `outward_params` is trusted configuration, like the rest of a spec, and a spec that names a parameter it does not have is refused when the registry is built.
