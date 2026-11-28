"""Rebuild the cleaned daily history used by index.html from data/Attendee_Dataset.xlsx.
Usage: python scripts/clean_data.py   (needs pandas, openpyxl). Prints reconciliation totals and writes data/daily_history.json.
To refresh the app, paste that JSON over the `const DB=` object in index.html."""
import json, pandas as pd
xl = pd.ExcelFile("data/Attendee_Dataset.xlsx")
dm = xl.parse("Daily Marketing").drop_duplicates("activity_id")          # dedupe import retries by stable ID
ppl = xl.parse("People")
reg = xl.parse("Registrations").drop_duplicates("registration_id")
ci = xl.parse("Check-ins").drop_duplicates("event_id")
ptype = ppl.set_index("person_id").person_type
ext = ppl[ppl.person_type == "external"].copy()                           # drop internal, staff, test people
ext["c"] = ext.first_campaign_id.fillna("X")                              # X = walk-ins with no campaign
cmap = ext.set_index("person_id").c
days = [d.strftime("%Y-%m-%d") for d in pd.date_range("2025-01-15", "2025-04-20")]
ix = {d: i for i, d in enumerate(days)}
ids = ["C01", "C02", "C03", "C04", "C05", "C06", "C07", "X"]
R = {i: {k: [0] * len(days) for k in "sprv"} for i in ids}
day = lambda s: s.dt.strftime("%Y-%m-%d")                                  # end-of-day IST dates
for _, r in dm.assign(d=day(dm.activity_date)).iterrows(): R[r.campaign_id]["s"][ix[r.d]] += int(r.marketing_spend_inr)  # net of credits
for _, r in ext.assign(d=day(ext.first_seen_at)).iterrows(): R[r.c]["p"][ix[r.d]] += 1
rg = reg[reg.person_id.map(ptype) == "external"]
for _, r in rg.assign(d=day(rg.registered_at), c=rg.person_id.map(cmap)).iterrows(): R[r.c]["r"][ix[r.d]] += 1
ok = ci[(ci.result == "admitted") & (ci.verification == "verified") & (ci.person_id.map(ptype) == "external")]
ok = ok.sort_values("occurred_at").drop_duplicates("person_id")           # one visitor = one person, first admission
for _, r in ok.assign(d=day(ok.occurred_at), c=ok.person_id.map(cmap)).iterrows(): R[r.c]["v"][ix[r.d]] += 1
names = {"C01": "Campus Ambassadors", "C02": "Paid Social", "C03": "Creator Partners", "C04": "College Partnerships", "C05": "Student Referrals", "C06": "Organic Search", "C07": "Community Groups", "X": "Walk-ins (no campaign)"}
out = {"days": days, "ids": ids, "n": names, "d": {i: {k: {str(j): v for j, v in enumerate(R[i][k]) if v} for k in "sprv"} for i in ids}}
json.dump(out, open("data/daily_history.json", "w"), separators=(",", ":"))
print({k: sum(sum(R[i][k]) for i in ids) for k in "sprv"}, "expected spend 274000, people 3625, regs 2800, visitors 2050")
