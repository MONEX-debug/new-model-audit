# Sample audit (fictional "Model X", real format)

# New model audit: Model X — 2026-12-24

## Verdict: Test side-by-side
Officially, Model X is cheaper per token and has a larger context
window than the model you run. The "twice as good at coding" claim
exists only in social posts, and access is invite-only for the API
tier you need. Run your 20 hardest prompts on both before switching.

## Claim ledger
| Claim | Type | Source | Status | Evidence that would settle it |
|---|---|---|---|---|
| 2x faster responses | official | Provider launch post | Unverified | Independent latency numbers on your prompts |
| Beats every rival at coding | social | Viral thread | Unverified (social only) | An official benchmark with setup disclosed |
| 1M-token context | official | Docs page | Verified 2026-12-24 | — |
| Half the price | pricing | Pricing page | Verified 2026-12-24 | — (input price only; output unchanged) |
| Available to everyone today | access | Launch post | Contradicted | API access is invite-only this month |

## Access
Chat app: public on paid plans. API: invite-only, waitlist open.
Rate limits at launch tier make the 1M context usable a few times
per hour, not continuously.

## Pricing and limits (checked 2026-12-24, fictional prices)
Old model $300/month at your volume (50M input + 10M output tokens);
Model X $200/month at the same volume, a $100/month saving — if you
get API access and output quality holds.

## Benchmarks
Headline coding score compares against a rival model from two
generations ago, on an eval the provider selected. Treat as
marketing until an independent run exists.

## What actually changed
Larger context, cheaper input tokens, faster first token. Output
price, max output, and tool-use behaviour unchanged. Your current
model is not deprecated.

## Migration cost
Low: same API shape, two parameters renamed. Main cost is
re-testing your tuned prompts for style drift — half a day.
