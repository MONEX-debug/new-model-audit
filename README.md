# new-model-audit

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/MONEX-debug/new-model-audit)](https://github.com/MONEX-debug/new-model-audit/releases)
[![Tests](https://github.com/MONEX-debug/new-model-audit/actions/workflows/test.yml/badge.svg)](https://github.com/MONEX-debug/new-model-audit/actions/workflows/test.yml)

An agent skill that audits a newly launched AI model — Claude, GPT,
Gemini, whoever just dropped — **before** you switch to it or pay
for it.

Launch day is hype day: official claims, cherry-picked benchmarks,
and a thousand posts quoting each other. This skill builds a claim
ledger (official vs social, every claim dated and sourced), checks
who can actually use the model today, prices it against the model
you run now, and ends in one verdict: **Switch now**, **Test
side-by-side**, **Wait**, or **Skip the hype**.

| Sample verdict | What it means |
|---|---|
| Switch now | Claims verified, access real, price fits, migration small |
| Test side-by-side | Promising but unproven on your work — exact test named |
| Wait | Access limited or pricing unclear — re-check trigger named |
| Skip the hype | Claims collapse to social repetition |

## Install

```bash
npx skills add MONEX-debug/new-model-audit
```

Or copy `skills/new-model-audit/` into your agent's skills directory.

## Example

> "The new Claude model just launched and everyone says it's twice
> as good. Should I switch my workflow?"

> "A new GPT model dropped. Is it actually cheaper for my volume?"

The audit separates official claims from social-media claims, checks
real access (public vs waitlist vs invite, plan needed), pulls
pricing/context/limits from dated sources, interrogates the
benchmarks for cherry-picking, names what actually changed versus
your current model, and prices the migration.

See [`examples/sample-audit.md`](examples/sample-audit.md) for the
output format (fictional model, real format).

## What it checks

- Claim ledger: every launch claim tagged official / social /
  benchmark / pricing / access, with source and status.
- Real access: who can use it today, which plan, region and rate
  limits behind the headline numbers.
- Dated pricing: per-1M-token prices, context, max output — old vs
  new at your token volume, never from memory.
- Benchmark cherry-picking: eval setup, stale baselines, "up to"
  numbers, missing variance.
- Migration cost: prompt and parameter changes, re-testing, and
  deprecation deadlines for the model you run now.

## The helper script

```bash
python3 skills/new-model-audit/scripts/model_audit.py ledger \
  --model "Model X" --date 2026-12-24 \
  --claim "2x faster|official|https://example.com/launch" \
  --claim "beats everything|social|https://example.com/post"

python3 skills/new-model-audit/scripts/model_audit.py compare \
  --old-input-price 3 --old-output-price 15 \
  --new-input-price 2 --new-output-price 10 \
  --input-tokens-month 50000000 --output-tokens-month 10000000
```

Stdlib-only, read-only, no network. Prices are inputs from the
providers' pricing pages, so the script never quotes a stale price.

## Safety

Readable before install: one `SKILL.md`, one reference checklist, one
small stdlib-only Python script. It formats claims and does
arithmetic; it calls no APIs and spends nothing.

Not affiliated with Anthropic, OpenAI, Google, or any model
provider. Model and product names are used only to identify what is
being audited.

## Related

- [free-trial-audit](https://github.com/MONEX-debug/free-trial-audit) —
  audit an AI tool's free trial before you enter a card.
- [skill-safety-audit](https://github.com/MONEX-debug/skill-safety-audit) —
  audit an agent skill before you install it.
- [skill-porter](https://github.com/MONEX-debug/skill-porter) —
  port a skill between Claude, ChatGPT, and generic agents.
- [prompt-migration-check](https://github.com/MONEX-debug/prompt-migration-check) —
  check what breaks when a prompt moves between models.
- [skill-fusion](https://github.com/MONEX-debug/skill-fusion) —
  combine two skills into one without conflicts.
- [context-diet](https://github.com/MONEX-debug/context-diet) —
  slim a bloated prompt without changing its meaning.

If this saved you from switching on hype, a star helps the next
person audit the next launch first.

## License

MIT
