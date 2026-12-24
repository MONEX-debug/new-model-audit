---
name: new-model-audit
description: Audit a newly launched AI model (Claude, GPT, Gemini, or any other) before switching to it or paying for it. Use when a new model drops and the user asks "should I switch", "is it actually better", "what does it cost", or shares launch hype. Separates official claims from social-media claims, checks real access, dated pricing/context/limits, benchmark cherry-picking, and migration cost; verdict Switch now, Test side-by-side, Wait, or Skip the hype.
license: MIT
metadata:
  author: MONEX-debug
  version: "0.1.0"
---

# New Model Audit

Every model launch arrives wrapped in hype: official claims, cherry-
picked benchmarks, and social posts quoting each other. This audit
separates what is proven from what is repeated, before you switch a
workflow or a subscription.

Not affiliated with Anthropic, OpenAI, Google, or any model provider.
Model and product names are used only to identify what is being audited.

## When to use

- A new Claude, GPT, Gemini, or other model launched and the user
  asks whether to switch, upgrade, or pay.
- Launch claims conflict: the blog says one thing, social posts say
  more.
- Planning a migration and pricing the move.

## When not to use

- Benchmarking models yourself on your own eval set (this audit
  checks claims; your eval settles quality).
- Reviewing a model with no launch claims to check.

## Workflow

### 1. Build the claim ledger

List every claim that matters and tag its source: official (provider
blog/docs/pricing), social (posts, videos, threads), benchmark,
pricing, or access. Use `scripts/model_audit.py ledger` to format
it. A claim with no dated official source does not count toward the
decision — social repetition is not evidence.

### 2. Check real access

Who can actually use it today: public, waitlist, invite-only, API
only, or one app only? Which plan or tier? Region limits? Rate
limits that make the headline context window theoretical? "Launched"
often means "announced".

### 3. Price it with dated sources

Input/output price per 1M tokens, cached price, context window, max
output, and plan price — from the pricing page, with the date
checked. Never quote remembered prices as current. Compare old vs
new at the user's real token volume with
`scripts/model_audit.py compare`.

### 4. Interrogate the benchmarks

For each headline number: which eval, what setup, compared against
which baseline, run by whom? Cherry-picking signs: only favourable
evals shown, old baselines, prompts tuned for one model, no variance
or sample size, "up to" numbers. A benchmark that does not resemble
the user's work is decoration.

### 5. Name what actually changed

Versus the previous model the user runs: capability, speed, context,
price, limits, tool use, refusal/style behaviour. Separate "new
model" from "new name for a tier shuffle". Check deprecations: is
the old model being retired, and by when?

### 6. Price the migration

Prompt changes, parameter changes, re-testing, downtime risk, and
the cost of being wrong. A better model that breaks a tuned workflow
is a project, not an upgrade.

### 7. Give the verdict

- **Switch now** — official claims verified, access real, price and
  limits fit, migration small.
- **Test side-by-side** — promising but unproven on the user's work;
  name the test (same prompts, both models, scored blind if possible).
- **Wait** — access limited, pricing unclear, or early reports of
  regressions; name what would change the verdict and when to re-check.
- **Skip the hype** — claims collapse to social repetition, or the
  change does not touch the user's use case.

## Guardrails

- Never invent prices, limits, or benchmark scores. Dated official
  sources or "unverified".
- Popularity is not evidence; a thousand reposts of one claim is one
  claim.
- State what you could not verify (no access, no pricing page yet)
  instead of filling the gap.
- No affiliation claims: this audit is independent of every provider.

## Output contract

```markdown
# New model audit: <model> — <date>
## Verdict: Switch now | Test side-by-side | Wait | Skip the hype
<decisive evidence in 2-3 sentences>
## Claim ledger
| Claim | Type | Source | Status | Evidence that would settle it |
|---|---|---|---|---|
## Access
<who can use it today, plan/tier, region and rate limits>
## Pricing and limits (checked <date>)
<old vs new at the user's volume, context, max output>
## Benchmarks
<each headline number and how much to trust it>
## What actually changed
<vs the model the user runs now; deprecations>
## Migration cost
<prompt/parameter changes, re-testing, risk>
```

## References

- `references/hype-red-flags.md` — launch-hype pattern catalogue.
- `scripts/model_audit.py` — claim ledger + cost comparison, stdlib-only.
