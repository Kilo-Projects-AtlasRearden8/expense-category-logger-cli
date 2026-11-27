Problem: Resellers on eBay/Amazon and independent authors on KDP need to track business expenses by category (shipping, supplies, advertising, software) for tax prep, but existing bookkeeping software is expensive ($15-50/month), built for employees or accountants, and requires signing up and entering bank login credentials. Example: a KDP author who buys ISBNs, ads, and cover art throughout the year has no simple local tool to see their March 2027 total by category without creating an account and sharing financial data.

Who: Self-published authors, eBay/Amazon resellers, and solo small-business owners who want local-first, private expense tracking with no subscriptions and no account creation.

Today: They copy receipts into spreadsheets by hand or use general bookkeeping apps that cost monthly fees, demand bank connections, and include features they don't need. It hurts because spreadsheets break with bad formulas, monthly fees eat thin reselling margins, and sharing bank logins with a web app exposes financial data to breaches.

Alternatives: 1) Wave Accounting — free but cloud-only, requires account creation and bank/Plaid connection, and is overbuilt for a solo reseller; lacks simple category totals and CSV export without an account. 2) Microsoft Excel/Google Sheets — free and local-ish, but no automated monthly totals by category, no validation of categories, easy to break formulas, and no built-in CSV export workflow designed for expense logging.

Why this wins: A tiny Python CLI that stores expenses locally in JSON, computes monthly totals by category with no math errors, exports CSV for tax software, requires no account, no keys, no network, and costs nothing. It is purpose-built for resellers and authors who just need category totals and a CSV for their accountant.

VERDICT: BUILD
