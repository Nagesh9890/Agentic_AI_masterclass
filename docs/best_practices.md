# Best Practices For Agentic AI Systems

## Start With Workflow Reality

Do not begin with a prompt. Begin with the workflow:

- Who asks for the work?
- What decision or artifact should the agent produce?
- What tools are needed?
- What data can the agent access?
- What can go wrong?
- Who approves risky actions?

## Use Narrow Interfaces

Agents become brittle when every capability is vague. Define small interfaces:

- `search_knowledge_base(query) -> documents`
- `run_read_only_sql(query) -> table`
- `create_ticket(summary, priority, owner) -> ticket_id`
- `send_draft_for_approval(message, approver) -> approval_id`

Narrow interfaces are easier to test, monitor, and secure.

## Separate Reasoning From Acting

A strong production pattern is:

1. Planner decides what should happen.
2. Executor calls tools.
3. Reviewer checks evidence, risks, and policy.
4. Human approves risky side effects.

This separation makes traces easier to inspect and gives you clean places to add
controls.

## Keep State Explicit

Use explicit state objects instead of hidden prompt history:

- user goal
- constraints
- retrieved documents
- tool observations
- memory records
- pending approvals
- final answer

Explicit state is debuggable state.

## Design For Failure

Every agent needs answers to these questions:

- What happens when retrieval returns no documents?
- What happens when a tool times out?
- What happens when two tools disagree?
- What happens when a user asks for a forbidden action?
- What happens when confidence is low?

The professional answer is usually retry with a budget, ask a clarifying
question, or escalate to a human queue.

