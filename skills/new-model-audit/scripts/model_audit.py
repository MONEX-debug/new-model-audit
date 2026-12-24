#!/usr/bin/env python3
"""Helpers for auditing a new AI model launch before switching.

Stdlib-only, read-only, no network. Two jobs:

1. Claim ledger: turn launch claims into a markdown table where every
   claim needs a source, a date, and a status. Social-media claims
   start as "unverified" by construction.
2. Cost comparison: old model vs new model at your real token volume.
   Prices are inputs from the providers' pricing pages, never built in.

Examples:
  python3 model_audit.py ledger --model "Model X" \
      --claim "2x faster|official|https://example.com/launch" \
      --claim "beats everything|social|https://example.com/post"
  python3 model_audit.py compare --old-input-price 3 --old-output-price 15 \
      --new-input-price 2 --new-output-price 10 \
      --input-tokens-month 50000000 --output-tokens-month 10000000
"""

import argparse
import sys

CLAIM_TYPES = ("official", "social", "benchmark", "pricing", "access")


def parse_claim(raw):
    """Parse 'claim|type|source' into a dict."""
    parts = [p.strip() for p in raw.split("|")]
    if len(parts) != 3 or not all(parts):
        raise ValueError(
            "claim must be 'text|type|source', got: %r" % raw)
    text, claim_type, source = parts
    if claim_type not in CLAIM_TYPES:
        raise ValueError(
            "claim type must be one of %s, got: %r"
            % (", ".join(CLAIM_TYPES), claim_type))
    return {"claim": text, "type": claim_type, "source": source}


def initial_status(claim):
    """Official claims still need checking; social claims start unverified."""
    if claim["type"] == "social":
        return "unverified (social only)"
    if claim["type"] == "benchmark":
        return "unverified (check eval setup)"
    return "unverified (check official source)"


def make_ledger(model, claims, date=""):
    lines = [
        "# Claim ledger: %s%s" % (model, " — " + date if date else ""),
        "",
        "| Claim | Type | Source | Status | Evidence that would settle it |",
        "|---|---|---|---|---|",
    ]
    evidence = {
        "official": "Official docs/pricing page, dated",
        "social": "An official source saying the same thing",
        "benchmark": "Eval name, setup, baseline, and whether it is cherry-picked",
        "pricing": "Pricing page with date checked; plan and limits included",
        "access": "Who can use it today: public, waitlist, or invite; plan needed",
    }
    for claim in claims:
        lines.append("| %s | %s | %s | %s | %s |" % (
            claim["claim"], claim["type"], claim["source"],
            initial_status(claim), evidence[claim["type"]]))
    if not claims:
        lines.append("| (no claims recorded) | | | | |")
    lines.append("")
    lines.append("Rule: a claim with no dated official source does not "
                 "count toward the switch decision.")
    return "\n".join(lines)


def compare_cost(old_input_price, old_output_price,
                 new_input_price, new_output_price,
                 input_tokens_month, output_tokens_month):
    """Monthly cost old vs new. Prices are per 1M tokens, user-supplied."""
    values = [old_input_price, old_output_price, new_input_price,
              new_output_price, input_tokens_month, output_tokens_month]
    if any(v < 0 for v in values):
        raise ValueError("prices and token volumes cannot be negative")
    old = (input_tokens_month / 1_000_000 * old_input_price
           + output_tokens_month / 1_000_000 * old_output_price)
    new = (input_tokens_month / 1_000_000 * new_input_price
           + output_tokens_month / 1_000_000 * new_output_price)
    delta = new - old
    pct = (delta / old * 100) if old else 0.0
    return {"old_monthly": old, "new_monthly": new,
            "delta_monthly": delta, "delta_pct": pct}


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Claim ledger and cost comparison for a model launch.")
    sub = parser.add_subparsers(dest="command", required=True)

    ledger = sub.add_parser("ledger", help="build a claim ledger")
    ledger.add_argument("--model", required=True)
    ledger.add_argument("--date", default="")
    ledger.add_argument("--claim", action="append", default=[],
                        help="'text|type|source', repeatable; type is one "
                             "of: " + ", ".join(CLAIM_TYPES))

    compare = sub.add_parser("compare", help="old vs new monthly cost")
    compare.add_argument("--old-input-price", type=float, required=True)
    compare.add_argument("--old-output-price", type=float, required=True)
    compare.add_argument("--new-input-price", type=float, required=True)
    compare.add_argument("--new-output-price", type=float, required=True)
    compare.add_argument("--input-tokens-month", type=float, required=True)
    compare.add_argument("--output-tokens-month", type=float, required=True)

    args = parser.parse_args(argv)
    try:
        if args.command == "ledger":
            claims = [parse_claim(c) for c in args.claim]
            print(make_ledger(args.model, claims, args.date))
        else:
            result = compare_cost(
                args.old_input_price, args.old_output_price,
                args.new_input_price, args.new_output_price,
                args.input_tokens_month, args.output_tokens_month)
            print("Old model: $%.2f/month" % result["old_monthly"])
            print("New model: $%.2f/month" % result["new_monthly"])
            print("Delta: %s$%.2f/month (%+.1f%%) at your token volume"
                  % ("+" if result["delta_monthly"] > 0 else "-",
                     abs(result["delta_monthly"]), result["delta_pct"]))
            print("Prices are your inputs — verify them on the pricing "
                  "pages and date the check.")
    except ValueError as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
