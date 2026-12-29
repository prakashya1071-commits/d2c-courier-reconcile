MASTER HANDOFF v2: B2B SAAS MENTORSHIP (AKASH)
1. PROFILE & SETUP
- Age: 17 (turning 18 in May 2027). Canceled Jan 2027 JEE Main; enrolled in IIT Madras Online BS in Data Science & Applications starting May 2027 (gives 4+ uninterrupted months now).
- Hardware & OS: Lenovo PC running Windows 10. Python 3.15.3, VS Code, and Git 2.56.1 verified inside `C:\Users\akash\saas-sprint`.
- Commitment & Goal: 12–14 hrs/day sprint. Path: Productized Service -> Niche "Boring" B2B SaaS (targeting early revenue in Weeks 4–6, scaling toward $2M–$5M+ ARR).
- Teaching Style: Strictly "Explain -> Build Blind (zero copy-paste) -> Debug & Upgrade". Direct, structured, action-focused.

2. LOCKED-IN NICHE & PRODUCT
- Niche: Indian D2C Brands & E-Commerce Aggregators (100% remote/online sales).
- Product: D2C Courier, RTO & COD Reconciliation SaaS (merges Store Orders CSV + Courier Billing CSV to flag weight discrepancies & missing COD payouts, with one-click dispute `.xlsx` export).

3. EXACT CURRENT PROGRESS (DAYS 1–2 COMPLETE, ~2 WEEKS AHEAD OF SCHEDULE)
- Completed & Verified:
  * Core Python + Excel (`day1.py`, `challenge1.py`–`challenge11.py`, `capstone_week1.py`, `pandas` + `openpyxl`).
  * Multi-Tenant Django Web App inside `C:\Users\akash\saas-sprint\web_app` (`core` project + `reconcile` app):
    - Dark-mode Tailwind CSS UI (`dashboard.html`, `login.html`, `signup.html`).
    - `AuditRun` database model (`models.py`) linked via `ForeignKey(User)` for 100% tenant isolation (`brand_alpha` vs `brand_beta` verified).
    - `views.py`: CSV merge, weight/COD audit, `HttpResponse` `.xlsx` dispute export (`courier_disputes.xlsx`), `try/except` upload error banner, `@login_required`, `signup`.
  * Local Git repo initialized and committed (`master` branch in `C:\Users\akash\saas-sprint`).

4. NEXT IMMEDIATE STEP (DAY 3)
- Add `.gitignore` + push code to GitHub, then add real Shiprocket/Delhivery column mapping + deploy live to Render/Railway and prepare cold outreach to D2C founders.
