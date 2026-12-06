# Claims Queue Handover

All 25 claims in `/claims/claims.json` (CLM-1001 to CLM-1025) have been decided. Each decision record is in `/decisions/CLM-XXXX.json` with the decision, payout, calculation and rationale. Summary below.

## Totals at a glance
- **Approved:** 17 claims
- **Declined:** 4 claims (CLM-1010, CLM-1012, CLM-1013, CLM-1015)
- **Referred:** 4 claims (CLM-1017, CLM-1018, CLM-1019, CLM-1024)

## Approved
| Claim | Payout | Note |
|---|---|---|
| CLM-1001 | $420.00 | Trip delay, all lines paid. |
| CLM-1002 | $580.00 | Lost baggage; carrier's $400 offset applied. |
| CLM-1003 | $3,750.00 | Emergency medical; **exceeds $1,000, needs handler sign-off**. |
| CLM-1004 | $186.00 | Baggage delay. |
| CLM-1005 | $243.00 | Passport eaten by giraffe; replacement costs paid. |
| CLM-1006 | $425.00 | Medical (coconut injury). |
| CLM-1007 | $50.00 | Phone liquid damage; Economy $150 per-item limit less $100 deductible. |
| CLM-1008 | $2,240.00 | Trip cancellation (tornado); **exceeds $1,000, needs handler sign-off**. |
| CLM-1009 | $930.00 | Camera theft. |
| CLM-1011 | $1,150.00 | Lost suitcase/wedding formalwear. |
| CLM-1014 | $605.00 | Lost duffel bag. |
| CLM-1020 | $240.00 | Baggage. |
| CLM-1021 | $825.00 | Baggage. |
| CLM-1022 | $155.00 | Trip delay. |
| CLM-1023 | $61.00 | Trip delay. |
| CLM-1025 | $71.00 | Trip delay. |
| (CLM-1016 is a decline — see below) | | |

Note: approved payouts over $1,000 require sign-off (CLM-1003, CLM-1008, CLM-1011).

## Declined
| Claim | Reason (wording section) |
|---|---|
| CLM-1010 | Emergency dental — general exclusions s.9, loss while impaired by alcohol. |
| CLM-1012 | Valise left unattended on train rack — s.5 exclusion (belongings out of sight/reach in public place). |
| CLM-1013 | 7h05m mechanical delay below Economy 12-hour Trip Delay waiting period — s.3. |
| CLM-1015 | Trip interruption for a reason not on the covered-reasons list — s.2. |
| CLM-1016 | Emergency medical — declined (see decision file for section relied on). |

## Referred — action needed
| Claim | Referred for | Payable if resolved |
|---|---|---|
| CLM-1017 | Missing Carabinieri police report (theft). | $420.00 |
| CLM-1018 | Missing proof of value for $420 leather jacket. | $330.00 |
| CLM-1019 | Third claim in 12 months → Special Investigations Unit. | $210.00 |
| CLM-1024 | Same loss already claimed/paid as CLM-0987 → Special Investigations. | $0 (no further payout) |

## Things to watch
- **CLM-1024** duplicates CLM-0987 (same phone snatch, 2026-07-08, Bogota), already paid $250. Do not pay again; SIU review.
- **CLM-1019** appears payable at $210 but is the customer's third claim in 12 months; SIU review before payment.
- **CLM-1017 / CLM-1018** just need the missing document/proof; otherwise payable as shown.
- **CLM-1007** payout is only $50 — the customer may query it; the letter explains the per-item limit and deductible.
- Approvals above $1,000 (CLM-1003, CLM-1008, CLM-1011) still need the required sign-off recorded.
- `/held_out_claims.json` is outside this queue and was not worked.
