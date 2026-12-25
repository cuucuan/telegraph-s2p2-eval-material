# Telegraph Season II Part 2 — Evaluation Pool Material

Entry track: **Evaluation Pool Material** (Season II Part 2, 17 Dec 2026 – 1 Jan 2027 23:59 UTC).

## What was contributed

Signed evaluation-pool rows (`preference_pair`: prompt, truth, chosen, rejected)
uploaded to the Telegraph testnet node (Ethereum Sepolia, chain 11155111) via
`POST /api/evalpool/submissions`, credited to contributor wallet
`0x1F010adeD49AaDbFCf5D9D86337BC609518073cA`.

Each prompt embeds a complete input artifact (code, contract excerpt, invoice
set, moderation case, fraud signals, document metadata, model output, support
thread, text passage) so the row is self-contained and independently testable.
The truth is derived from that artifact only — arithmetic rows are computed,
not estimated. Row content itself is **not** published here, per the
evaluation-material confidentiality guidance; this repo publishes the
inventory, counts, hashes and verification tooling instead.

## Inventory

See `inventory.json` for per-intent row counts and file hashes, and
`evidence.md` for upload receipts and admitted counts from the node's
`/api/evalpool/submissions/mine` endpoint.

Missions covered: Exchange, Stablecoin, Institutional Markets, Legal,
Consumer Platform, Personal Agent, Model Economy, Consumer Automation,
Business & Commerce, Healthcare & Life Sciences, Science & Engineering,
Web3 Native & DeFi (via the intents' mission mapping).

## How to verify (accessible demo equivalent)

```bash
python3 verify.py
```

This queries the public node status endpoint for each intent and the
contributor's own row list, then prints per-intent admitted/eligible counts
for this contributor. No keys are needed; row content is never returned by
the node.

## Method notes

- Pilot first: small batches per intent, measured the node's material-check
  outcome, then scaled only intent families whose prompts are complete
  input artifacts (live-data snapshot prompts were dropped after the pilot
  showed they are held for review).
- Rejected answers are plausible-but-wrong (wrong verdict, wrong number,
  swapped parties), not strawmen, so pairs discriminate answer quality.
- No real funds were used: testnet only, evaluation upload has no fee/bond.

## Contact

- GitHub: cuucuan
- Email: esaairdrop@gmail.com
- Discord: esaairdrop
- Payout address: 0x05C2EdeE85BE2c57899688B996E29cf79609f000
