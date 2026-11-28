# CampusFest 2025 Growth Center (RISA Growth APM, Challenge A: Attendee Growth)

**Author:** Rajarshe Bairagi · **City:** Bengaluru · **Challenge:** A (attendee growth)
**Live app:** https://campusfest-growth-center-gamma.vercel.app · **Repo:** https://github.com/Raj-B2003/campusfest-growth-center
**Strategy deck:** `Rajarshe_Bairagi_RISA_Assessment.pdf` (3 slides, uploaded separately)

## 1. What this is
A single-page analytics dashboard, campaign/task manager and embedded AI analyst built on the supplied *Attendee Dataset.xlsx* (CampusFest 2025, a synthetic two-day event, 12–13 Apr 2025). Method: **"Pay for visitors, not registrations."**

| Requirement | Where it lives |
|---|---|
| Measure performance | KPI cards vs goals, funnel, per-campaign table (spend, people, registrations, visitors, show-up, ₹/registration, ₹/visitor) |
| Diagnose | Scale / Change / Stop labels per campaign once attendance exists (from 12 Apr); data-trust panel |
| Support decisions | Budget reallocation simulator; analyst recommendations with Observed vs Inference labels |
| Manage execution | Tasks (owner, due date, done/delete), spend ledger, editable goals and budget |
| Changes update analytics | Ledger entries and goal/budget overrides recompute every KPI instantly |
| As-of snapshots | Slider for any end-of-day (IST) date from 15 Jan to 20 Apr 2025; nothing after the date is counted |
| Embedded AI analyst | Gemini function-calling over the live in-page data (see §6) |

## 2. Data source and cleaning rules (all [Sourced])
Source: `data/Attendee_Dataset.xlsx` (unmodified original, kept for testing). Rebuild the cleaned history with `python scripts/clean_data.py`.

1. **Deduplicate exact import retries by stable ID:** 2 Daily Marketing, 4 Registration History, 20 Check-ins (26 rows).
2. **External people only:** exclude 60 non-external (40 internal, 10 staff, 10 test). 3,685 people → 3,625 external.
3. **Visitor = distinct external person with at least one admitted AND verified check-in.** 50 denied and 30 unverified check-ins are excluded. 3,250 valid admissions → **2,050 unique visitors** (Day 1: 1,430; Day 2: 1,345; both days: 725).
4. **Spend = net INR** (debits less credits on posting date): ₹2,74,000, including 4 credits totalling −₹6,500.
5. **Attribution = first touch** (`first_campaign_id`). 125 visitors have no campaign (walk-ins). This is observational, not causal.
6. **As-of dates** are end of day Asia/Kolkata. People count from `first_seen_at`, registrations from `registered_at`, visitors from first admitted check-in, spend from `activity_date`. Targets switch from the launch plan to the revised plan on 15 Mar 2025.
7. Reach, impressions and sessions are anonymous counts and are **not** summed into people.

Reconciliation (reproduced by the script): spend 274,000 · people 3,625 · registrants 2,800 · visitors 2,050.

## 3. 2025 baseline [Sourced]
Goals in force (revised plan): 3,600 identified people, 3,200 registrations, 2,200 visitors, ₹3.0L budget. Actuals: 3,625 (met), 2,800 (87.5%), 2,050 (93.2%), ₹2.74L spent.

| Campaign | Spend ₹ | Visitors | Show-up (visitors ÷ registrants) | ₹ per visitor |
|---|---|---|---|---|
| Campus Ambassadors | 42,000 | 390 | 75.0% | 107.7 |
| Paid Social | 93,000 | 340 | 50.0% | 273.5 |
| Creator Partners | 59,000 | 175 | 50.0% | 337.1 |
| College Partnerships | 31,000 | 385 | 85.6% | 80.5 |
| Student Referrals | 19,000 | 275 | 78.6% | 69.1 |
| Organic Search | 14,000 | 195 | 78.0% | 71.8 |
| Community Groups | 16,000 | 165 | 82.5% | 97.0 |
| Walk-ins (no campaign) | 0 | 125 | – | – |

Blended: ₹2,74,000 ÷ 2,050 = **₹133.7 per visitor**. Paid Social + Creators took ₹1,52,000 (55.5% of spend) for 515 visitors at 50% show-up.

**Checked and rejected as levers (correlational):** email opens vs not 68.9% vs 68.7% show-up; registration lead time shows no consistent effect inside a channel (Paid Social about 50% for early and late registrants; define your cutoff when citing); brochure and question gaps shrink inside channels. Show-up behaves like a property of the acquisition channel.

## 4. Targets, funnel and calculations
**Plan:** keep ₹3.0L, cut Paid Social + Creators from ₹1,52,000 to a ₹25,000 retargeting floor, redeploy to five bets.

**Budget:** freed ₹1,27,000 + 2025 headroom ₹26,000 (₹3,00,000 − ₹2,74,000) = **₹1,53,000** for bets (65k + 35k + 30k + 13k + 10k). Retained: other channels ₹1,22,000 + floor ₹25,000 = ₹1,47,000. Total ₹3,00,000.

**Visitors lost from the cut [Calculated]:** 515 visitors ÷ ₹1,52,000 = ₹295.1 per visitor; ₹1,27,000 ÷ 295.1 ≈ **−430**.

| Bet (ranked) | Spend | Base | Stretch | I / C / E (1–10, my judgment) | ICE avg |
|---|---|---|---|---|---|
| 1. Rebalance by cost per visitor | ₹65k | +650 | +800 | 9 / 8 / 8 | 8.3 |
| 2. Attendance-gated referrals (₹100 voucher when the friend scans in) | ₹35k | +350 | +500 | 7 / 6 / 7 | 6.7 |
| 3. College club 5-pack bundles | ₹30k | +300 | +450 | 7 / 6 / 6 | 6.3 |
| 4. On-day walk-in QR | ₹13k | +115 | +200 | 4 / 6 / 8 | 6.0 |
| 5. Reminder ladder, 20% holdout | ₹10k | +0 | +150 | 5 / 3 / 8 | 5.3 |
| **Gross** | ₹1.53L | **+1,415** | **+2,100** | | |

Gains are **[Assumed]** at about ₹100 marginal cost per visitor (2025 observed average ₹69–108 in the retained channels).

- **Base:** 2,050 + 1,415 − 430 = **3,035 visitors** (₹3,00,000 ÷ 3,035 = ₹98.8 per visitor).
- **Stretch:** 2,050 + 2,100 − 430 = 3,720, **capped at about 3,600** by assumed capacity: 2,500 per day ÷ 69.8% Day-1 share (1,430 ÷ 2,050) = 3,584. ₹3,00,000 ÷ 3,600 = ₹83.3.
- Bet 5 is banked at 0 in base because 2025 data shows no email lift; it is a test.

**Required funnel [Derived, show-up assumed]:**

| | 2025 actual | Base | Stretch |
|---|---|---|---|
| Visitors | 2,050 | 3,035 | 3,600 |
| Walk-ins | 125 | 240 | 325 |
| Registered visitors | 1,925 | 2,795 | 3,275 |
| Show-up of registrants | 68.8% | 78% [Assumed] | 80% [Assumed] |
| Registrants needed | 2,800 | ≈3,583 | ≈4,094 |
| Identified people at 77.2% registration rate | 3,625 | ≈4,640 | ≈5,300 |

The plan therefore needs about **+28% (base) and +46% (stretch)** more identified people than 2025, not only a channel swap. This is the main risk and is monitored by the Day-30 gate.

**Sensitivities:** at ₹150 marginal cost per visitor, gross base falls to ≈943 and base visitors to ≈2,563. A 15% overlap haircut on gross (referrals and rebalancing both lean on Student Referrals) gives ≈1,203 and ≈2,823.

## 5. Experimentation rules (also in the app's labels)
- **Scale** a campaign if show-up ≥ 75% and ₹/visitor ≤ ₹100. **Stop** if show-up < 60% or ₹/visitor > ₹140. Otherwise **Change**.
- **Kill switch (Day 30 and Day 21):** if blended projected cost per visitor exceeds ₹125, or confirmed registrations trail the plan by more than 20% at Day 21, freeze underperforming spend and shift unspent budget to attendance-gated referrals.
- **Reminder test:** 20% control (about 560 registrants) can detect roughly +5 points of show-up, not much less. Scale at ≥ +5 pp, stop below +2 pp or opt-outs above 5%.
- **Prioritization framework:** ICE (scores above) plus an overlap check and an evidence filter (bets without 2025 evidence are tests, not banked gains).

## 6. AI analyst design
The browser holds the cleaned data and exposes tools: `get_campaign_metrics(as_of)`, `get_targets_and_actuals(as_of)`, `simulate_reallocation`, `list_tasks`, `propose_task`. Gemini (through `/api/chat`, which keeps the API key on the server) decides which tool to call; **all arithmetic is done in code on live data**, including the user's ledger entries and overrides. The prompt requires: answers only from tool results, Observed vs Inference labels, no causal claims, a plain "the data cannot answer" for unsupported questions (unique reach from summed impressions, bank receipts, dates outside 15 Jan–20 Apr 2025, attendance before 12 Apr, other events), and tasks only as drafts that need a **Confirm** click.

Suggested tests: "Which campaign has the lowest cost per visitor on 20 Apr?"; change the ledger, then re-ask; "What was show-up on 1 April?" (should say no attendance yet); "Did Paid Social cause lower attendance?" (should refuse causality); "How much cash was received?" (not in data); "Create a task to cut Paid Social" (shows a draft, saves only on confirm).

## 7. Setup
```bash
git clone https://github.com/Raj-B2003/campusfest-growth-center.git && cd campusfest-growth-center
python -m http.server 8000          # dashboard only (chat needs the API route)
```
**Deploy on Vercel (recommended):** import the repo, set environment variable `GEMINI_API_KEY` (optional `GEMINI_MODEL`, default `gemini-2.5-flash`; change it if your key supports a different model), deploy. For local chat use `vercel dev` with the same variable. Never commit the key.
Rebuild data: `pip install pandas openpyxl && python scripts/clean_data.py`, then paste `data/daily_history.json` over `const DB=` in `index.html`.

## 8. Persistence
Tasks, ledger entries and goal overrides are saved in the browser's `localStorage`, so they survive reloads on the same browser but are not shared between users. Clearing them (delete entries, "Use dataset") returns to the original data; the unmodified Excel file is in `data/`.

## 9. Tools used, reuse and verification
- **AI assistance:** Claude (analysis, data exploration, drafting of code and text) and the Gemini API (runtime analyst). **Python/pandas** for cleaning, plain HTML/JS front end, **Vercel** for hosting. No templates or external libraries.
- **Verified:** cleaned totals reproduce 3,625 / 2,800 / 2,050 / ₹2,74,000 via `scripts/clean_data.py`; as-of and ledger logic checked by running the page's compute function against the data; the JavaScript and API files pass syntax checks.
- **Reused/modified:** none beyond the supplied dataset.

## 10. Known limitations
- Synthetic data; first-touch attribution only, so cuts to Paid Social may understate assisted value. An alternative (e.g. registration-campaign) definition should be tested before acting.
- Forward gains are assumptions (about ₹100 marginal cost per visitor, no diminishing returns beyond the kill switch); the venue capacity of 2,500 per day is an assumption (no capacity data supplied).
- Required top-of-funnel growth (+28% to +46%) is not proven achievable.
- Registration status history (cancelled, waitlisted) is not shown in the app; registrations count anyone who ever registered.
- Persistence is per browser; the chatbot needs the deployed API route and a valid Gemini key, and its answers should be spot-checked.
- Show-up is visitors first-touched by a campaign ÷ registrants first-touched by it, so it can differ slightly from a registration-level measure.
