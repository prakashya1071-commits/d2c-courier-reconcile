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

MASTER HANDOFF v3 — D2C COURIER & COD RECONCILIATION B2B SAAS (DAY 6: JAN 1, 2027)

1. FOUNDER & COACHING STYLE:
- Solo founder: Akash (17, India, turning 18 in May 2027; starting from zero coding experience).
- Coaching rules: Direct, practical, zero fluff. When coding, follow "Explain -> Build Blind" (explain logic clearly, give exact step-by-step file/line guidance, never dump full copy-paste code walls unless fixing a syntax trap). Keep daily routine sustainable: 6–8 focused hours (10:30 AM – 6:30 PM), then shut laptop for an evening break/movie and sleep by 11:30 PM.

2. PRODUCT & VALUE PROPOSITION:
- Problem: Indian D2C brands (500–5,000+ orders/mo) lose 2–5% of shipping spend (₹15k–₹40k/mo) to courier 0.5kg weight-slab overcharges (Shiprocket/Delhivery) and missing/delayed COD remittances.
- Solution: Multi-tenant B2B web app that ingests messy Shopify/WooCommerce Orders CSV + Courier Billing CSV, normalizes headers, calculates exact ₹ weight-slab overcharges + missing COD, and exports a ready-to-upload `courier_disputes.xlsx` file.
- Go-To-Market: Productized Audit Service -> SaaS (Free 50-order audit -> Paid ₹2,999 one-time historical audit or ₹4,999–₹9,999/mo ongoing SaaS).

3. LIVE PRODUCTION INFRASTRUCTURE (100% DEPLOYED & RUNNING 24/7):
- Live Web App URL: `https://onrender.com`
- Login URL (monitored 24/7): `https://onrender.com`
- GitHub Repo: `prakashya1071-commits/d2c-courier-reconcile` (Root Directory on Render: `web_app`)
- Hosting: Render Free Tier (`gunicorn core.wsgi:application --workers 1 --threads 2 --timeout 120 --preload`)
- Uptime Monitor: UptimeRobot pinging `/accounts/login/` every 5 minutes (eliminates 15-min sleep & 502 cold starts).
- Persistent Database: Cloud PostgreSQL on Neon (`ap-southeast-1`) connected via `DATABASE_URL` env var on Render using `dj-database-url`.
- Key App Files & Features:
  - `web_app/reconcile/models.py`: `AuditRun` (`user` ForeignKey for tenant isolation, `created_at`, `total_orders`, `weight_discrepancies`, `missing_cod`, `weight_overcharge_rs`).
  - `web_app/reconcile/views.py`: `normalize_columns()` (maps Shopify/WooCommerce/Shiprocket/Delhivery aliases), `math.ceil(weight / 0.5)` extra slab calculation × `₹40/slab`, missing COD math, `openpyxl` `.xlsx` dispute download (`courier_disputes.xlsx`), `signup`, `download_sample_orders`, `download_sample_courier`.
  - `web_app/core/urls.py`: `admin/`, `""` (dashboard), `accounts/`, `signup/`, `sample-orders/`, `sample-courier/`.
  - `web_app/reconcile/templates/reconcile/dashboard.html`: Dark-mode Tailwind UI with CSV upload form, 1-click Sample Orders & Sample Courier CSV links, emerald bold `Total Recoverable Money`, and `Past Audit History`.

4. OUTREACH CHANNELS, SCRIPTS & LESSONS LEARNED (DAYS 4–5):
- Reached ~60+ Indian D2C brands so far across Gmail (`prakashya1071@gmail.com`), Instagram (`@akash.reconcile`), and LinkedIn.
- Critical Rules Learned:
  1. NEVER guess email addresses (causes `550 Address not found` bounces that hurt Gmail sender reputation). Only email verified addresses from Apollo.io / Hunter.io / Snov.io or explicitly printed non-bot emails (`hello@`, `founders@`, `@gmail.com`) on brand sites.
  2. SKIP `care@` / `support@` emails and blue-tick brand IG DMs (they trigger automated Freshdesk/ManyChat customer-support bots). When an IG bot returns a founder handle or WhatsApp number (e.g., `@er_jot_kharay` / Kharay Nutrition), message the founder directly.
  3. LinkedIn free tier caps personalized notes (`Add a note`), so ALWAYS click `Connect -> Send without a note` to Founders / Operations / Supply Chain / E-commerce Leads, then message them once accepted.
  4. Keep cold Email #1 plain text with ZERO links and ZERO attachments (send the live URL + dashboard screenshot only in Reply #2 after they respond).
- Winning Plain-English Email #1 Template:
  Subject: Quick question on [Brand Name] courier weight charges
  Body:
  Hey [First Name / Brand Name Team],
  Love what you're building with [Brand Name]—especially your [Product Name].
  Quick question: are you checking if Shiprocket/Delhivery is overcharging you on parcel weight or holding back COD payouts? Most Indian D2C brands lose ₹15k–₹40k every month just because couriers bill a higher weight than the actual product.
  I built a simple audit tool that checks your last week's orders against your courier bill and gives you the exact dispute sheet to claim that money back. Happy to run a free check on 50 of your past orders—want to try it?
  Best,
  Akash

5. IMMEDIATE NEXT STEPS FOR DAY 6 (WHEN AKASH WAKES UP):
1. Check Gmail, LinkedIn accepted connections, and IG Message Requests for replies (and message `@er_jot_kharay` / Kharay Nutrition directly).
2. Set up free Apollo.io / Hunter.io account to pull 40–50 verified green-checkmark Indian D2C founder/ops emails (zero bounces).
3. Run a sustainable 10:30 AM – 6:30 PM outreach sprint (35–40 verified emails + 15 blank LinkedIn founder connects + personal founder IG DMs), then close laptop at 7:00 PM for a movie/break.
