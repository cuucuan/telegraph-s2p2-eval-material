# Evidence

Contributor wallet: `0x1F010adeD49AaDbFCf5D9D86337BC609518073cA`
Network: Ethereum Sepolia testnet (chain 11155111)

Total rows on node: 561  
Status totals: {'rejected': 63, 'quarantine': 389, 'admitted': 109}

| Intent | Admitted | Quarantine | Rejected |
|---|---|---|---|
| CODE_REVIEW_GENERAL | 23 | 38 | 3 |
| CONTENT_MODERATION_GENERAL | 11 | 41 | 12 |
| CONTRACT_OBLIGATION_AUDIT_GENERAL | 16 | 33 | 5 |
| CUSTOMER_TICKET_RESOLUTION_GENERAL | 2 | 3 | 7 |
| DOCUMENT_AUTHENTICITY_GENERAL | 1 | 14 | 0 |
| ENTITY_EXTRACTION_GENERAL | 3 | 37 | 0 |
| FRAUD_RISK_GENERAL | 10 | 31 | 3 |
| INVOICE_LEDGER_RECONCILE_GENERAL | 1 | 49 | 0 |
| LLM_OUTPUT_EVALUATION_GENERAL | 12 | 28 | 0 |
| MEDIA_FORENSIC_VERIFY_GENERAL | 0 | 4 | 0 |
| PACKAGE_STATUS_GENERAL | 0 | 18 | 2 |
| REGRESSION_VERIFY_GENERAL | 2 | 17 | 1 |
| SECURITY_REVIEW_GENERAL | 20 | 30 | 0 |
| SMART_CONTRACT_AUDIT_GENERAL | 5 | 32 | 13 |
| SOCIAL_BOT_DETECTION_GENERAL | 2 | 2 | 0 |
| TEXT_SUMMARIZATION_GENERAL | 1 | 12 | 17 |

Source: `GET /api/evalpool/submissions/mine?submitter=<wallet>&limit=2000` on the public testnet node, 25 Dec 2026.
Quarantine rows are awaiting the node's material check / review; admitted rows passed every check.
Row content is not published (evaluation-material confidentiality); row hashes for admitted rows are in inventory.json.
