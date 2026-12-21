# ADR Format

ADRs live in `docs/adr/` and use sequential numbering: `0001-slug.md`, `0002-slug.md`, etc.

Create the `docs/adr/` directory lazily: only when the first ADR is needed.

## Template

```md
# {Short title of the decision}

{1-3 sentences: what's the context, what did we decide, and why.}
```

That's it. An ADR can be a single paragraph. The value is in recording *that* a decision was made and *why*, not in filling out sections.

## Optional sections

Only include these when they add genuine value. Most ADRs won't need them.

- **Status** frontmatter (`proposed | accepted | deprecated | superseded by ADR-NNNN`): useful when decisions are revisited
- **Considered Options**: only when the rejected alternatives are worth remembering
- **Consequences**: only when non-obvious downstream effects need to be called out

## Numbering

Scan the target `docs/adr/` directory for the highest existing number and increment by one.

## Single vs multi-context repos

**Single context (most repos):** One `docs/adr/` directory at the repo root.

**Multiple contexts or packages:** An `ADR-MAP.md` at the repo root maps ADR scopes to their `docs/adr/` directories (without listing individual ADR files):

```md
# ADR Map

## Scopes

- [Cross-package](./docs/adr): decisions and contracts spanning multiple packages
- [Web App](./apps/web/docs/adr): local decisions for the web app

## Where to put a new ADR

- Cross-package decision (2+ packages, shared contract, or monorepo setup) → root `docs/adr/`
- Local decision for a single package or context → `<package>/docs/adr/` (create lazily on first ADR and register it in this map)
```

The skill infers which structure applies:

- If `ADR-MAP.md` exists, read it to find the target `docs/adr/` directory; when creating a new `<package>/docs/adr/` for the first ADR in that scope, register it in `ADR-MAP.md`
- If `ADR-MAP.md` does not exist but `GLOSSARY-MAP.md` exists, use root `docs/adr/` for shared decisions and `<context>/docs/adr/` for context-specific ones (create `ADR-MAP.md` when local `docs/adr/` directories appear or ADR scopes diverge from glossary contexts)
- If neither exists, use a single root `docs/adr/` created lazily on the first ADR

When multiple scopes exist, infer whether the decision is cross-cutting or local to one package/context. If unclear, ask.

## When to offer an ADR

All three of these must be true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will look at the code and wonder "why on earth did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If a decision is easy to reverse, skip it: you'll just reverse it. If it's not surprising, nobody will wonder why. If there was no real alternative, there's nothing to record beyond "we did the obvious thing."

### What qualifies

- **Architectural shape.** "We're using a monorepo." "The write model is event-sourced, the read model is projected into Postgres."
- **Integration patterns between contexts.** "Ordering and Billing communicate via domain events, not synchronous HTTP."
- **Technology choices that carry lock-in.** Database, message bus, auth provider, deployment target. Not every library: just the ones that would take a quarter to swap out.
- **Boundary and scope decisions.** "Customer data is owned by the Customer context; other contexts reference it by ID only." The explicit no-s are as valuable as the yes-s.
- **Deliberate deviations from the obvious path.** "We're using manual SQL instead of an ORM because X." Anything where a reasonable reader would assume the opposite. These stop the next engineer from "fixing" something that was deliberate.
- **Constraints not visible in the code.** "We can't use AWS because of compliance requirements." "Response times must be under 200ms because of the partner API contract."
- **Rejected alternatives when the rejection is non-obvious.** If you considered GraphQL and picked REST for subtle reasons, record it; otherwise someone will suggest GraphQL again in six months.
