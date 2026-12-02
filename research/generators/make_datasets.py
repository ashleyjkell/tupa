"""Writes spec/datasets.json for Tupa Healthcare (fictional).

Run: python research/generators/make_datasets.py
Tables whose coherence depends on simulation (sites, care-home stays, QAVs, clinic activity) are computed here with a
seeded RNG and written as `data`; the rest use the builder's column generators so rows link by foreign key.
"""
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "spec" / "datasets.json"
AS_OF = date(2026, 11, 30)
R = random.Random(2026)


def iso(d):
    return d.isoformat() if d else None


def col(name, gen, **kw):
    return {"name": name, "gen": gen, **kw}


def ex(name, expr, **kw):
    return {"name": name, "gen": "expr", "expr": expr, **kw}


# Monday-shift for a datetime expression `x`
WEEKDAY = "(lambda x: x + timedelta(days=(7 - x.weekday()) if x.weekday() >= 5 else 0))"
# add n working days to datetime s
WD = "(lambda s, n: s + timedelta(days=(n//5)*7 + n%5 + (2 if s.weekday() + n%5 >= 5 else 0)))"
EMAIL_DOMAINS = "['kitemail.co.uk', 'harbournet.co.uk', 'willowmail.co.uk', 'brightpost.co.uk']"

FIRST_F = ["Margaret", "Joan", "Dorothy", "Patricia", "Barbara", "Elizabeth", "Jean", "Sheila", "Brenda", "Irene", "Maureen",
           "Pauline", "Eileen", "Sylvia", "Doreen", "Valerie", "Hazel", "Audrey", "Kathleen", "Rita", "Shirley", "June"]
FIRST_M = ["John", "David", "Michael", "Peter", "Brian", "Kenneth", "Roy", "Dennis", "Ronald", "Derek", "Alan", "Keith",
           "Raymond", "Gordon", "Arthur", "Frank", "Stanley", "Terence", "Bernard", "Colin", "Leonard", "Eric"]
LAST = ["Smith", "Jones", "Taylor", "Brown", "Williams", "Wilson", "Johnson", "Davies", "Robinson", "Wright", "Thompson",
        "Evans", "Walker", "White", "Roberts", "Green", "Hall", "Wood", "Jackson", "Clarke", "Patel", "Khan", "Lewis", "Hughes",
        "Edwards", "Turner", "Harris", "Cooper", "Hill", "Ward", "Morris", "Moore", "Clark", "Lee", "King", "Baker", "Harrison",
        "Morgan", "Allen", "James", "Scott", "Phillips", "Watson", "Davis", "Parker", "Price", "Bennett", "Young", "Griffiths",
        "Mitchell", "Kelly", "Cook", "Carter", "Richardson", "Bailey", "Collins", "Bell", "Shaw", "Murphy", "Miller", "Cox",
        "Richards", "Khan", "Marshall", "Anderson", "Simpson", "Ellis", "Adams", "Singh", "Begum", "Wilkinson", "Foster",
        "Chapman", "Powell", "Webb", "Rogers", "Gray", "Mason", "Ali", "Hunt", "Hussain", "Campbell", "Matthews", "Owen",
        "Palmer", "Holmes", "Mills", "Barnes", "Knight", "Lloyd", "Butler", "Russell", "Barker", "Fisher", "Stevens", "Jenkins"]
STAFF_FIRST = ["Sophie", "Amelia", "Chloe", "Rachel", "Hannah", "Laura", "Emma", "Olivia", "Priya", "Aisha", "Joanne", "Nicola",
               "Kerry", "Donna", "Tom", "James", "Daniel", "Matthew", "Chris", "Ryan", "Adam", "Mohammed", "Ravi", "Femi", "Joseph"]

def staff_name():
    return f"{R.choice(STAFF_FIRST)} {R.choice(LAST)}"


# ------------------------------------------------------------------------------------------------ sites
CARE_HOMES = [
    # id, name, town, region, postcode, beds, care_type, cqc, cqc_date, manager, opened, occ_start, occ_end
    ("CH01", "Hazelbrook House", "Bath", "South West", "BA2 5RT", 64, "Nursing & dementia", "Good", "2025-03-18", "Grace Adebayo", 1994, 0.90, 0.94),
    ("CH02", "The Larches", "Cheltenham", "South West", "GL52 6HN", 48, "Residential", "Good", "2024-11-05", None, 1989, 0.92, 0.96),
    ("CH03", "Ashcombe Lodge", "Exeter", "South West", "EX2 8QD", 58, "Nursing", "Requires improvement", "2026-06-11", None, 1998, 0.90, 0.76),
    ("CH04", "Willowmere Court", "Taunton", "South West", "TA1 4LW", 52, "Dementia nursing", "Good", "2025-07-22", None, 2003, 0.88, 0.92),
    ("CH05", "Kingfisher View", "Reading", "South East", "RG4 7BS", 70, "Nursing", "Good", "2024-09-17", None, 2008, 0.91, 0.95),
    ("CH06", "Oakhurst Grange", "Guildford", "South East", "GU1 2PL", 54, "Residential & dementia", "Good", "2025-10-01", None, 1996, 0.89, 0.93),
    ("CH07", "Rowan Bank", "Harrogate", "Yorkshire & Humber", "HG2 0QE", 60, "Nursing", "Outstanding", "2025-02-12", None, 2001, 0.95, 0.97),
    ("CH08", "Meadowsweet House", "York", "Yorkshire & Humber", "YO24 3BW", 46, "Residential", "Good", "2025-05-28", None, 1992, 0.90, 0.93),
    ("CH09", "Elmstead Park", "Chester", "North West", "CH2 1LQ", 66, "Nursing", "Good", "2024-12-10", None, 2005, 0.88, 0.91),
    ("CH10", "Heatherfield", "Stockport", "North West", "SK4 3EA", 50, "Dementia nursing", "Requires improvement", "2025-01-29", None, 2010, 0.80, 0.90),
    ("CH11", "Thornleigh Hall", "Leicester", "East Midlands", "LE2 3FG", 72, "Nursing", "Good", "2025-09-09", None, 1999, 0.90, 0.94),
    ("CH12", "Brookvale House", "Norwich", "East of England", "NR4 6TY", 44, "Residential", "Good", "2024-08-20", None, 1987, 0.86, 0.90),
    ("CH13", "Saltmarsh House", "Southport", "North West", "PR8 2JU", 56, "Nursing", "Good", "2025-11-13", None, 2004, 0.87, 0.91),
    ("CH14", "Linden Court", "Solihull", "West Midlands", "B91 3RN", 62, "Nursing & dementia", "Good", "2026-02-24", None, 2012, 0.89, 0.93),
]
CLINICS = [
    # id, name, town, region, postcode, type, opened, manager
    ("CL01", "Tupa Health Clinic London City", "London", "London", "EC2V 7AN", "Health clinic", 2012, None),
    ("CL02", "Tupa Health Clinic Canary Wharf", "London", "London", "E14 5AB", "Health clinic", 2015, None),
    ("CL03", "Tupa Health Clinic Manchester", "Manchester", "North West", "M2 4WU", "Health clinic", 2012, "Natalie Ford"),
    ("CL04", "Tupa Health Clinic Birmingham", "Birmingham", "West Midlands", "B3 2BJ", "Health clinic", 2014, None),
    ("CL05", "Tupa Health Clinic Leeds", "Leeds", "Yorkshire & Humber", "LS1 5AB", "Health clinic", 2013, None),
    ("CL06", "Tupa Health Clinic Bristol", "Bristol", "South West", "BS1 4ST", "Health clinic", 2013, None),
    ("CL07", "Tupa Health Clinic Glasgow", "Glasgow", "Scotland", "G2 1QX", "Health clinic", 2017, None),
    ("CL08", "Tupa Health Clinic Edinburgh", "Edinburgh", "Scotland", "EH2 4AD", "Health clinic", 2016, None),
    ("CL09", "Tupa Health Clinic Cardiff", "Cardiff", "Wales", "CF10 1EP", "Health clinic", 2018, None),
    ("CL10", "Tupa Health Clinic Reading", "Reading", "South East", "RG1 1LZ", "Health clinic", 2019, None),
    ("CL11", "Tupa Health Clinic Newcastle", "Newcastle upon Tyne", "North East", "NE1 6EE", "Health clinic", 2020, None),
    ("DX01", "Tupa Diagnostic Centre Manchester", "Manchester", "North West", "M3 3EB", "Diagnostic centre", 2023, "Natalie Ford"),
]
DENTAL_TOWNS = [
    ("Harrogate", "Yorkshire & Humber", "HG1"), ("York", "Yorkshire & Humber", "YO1"), ("Leeds Headingley", "Yorkshire & Humber", "LS6"),
    ("Sheffield", "Yorkshire & Humber", "S10"), ("Doncaster", "Yorkshire & Humber", "DN1"), ("Hull", "Yorkshire & Humber", "HU5"),
    ("Lincoln", "East Midlands", "LN2"), ("Nottingham", "East Midlands", "NG7"), ("Derby", "East Midlands", "DE22"),
    ("Leicester", "East Midlands", "LE1"), ("Northampton", "East Midlands", "NN1"), ("Milton Keynes", "South East", "MK9"),
    ("Bedford", "East of England", "MK40"), ("Cambridge", "East of England", "CB1"), ("Norwich", "East of England", "NR2"),
    ("Ipswich", "East of England", "IP1"), ("Colchester", "East of England", "CO1"), ("Chelmsford", "East of England", "CM1"),
    ("Maidstone", "South East", "ME14"), ("Canterbury", "South East", "CT1"), ("Brighton", "South East", "BN1"),
    ("Guildford", "South East", "GU1"), ("Reading", "South East", "RG1"), ("Oxford", "South East", "OX4"),
    ("Swindon", "South West", "SN1"), ("Bath", "South West", "BA1"), ("Bristol Clifton", "South West", "BS8"),
    ("Gloucester", "South West", "GL1"), ("Cheltenham", "South West", "GL50"), ("Exeter", "South West", "EX4"),
    ("Plymouth", "South West", "PL4"), ("Truro", "South West", "TR1"), ("Taunton", "South West", "TA1"),
    ("Bournemouth", "South West", "BH1"), ("Southampton", "South East", "SO15"), ("Cardiff", "Wales", "CF24"),
    ("Swansea", "Wales", "SA1"), ("Chester", "North West", "CH1"), ("Liverpool", "North West", "L1"),
    ("Manchester Didsbury", "North West", "M20"), ("Preston", "North West", "PR1"), ("Lancaster", "North West", "LA1"),
    ("Newcastle Jesmond", "North East", "NE2"), ("Durham", "North East", "DH1"),
]
assert len(DENTAL_TOWNS) == 44


def pc(prefix):
    return f"{prefix} {R.randint(1, 9)}{R.choice('ABDEFGHJLNPQRSTUWXY')}{R.choice('ABDEFGHJLNPQRSTUWXY')}"


SITE_COLS = ["site_id", "site_name", "business", "town", "region", "postcode", "opened_year", "manager", "regulator",
             "beds", "care_type", "current_residents", "surgeries", "nhs_contract", "nhs_udas_contracted", "cqc_rating",
             "cqc_last_inspected", "headcount", "vacancies_fte", "agency_use"]
sites = [
    ["OFF01", "Tupa House (group HQ)", "Office", "Bristol", "South West", "BS1 6NB", 1998, "Helena Marsh", None,
     None, None, None, None, None, None, None, None, 420, 9.0, None],
    ["OFF02", "Leeds operations centre", "Office", "Leeds", "Yorkshire & Humber", "LS1 4BN", 2004, "Andrew Kirkby", None,
     None, None, None, None, None, None, None, None, 520, 14.5, None],
    ["OFF03", "London office", "Office", "London", "London", "EC4A 3BB", 2011, "James Whitfield", None,
     None, None, None, None, None, None, None, None, 95, 3.0, None],
]
CARE_OCC = {}
for (sid, name, town, region, post, beds, ctype, cqc, cqcd, mgr, opened, o1, o2) in CARE_HOMES:
    CARE_OCC[sid] = (beds, o1, o2)
    sites.append([sid, name, "Care home", town, region, post, opened, mgr or staff_name(), "CQC", beds, ctype, None, None, None, None,
                  cqc, cqcd, int(beds * 1.45 + R.randint(-6, 8)), round(R.uniform(1, 6) + (5 if sid == "CH03" else 0), 1),
                  "High" if sid in ("CH03", "CH10") else R.choice(["Low", "Low", "Medium"])])
for (sid, name, town, region, post, typ, opened, mgr) in CLINICS:
    reg = {"Scotland": "Healthcare Improvement Scotland", "Wales": "Healthcare Inspectorate Wales"}.get(region, "CQC")
    sites.append([sid, name, typ, town, region, post, opened, mgr or staff_name(), reg, None, None, None, None, None, None,
                  "Good" if reg == "CQC" else None, iso(date(2023, 1, 1) + timedelta(days=R.randint(0, 900))) if reg == "CQC" else None,
                  R.randint(22, 38) if typ == "Health clinic" else 46, round(R.uniform(0, 3), 1) + (1.0 if sid == "DX01" else 0), None])
for n, (town, region, pfx) in enumerate(DENTAL_TOWNS, 1):
    sid = f"DC{n:02d}"
    surg = R.choice([3, 4, 4, 5, 5, 6, 6, 7, 8, 10])
    nhs = R.choices(["Private only", "Mixed NHS & private", "Mainly NHS"], [34, 46, 20])[0]
    if town == "Harrogate":
        surg, nhs = 6, "Mixed NHS & private"
    udas = None if nhs == "Private only" else int(surg * (2600 if nhs == "Mainly NHS" else 1400) * R.uniform(0.85, 1.1))
    reg = "Healthcare Inspectorate Wales" if region == "Wales" else "CQC"
    sites.append([sid, f"Tupa Dental {town}", "Dental centre", town.split(" ")[0] if town not in ("Milton Keynes",) else town,
                  region, pc(pfx), R.choice([1998, 2003, 2008, 2011, 2014, 2016, 2017, 2019, 2021]),
                  "Gemma Watts" if town == "Harrogate" else staff_name(), reg, None, None, None, surg, nhs, udas,
                  "Good" if reg == "CQC" else None,
                  iso(date(2022, 6, 1) + timedelta(days=R.randint(0, 1200))) if reg == "CQC" else None,
                  surg * 3 + R.randint(2, 6), round(R.choice([0, 0, 0.5, 1, 1, 1.5, 2]) + (1 if nhs == "Mainly NHS" else 0), 1), None])

# ------------------------------------------------------------------------------------------------ care-home stays (simulated)
SIM_START, WIN_START = date(2024, 3, 1), date(2024, 12, 1)
CARE_TYPES = {"Nursing & dementia": (["Nursing", "Dementia nursing"], [55, 45]), "Residential": (["Residential"], [1]),
              "Nursing": (["Nursing"], [1]), "Dementia nursing": (["Dementia nursing"], [1]),
              "Residential & dementia": (["Residential", "Residential dementia"], [50, 50])}
FEE = {"Residential": (1080, 1380), "Residential dementia": (1220, 1500), "Nursing": (1420, 1780), "Dementia nursing": (1520, 1920)}
REGION_UP = {"South East": 1.10, "South West": 1.02, "London": 1.2}


def occ_target(sid, day):
    beds, o1, o2 = CARE_OCC[sid]
    f = min(1, max(0, (day - SIM_START).days / (AS_OF - SIM_START).days))
    if sid == "CH03":  # Ashcombe: steady, then falls after the June 2026 CQC report
        o = o1 if day < date(2026, 6, 15) else o1 - (o1 - o2) * min(1, (day - date(2026, 6, 15)).days / 120)
    else:
        o = o1 + (o2 - o1) * f
    return o


stays, ref = [], 10001
for (sid, name, town, region, post, beds, ctype, *_rest) in CARE_HOMES:
    types, w = CARE_TYPES[ctype]
    current = []

    def new_stay(adm, respite=False):
        global ref
        ct = R.choices(types, w)[0]
        sex = R.choices(["F", "M"], [68, 32])[0]
        first = R.choice(FIRST_F if sex == "F" else FIRST_M)
        last = R.choice(LAST)
        funding = "Respite (self-funded)" if respite else R.choices(
            ["Self-funded", "Local authority", "Local authority + top-up", "NHS Continuing Healthcare"], [50, 28, 12, 10])[0]
        lo, hi = FEE["Residential" if ct == "Residential" else ct]
        up = REGION_UP.get(region, 1.0)
        fee = R.uniform(lo, hi) * up
        if funding.startswith("Local authority"):
            fee = R.uniform(820, 1040) * (1.25 if "Nursing" in ct or "nursing" in ct else 1.0)
        s = {"resident_ref": f"R{ref}", "site_id": sid, "site_name": name, "initials": f"{first[0]}{last[0]}", "sex": sex,
             "age_on_admission": max(62, min(101, int(R.gauss(85, 7)))), "care_type": ct, "funding": funding,
             "weekly_fee_gbp": round(fee, 2), "fnc_eligible": ("ursing" in ct) and funding != "NHS Continuing Healthcare",
             "admission_date": adm, "leave_date": None, "leave_reason": None,
             "dols_status": (R.choices(["Authorised", "Applied - awaiting assessment", "Expired - renewal applied"], [62, 30, 8])[0]
                             if "ementia" in ct else ("Not required" if R.random() < 0.85 else "Applied - awaiting assessment")),
             "falls_risk": R.choices(["High", "Medium", "Low"], [38, 40, 22])[0], "_respite": respite}
        ref += 1
        return s

    occ0 = round(beds * occ_target(sid, SIM_START))
    for _ in range(occ0):
        current.append(new_stay(SIM_START - timedelta(days=int(R.expovariate(1 / 520)) + 1)))
    day = SIM_START
    while day <= AS_OF:
        for s in list(current):
            hazard = 1 / 14 if s["_respite"] else (1 / 520 if "ursing" in s["care_type"] else 1 / 760)
            if sid == "CH03" and date(2026, 6, 15) <= day:
                hazard *= 1.6  # more moves out after the CQC rating
            if R.random() < hazard and day > s["admission_date"]:
                s["leave_date"] = day
                s["leave_reason"] = ("Respite stay ended" if s["_respite"] else
                                     R.choices(["Died", "Moved to another care provider", "Hospital admission - did not return", "Returned home"], [72, 12, 11, 5])[0])
                current.remove(s)
                stays.append(s)
        target = round(beds * occ_target(sid, day))
        if len(current) < target and R.random() < 0.45:
            current.append(new_stay(day, respite=R.random() < 0.06))
        day += timedelta(days=1)
    stays.extend(current)

RES_COLS = ["resident_ref", "site_id", "site_name", "initials", "sex", "age_on_admission", "care_type", "funding",
            "weekly_fee_gbp", "fnc_eligible", "admission_date", "leave_date", "leave_reason", "status", "dols_status",
            "falls_risk", "last_care_plan_review"]
res_rows = []
for s in sorted(stays, key=lambda s: (s["admission_date"], s["resident_ref"])):
    if s["leave_date"] and s["leave_date"] < WIN_START:
        continue
    cur = s["leave_date"] is None
    review = None
    if cur:
        lag = R.randint(0, 30) if R.random() < 0.86 else R.randint(32, 75)  # ~14% overdue (> 31 days)
        if s["site_id"] == "CH03" and R.random() < 0.35:
            lag = R.randint(35, 90)
        review = AS_OF - timedelta(days=min(lag, (AS_OF - s["admission_date"]).days))
    status = "Current" if cur else ("Died" if s["leave_reason"] == "Died" else "Left")
    res_rows.append([s["resident_ref"], s["site_id"], s["site_name"], s["initials"], s["sex"], s["age_on_admission"],
                     s["care_type"], s["funding"], s["weekly_fee_gbp"], s["fnc_eligible"], iso(s["admission_date"]),
                     iso(s["leave_date"]), s["leave_reason"], status, s["dols_status"] if cur else None, s["falls_risk"], iso(review)])
current_by_site = {}
for r in res_rows:
    if r[13] == "Current":
        current_by_site[r[1]] = current_by_site.get(r[1], 0) + 1
for srow in sites:
    if srow[2] == "Care home":
        srow[11] = current_by_site.get(srow[0], 0)


def occupied_on(sid, d):
    n = 0
    for s in stays:
        if s["site_id"] == sid and s["admission_date"] <= d and (s["leave_date"] is None or s["leave_date"] > d):
            n += 1
    return n


# ------------------------------------------------------------------------------------------------ Quality Assurance Visits
BASE_Q = {"CH01": 84, "CH02": 86, "CH03": 76, "CH04": 82, "CH05": 85, "CH06": 83, "CH07": 93, "CH08": 84, "CH09": 81,
          "CH10": 68, "CH11": 82, "CH12": 85, "CH13": 80, "CH14": 83}
KQ = ["safe", "effective", "caring", "responsive", "well_led"]
FINDINGS = {
    "Outstanding": ["Exceptional person-centred activities programme led by residents' interests",
                    "Very low falls rate with strong post-falls learning", "Families describe staff as 'like family'; strong end-of-life care"],
    "Good": ["Care plans personalised and reviewed on time in most files", "Medicines well managed; minor eMAR recording gaps",
             "Good mealtime experience; hydration charts mostly complete", "Stable staff team with low agency use",
             "Activities programme valued by residents; limited for people cared for in bed"],
    "Requires improvement": ["Care plan reviews overdue for several residents", "Repositioning charts incomplete for residents at risk of pressure damage",
                             "High agency use at night; agency induction records missing", "Falls post-incident checks not consistently recorded",
                             "Audits completed but actions not followed through by the home's leadership", "PRN (as required) medicine protocols missing for some residents"],
    "Inadequate": ["Unsafe medicines storage and missed time-critical medicines", "Safeguarding concerns not referred promptly"],
}
qav_cols = ["visit_id", "site_id", "site_name", "visit_date", "inspector", "visit_type"] + [f"{k}_rating" for k in KQ] + [
    "overall_rating", "score_pct", "occupancy_pct", "agency_hours_pct", "falls_90d", "pressure_ulcers_acquired_90d",
    "medication_errors_90d", "safeguarding_referrals_90d", "complaints_90d", "care_plans_in_date_pct", "training_compliance_pct",
    "actions_raised", "actions_open", "key_finding", "next_visit_due"]
qav_rows = []


def rating(score):
    return "Outstanding" if score >= 92 else "Good" if score >= 78 else "Requires improvement" if score >= 60 else "Inadequate"


for (sid, name, town, region, post, beds, *_r) in CARE_HOMES:
    d = date(2024, 12, 2) + timedelta(days=int(sid[2:]) * 5)
    n = 1
    while d <= AS_OF - timedelta(days=3):
        d0 = d + timedelta(days=R.randint(-6, 6))
        if d0.month == 12 and d0.day >= 22:
            d0 = date(d0.year + 1, 1, 6)
        d0 += timedelta(days=(7 - d0.weekday()) if d0.weekday() >= 5 else 0)
        base = BASE_Q[sid]
        if sid == "CH03":
            base = 78 - max(0, (d0 - date(2025, 6, 1)).days) / 30 * 1.2 + (6 if d0 > date(2026, 9, 1) else 0)
        if sid == "CH10":
            base = 66 + max(0, (d0 - date(2025, 3, 1)).days) / 30 * 0.9
        scores = {k: base + R.gauss(0, 4) for k in KQ}
        scores["caring"] += 4
        if sid == "CH03":
            scores["well_led"] -= 7
            scores["safe"] -= 3
        score = round(sum(scores.values()) / 5, 1)
        overall = rating(score)
        occ = occupied_on(sid, d0) / beds
        hi_risk = overall in ("Requires improvement", "Inadequate")
        actions = R.randint(1, 4) + (R.randint(4, 8) if hi_risk else 0)
        visit = [f"QAV-{sid}-{n:02d}", sid, name, iso(d0), R.choice(["Paul Brennan", "Paul Brennan", "Joanne Mercer", "Karen Oduya"]),
                 "Unannounced" if R.random() < 0.8 else "Announced (follow-up)"] + [rating(scores[k]) for k in KQ] + [
            overall, score, round(occ * 100, 1), round(R.uniform(2, 7) + (9 if sid in ("CH03", "CH10") else 0) - (5 if sid == "CH10" and d0 > date(2026, 3, 1) else 0), 1),
            max(0, int(R.gauss(beds * 0.11 + (5 if hi_risk else 0), 2))), max(0, int(R.gauss(0.8 + (1.5 if hi_risk else 0), 1))),
            max(0, int(R.gauss(2 + (3 if hi_risk else 0), 1.5))), max(0, int(R.gauss(1, 1))), max(0, int(R.gauss(1.5 + (1.5 if hi_risk else 0), 1))),
            round(min(100, R.gauss(94 if not hi_risk else 78, 3)), 1), round(min(100, R.gauss(92 if not hi_risk else 83, 3)), 1),
            actions, None, R.choice(FINDINGS[overall]), None]
        qav_rows.append(visit)
        n += 1
        d += timedelta(days=R.choice([105, 112, 120, 126]) if not hi_risk else 84)
# actions_open: older visits mostly closed; next_visit_due from latest visit
by_site = {}
for v in qav_rows:
    by_site.setdefault(v[1], []).append(v)
for sid, vs in by_site.items():
    for i, v in enumerate(vs):
        latest = i == len(vs) - 1
        age = (AS_OF - date.fromisoformat(v[3])).days
        open_ = v[-4] if age < 30 else (round(v[-4] * (0.6 if v[1] == "CH03" else 0.3)) if latest or age < 120 else (2 if v[1] == "CH03" else 0))
        v[-3] = open_
        v[-1] = iso(date.fromisoformat(v[3]) + timedelta(days=84 if v[12] in ("Requires improvement", "Inadequate") else 120))

# ------------------------------------------------------------------------------------------------ clinic activity (monthly)
months = [date(2024, 12, 1)]
while months[-1] < date(2026, 11, 1):
    m = months[-1]
    months.append(date(m.year + (m.month == 12), m.month % 12 + 1, 1))
CA_COLS = ["month", "site_id", "site_name", "health_assessments", "gp_appointments", "physio_sessions", "mental_health_sessions",
           "diagnostic_scans", "dna_rate_pct", "nps", "revenue_gbp", "corporate_revenue_pct", "clinician_vacancy_fte"]
ca_rows = []
SIZE = {"CL01": 1.5, "CL02": 1.3, "CL03": 1.1, "CL04": 1.0, "CL05": 0.9, "CL06": 0.9, "CL07": 0.7, "CL08": 0.75, "CL09": 0.65,
        "CL10": 0.8, "CL11": 0.6, "DX01": 1.0}
for (sid, name, *_r) in CLINICS:
    k = SIZE[sid]
    for i, m in enumerate(months):
        season = 1 + 0.12 * math.sin((m.month - 3) / 12 * 2 * math.pi) - (0.18 if m.month in (8, 12) else 0)
        growth = 1 + i * 0.006
        if sid == "DX01":
            scans = int((820 + (380 if m >= date(2026, 5, 1) else 0)) * season * growth * R.uniform(0.94, 1.06))
            ha, gp, ph, mh = 0, 0, 0, 0
            rev = scans * R.uniform(395, 430)
        else:
            ha = int(310 * k * season * growth * R.uniform(0.9, 1.1))
            gp = int(520 * k * season * growth * R.uniform(0.9, 1.1))
            ph = int(240 * k * season * R.uniform(0.9, 1.1))
            mh = int(140 * k * growth * R.uniform(0.9, 1.15))
            scans = int(60 * k * R.uniform(0.8, 1.2))
            rev = ha * R.uniform(560, 640) + gp * 92 + ph * 68 + mh * 105 + scans * 260
        dna = R.uniform(4.5, 7.5) + (3.5 if sid == "CL03" and m >= date(2026, 7, 1) else 0)
        vac = round(R.choice([0, 0, 0.5, 1]) + (1.0 if sid == "CL03" and m >= date(2026, 6, 1) else 0) + (1.0 if sid == "DX01" and m >= date(2026, 8, 1) else 0), 1)
        ca_rows.append([iso(m), sid, name, ha, gp, ph, mh, scans, round(dna, 1), int(R.gauss(64 if sid != "CL03" or m < date(2026, 7, 1) else 52, 4)),
                        round(rev, 2), round(R.uniform(48, 66) if sid != "DX01" else R.uniform(70, 82), 1), vac])

# ------------------------------------------------------------------------------------------------ providers (network)
PROVIDERS = [
    # name, group, type, region, town, tier
    ("Avonside Hospital", "Aldmoor Healthcare", "Private hospital", "South West", "Bristol", "Core"),
    ("Severnbank Hospital", "Aldmoor Healthcare", "Private hospital", "South West", "Gloucester", "Core"),
    ("Exe Valley Hospital", "Castlegate Hospitals", "Private hospital", "South West", "Exeter", "Core"),
    ("Solent View Hospital", "Aldmoor Healthcare", "Private hospital", "South East", "Southampton", "Core"),
    ("Weald Park Hospital", "Castlegate Hospitals", "Private hospital", "South East", "Tunbridge Wells", "Core"),
    ("Chiltern Rise Hospital", "Independent", "Private hospital", "South East", "High Wycombe", "Extended"),
    ("Thames Reach Hospital", "Aldmoor Healthcare", "Private hospital", "South East", "Reading", "Core"),
    ("Marylebone Gate Hospital", "Independent", "Private hospital", "London", "London", "London Premium"),
    ("Riverside Wharf Hospital", "Castlegate Hospitals", "Private hospital", "London", "London", "London Premium"),
    ("Kensal Park Hospital", "Aldmoor Healthcare", "Private hospital", "London", "London", "London Premium"),
    ("Arden Vale Hospital", "Castlegate Hospitals", "Private hospital", "West Midlands", "Solihull", "Core"),
    ("Trent Meadows Hospital", "Aldmoor Healthcare", "Private hospital", "East Midlands", "Nottingham", "Core"),
    ("Soar Valley Hospital", "Independent", "Private hospital", "East Midlands", "Leicester", "Extended"),
    ("Mersey Vale Hospital", "Castlegate Hospitals", "Private hospital", "North West", "Liverpool", "Core"),
    ("Irwell Park Hospital", "Aldmoor Healthcare", "Private hospital", "North West", "Manchester", "Core"),
    ("Ribble View Hospital", "Independent", "Private hospital", "North West", "Preston", "Extended"),
    ("Pennine Lodge Hospital", "Aldmoor Healthcare", "Private hospital", "Yorkshire & Humber", "Leeds", "Core"),
    ("Don Valley Hospital", "Castlegate Hospitals", "Private hospital", "Yorkshire & Humber", "Sheffield", "Core"),
    ("Ouse Bank Hospital", "Independent", "Private hospital", "Yorkshire & Humber", "York", "Extended"),
    ("Tyne Quay Hospital", "Aldmoor Healthcare", "Private hospital", "North East", "Newcastle upon Tyne", "Core"),
    ("Wearside Park Hospital", "Castlegate Hospitals", "Private hospital", "North East", "Sunderland", "Extended"),
    ("Cam Fields Hospital", "Independent", "Private hospital", "East of England", "Cambridge", "Core"),
    ("Wensum Park Hospital", "Aldmoor Healthcare", "Private hospital", "East of England", "Norwich", "Core"),
    ("Taff Vale Hospital", "Castlegate Hospitals", "Private hospital", "Wales", "Cardiff", "Core"),
    ("Clyde Gate Hospital", "Independent", "Private hospital", "Scotland", "Glasgow", "Core"),
    ("Forth View Hospital", "Aldmoor Healthcare", "Private hospital", "Scotland", "Edinburgh", "Core"),
    ("Northmoor Teaching Hospitals NHS FT - Private Patients Unit", "NHS", "NHS private patient unit", "North East", "Durham", "Extended"),
    ("Mid-Severn Hospitals NHS Trust - Private Patients Unit", "NHS", "NHS private patient unit", "West Midlands", "Worcester", "Extended"),
    ("Calder & Aire Hospitals NHS FT - Private Care Unit", "NHS", "NHS private patient unit", "Yorkshire & Humber", "Bradford", "Extended"),
    ("ScanPoint Imaging Leeds", "ScanPoint Imaging", "Diagnostic centre", "Yorkshire & Humber", "Leeds", "Core"),
    ("ScanPoint Imaging Birmingham", "ScanPoint Imaging", "Diagnostic centre", "West Midlands", "Birmingham", "Core"),
    ("ScanPoint Imaging London Bridge", "ScanPoint Imaging", "Diagnostic centre", "London", "London", "London Premium"),
    ("ClearView Diagnostics Bristol", "ClearView Diagnostics", "Diagnostic centre", "South West", "Bristol", "Core"),
    ("ClearView Diagnostics Reading", "ClearView Diagnostics", "Diagnostic centre", "South East", "Reading", "Core"),
    ("MediScan Mobile MRI", "Independent", "Diagnostic centre", "National", "Mobile units", "National network"),
    ("Northgate Oncology Centre", "Independent", "Cancer centre", "Yorkshire & Humber", "Leeds", "Core"),
    ("Ravensbourne Oncology Centre", "Independent", "Cancer centre", "London", "London", "London Premium"),
    ("Avonside Cancer Centre", "Aldmoor Healthcare", "Cancer centre", "South West", "Bristol", "Core"),
    ("Brightlea Mental Health", "Independent", "Mental health", "National", "Outpatient network", "National network"),
    ("Elmcroft Hospital", "Independent", "Mental health", "South East", "Dorking", "Extended"),
    ("Calmwater Talking Therapies", "Independent", "Mental health", "National", "Remote and face to face", "National network"),
    ("Kinetic Physio Network", "Independent", "Therapy network", "National", "Nationwide clinics", "National network"),
    ("Quayside Day Surgery Centre", "Independent", "Specialist clinic", "South West", "Bristol", "Core"),
    ("Brightvue Eye Hospital", "Independent", "Specialist clinic", "North West", "Manchester", "Core"),
    ("ScopeWell Endoscopy", "Independent", "Specialist clinic", "West Midlands", "Birmingham", "Core"),
    ("HeartPoint Cardiac Centre", "Independent", "Specialist clinic", "London", "London", "London Premium"),
    ("Charnwood Orthopaedic Hospital", "Independent", "Private hospital", "East Midlands", "Loughborough", "Extended"),
    ("SkinScope Dermatology Clinics", "Independent", "Specialist clinic", "National", "Nationwide clinics", "National network"),
]
prov_rows = []
for i, (name, grp, typ, region, town, tier) in enumerate(PROVIDERS, 1):
    spend = {"Private hospital": R.uniform(2.2e6, 9.5e6), "NHS private patient unit": R.uniform(0.6e6, 1.8e6),
             "Diagnostic centre": R.uniform(0.7e6, 3.2e6), "Cancer centre": R.uniform(3.5e6, 8.5e6),
             "Mental health": R.uniform(1.2e6, 4.6e6), "Therapy network": 5.4e6, "Specialist clinic": R.uniform(0.5e6, 2.1e6)}[typ]
    if tier == "London Premium":
        spend *= 1.6
    start = date(2022, 1, 1) + timedelta(days=R.randint(0, 900))
    start = date(start.year, start.month, 1)
    term = R.choice([3, 3, 3, 4, 5])
    end = date(start.year + term, start.month, 1) - timedelta(days=1)
    if i % 2 == 0 and end > date(2027, 12, 31):   # bring half of the book into the 2026/27 renewal window
        end = date(2027, R.choice([1, 1, 3, 4, 6]), 1) - timedelta(days=1)
    if end < AS_OF:
        end = date(end.year + 3, end.month, end.day)
    req = round(R.uniform(4.5, 11.0) + (3 if tier == "London Premium" else 0), 1)
    days_to_end = (end - AS_OF).days
    status = ("Notice served" if name == "Kensal Park Hospital" else
              "In negotiation" if days_to_end <= 120 else "Renewal due" if days_to_end <= 210 else "Active")
    offered = round(min(req, R.uniform(2.5, 5.5)), 1) if status in ("In negotiation", "Notice served") else None
    agreed = round(R.uniform(2.8, 5.2), 1) if status == "Active" else None
    prov_rows.append([f"PRV{i:03d}", name, grp, typ, region, town, tier, f"TPA-{start.year}-{i:03d}", iso(start), iso(end),
                      round(spend, -3), agreed, req if status != "Active" else None, offered,
                      None if typ in ("Therapy network",) or region in ("Scotland", "Wales") else R.choices(["Good", "Outstanding", "Requires improvement"], [80, 12, 8])[0],
                      int(R.gauss(84, 6)), "Yes" if R.random() < 0.82 or tier == "Core" else "No",
                      status, "Owen Jenkins" if R.random() < 0.7 else R.choice(["Becky Laird", "Tariq Mahmood"]),
                      iso(AS_OF - timedelta(days=R.randint(20, 400)))])
prov_rows[9][14] = "Requires improvement"  # Kensal Park
PROV_COLS = ["provider_id", "provider_name", "provider_group", "provider_type", "region", "town", "network_tier",
             "agreement_ref", "agreement_start", "agreement_end", "annual_spend_gbp", "tariff_uplift_agreed_pct",
             "tariff_uplift_requested_pct", "tariff_uplift_offered_pct", "cqc_rating", "quality_score", "esg_clause_signed",
             "status", "contract_manager", "last_review_date"]

# ------------------------------------------------------------------------------------------------ products
PRODUCTS = [
    ["TC-COMP", "Tupa Complete", "Individual", "Comprehensive individual cover: full outpatient, therapies and mental health.", 84500, 52300, 1890, "Fair value - monitor renewal pricing for older customers", "2026-03-31", 2014],
    ["TC-ESS", "Tupa Essentials", "Individual", "Treatment and care cover with a £1,000 outpatient limit and day-patient/outpatient mental health only.", 51200, 33100, 1120, "Fair value", "2026-03-31", 2016],
    ["TC-GP", "Tupa Guided Pathway", "Individual", "Lower-premium option where Tupa chooses consultant and hospital from a shortlist.", 22800, 15900, 860, "Fair value", "2026-03-31", 2020],
    ["TB-SME", "Tupa Business Health", "SME", "Small business cover for 2-249 employees, sold mainly through brokers.", 98600, 11400, 1240, "Fair value - action: clearer broker explanation of moratorium", "2026-05-29", 2011],
    ["TC-CORP", "Tupa Corporate Care", "Corporate", "Fully insured cover for schemes with 100+ employees, medical history disregarded.", 0, 0, 0, "Not in scope (commercial customers) - employee outcomes monitored", "2026-05-29", 1998],
    ["TC-TRUST", "Tupa Health Trust", "Corporate", "Administrative services only: large employers fund claims, Tupa administers.", 0, 0, 0, "Not in scope (commercial customers)", "2026-05-29", 2002],
    ["TD-DEN", "Tupa Dental Cover", "Individual & corporate", "Dental insurance: routine, restorative and emergency dental cover.", 41300, 24600, 210, "Fair value", "2026-07-31", 2017],
    ["TC-CASH", "Tupa Cash Plan", "Individual & corporate", "Health cash plan: money back on optical, dental, physio and consultations.", 26700, 14900, 165, "Fair value - action: low claims ratio on Level 1", "2026-07-31", 2019],
]
PROD_COLS = ["product_code", "product_name", "segment", "description", "lives_in_force", "policies", "avg_annual_premium_gbp",
             "fair_value_outcome", "last_fva_date", "launched"]

# ------------------------------------------------------------------------------------------------ corporate schemes
P_NAMES = ["Ashdown", "Belmont", "Carrick", "Danbury", "Elmfield", "Fairhaven", "Glenmore", "Hartwell", "Juniper", "Kingsmead",
           "Langley", "Marlow", "Northfield", "Oakridge", "Penrose", "Quayside", "Redmarsh", "Stanway", "Thornbury", "Upton",
           "Valewood", "Westcombe", "Yardley", "Alder", "Brackley", "Coldharbour", "Dunmore", "Eastgate", "Fernhill", "Greystone",
           "Holloway", "Ivydene", "Kilbride", "Lindale", "Moorcroft", "Netherby", "Orwell", "Pickford", "Ravenscar", "Silverdale",
           "Tanfield", "Underhill", "Wexcombe", "Ashby", "Brookhaven", "Calloway", "Drayford"]
S_NAMES = [("Engineering Ltd", "Manufacturing"), ("Software Ltd", "Technology"), ("Logistics", "Logistics"),
           ("Financial Services", "Financial services"), ("Group plc", "Retail"), ("Partners LLP", "Professional services"),
           ("Foods Ltd", "Food & drink"), ("Pharma Ltd", "Pharmaceuticals"), ("Construction", "Construction"),
           ("Retail Group", "Retail"), ("Energy Services", "Energy"), ("Media Ltd", "Media"), ("Consulting", "Professional services"),
           ("Hotels", "Hospitality"), ("Housing Group", "Housing"), ("Technologies", "Technology"), ("Insurance Services", "Financial services"),
           ("Manufacturing", "Manufacturing"), ("Asset Management", "Financial services")]
assert len(P_NAMES) == 47 and len(S_NAMES) == 19
SEED_SCHEMES = [
    {"scheme_id": "CS0001", "client_name": "Harbourline Bank plc", "sector": "Financial services", "region": "London", "lives": 7850,
     "funding": "Health trust (ASO)", "renewal_date": "2027-01-01", "loss_ratio": 1.06, "renewal_status": "At risk - broker marketing",
     "broker": "Arden Benefits Consulting", "account_manager": "Lucy Fenwick", "hr_contact_name": "Joanna Pickering",
     "hr_contact_email": "joanna.pickering@harbourlinebank.co.uk", "inception_date": "2009-01-01",
     "notes": "Oncology and mental health claims up sharply in 2026. Broker is marketing the scheme to two other insurers."},
    {"scheme_id": "CS0002", "client_name": "Calderbrook Engineering Group", "sector": "Manufacturing", "region": "Yorkshire & Humber", "lives": 2460,
     "funding": "Fully insured", "renewal_date": "2026-12-01", "loss_ratio": 0.91, "proposed_rate_change_pct": 9.5, "renewal_status": "Accepted",
     "broker": "Kinross Employee Benefits", "account_manager": "Lucy Fenwick", "hr_contact_name": "Martin Hollis",
     "hr_contact_email": "martin.hollis@calderbrook.co.uk", "inception_date": "2014-12-01",
     "notes": "Accepted +9.5% after adding a £100 excess and a guided outpatient option."},
    {"scheme_id": "CS0003", "client_name": "Northlight Rail Services", "sector": "Transport", "region": "North West", "lives": 3920,
     "funding": "Fully insured", "renewal_date": "2027-01-01", "loss_ratio": 0.97, "renewal_status": "Negotiating",
     "broker": "Thameside Health & Benefits", "account_manager": "Daniel Brooks", "hr_contact_name": "Asha Varma",
     "hr_contact_email": "asha.varma@northlightrail.co.uk", "inception_date": "2017-01-01",
     "notes": "Musculoskeletal claims high (shift workers). Client wants a physio-first pathway."},
    {"scheme_id": "CS0004", "client_name": "Riverlea Water", "sector": "Utilities", "region": "South West", "lives": 5240,
     "funding": "Health trust (ASO)", "renewal_date": "2027-04-01", "loss_ratio": 0.82, "renewal_status": "Terms in preparation",
     "broker": "Direct (no broker)", "account_manager": "Sophie Hartley", "hr_contact_name": "Gareth Lowe",
     "hr_contact_email": "gareth.lowe@riverleawater.co.uk", "inception_date": "2011-04-01", "notes": "Long-standing direct client."},
    {"scheme_id": "CS0005", "client_name": "Northmoor University", "sector": "Education", "region": "North East", "lives": 3080,
     "funding": "Fully insured", "renewal_date": "2026-12-01", "loss_ratio": 0.88, "renewal_status": "Accepted",
     "broker": "Pellow Partners", "account_manager": "Marcus Webb", "hr_contact_name": "Dr Helen Carver",
     "hr_contact_email": "helen.carver@northmoor.ac.uk", "inception_date": "2019-12-01", "notes": "Voluntary (employee-paid) scheme."},
    {"scheme_id": "CS0006", "client_name": "Kestrelway Logistics", "sector": "Logistics", "region": "West Midlands", "lives": 1860,
     "funding": "Fully insured", "renewal_date": "2027-01-01", "loss_ratio": 1.12, "renewal_status": "Negotiating",
     "broker": "Halden Brokers", "account_manager": "Daniel Brooks", "hr_contact_name": "Stacey Moran",
     "hr_contact_email": "stacey.moran@kestrelway.co.uk", "inception_date": "2021-01-01",
     "notes": "Loss ratio above 100% two years running; client has given provisional notice to cancel."},
    {"scheme_id": "CS0007", "client_name": "Foxglove & Finch Retail Group", "sector": "Retail", "region": "London", "lives": 4410,
     "funding": "Fully insured", "renewal_date": "2027-03-01", "loss_ratio": 0.79, "renewal_status": "Terms in preparation",
     "broker": "Arden Benefits Consulting", "account_manager": "Lucy Fenwick", "hr_contact_name": "Priyanka Desai",
     "hr_contact_email": "priyanka.desai@foxgloveandfinch.co.uk", "inception_date": "2016-03-01", "notes": "Store managers and head office staff only."},
    {"scheme_id": "CS0008", "client_name": "Pembridge & Lowe LLP", "sector": "Professional services", "region": "London", "lives": 980,
     "funding": "Fully insured", "renewal_date": "2027-01-01", "loss_ratio": 0.74, "renewal_status": "Terms issued",
     "broker": "Pellow Partners", "account_manager": "Aimee Lawson", "hr_contact_name": "Oliver Grant",
     "hr_contact_email": "oliver.grant@pembridgelowe.co.uk", "inception_date": "2012-01-01", "notes": "Partners on comprehensive cover; staff on core."},
    {"scheme_id": "CS0009", "client_name": "Vantora Telecom UK", "sector": "Technology", "region": "South East", "lives": 2750,
     "funding": "Fully insured", "renewal_date": "2027-02-01", "loss_ratio": 0.86, "renewal_status": "Terms in preparation",
     "broker": "Thameside Health & Benefits", "account_manager": "Sophie Hartley", "hr_contact_name": "Ben Okafor",
     "hr_contact_email": "ben.okafor@vantora.co.uk", "inception_date": "2020-02-01", "notes": ""},
    {"scheme_id": "CS0010", "client_name": "Corvane Pharma UK", "sector": "Pharmaceuticals", "region": "East of England", "lives": 1320,
     "funding": "Fully insured", "renewal_date": "2027-05-01", "loss_ratio": 0.69, "renewal_status": "In force",
     "broker": "Kinross Employee Benefits", "account_manager": "Marcus Webb", "hr_contact_name": "Emma Lindqvist",
     "hr_contact_email": "emma.lindqvist@corvanepharma.co.uk", "inception_date": "2018-05-01", "notes": ""},
]
BROKERS = ["Arden Benefits Consulting", "Thameside Health & Benefits", "Kinross Employee Benefits", "Pellow Partners",
           "Halden Brokers", "Direct (no broker)"]
schemes = {
    "name": "corporate_schemes", "title": "Corporate Schemes & Renewals", "department": "sales", "system": "Halcyon Policy & Claims",
    "description": "Every large corporate and mid-market scheme (100+ employees): lives, funding, cover, broker, account manager, 12-month claims experience and the next renewal with proposed rate change.",
    "sharepoint_list": True, "list_title": "Scheme Renewals Tracker",
    "rows": 140, "seed_rows": SEED_SCHEMES, "sort_by": "scheme_id",
    "columns": [
        col("scheme_id", "seq", prefix="CS", start=1, pad=4),
        ex("client_name", f"{P_NAMES!r}[(int(scheme_id[2:]) * 7) % 47] + ' ' + {[s[0] for s in S_NAMES]!r}[(int(scheme_id[2:]) * 11) % 19]"),
        ex("sector", f"{dict((s[0], s[1]) for s in S_NAMES)!r}.get(client_name.split(' ', 1)[1], 'Other')"),
        col("region", "choice", values=["London", "South East", "South West", "West Midlands", "East Midlands", "North West",
                                         "Yorkshire & Humber", "North East", "East of England", "Scotland", "Wales"],
            weights=[24, 16, 9, 8, 6, 11, 9, 4, 6, 5, 2]),
        ex("lives", "max(100, min(9000, int(rnd.lognormvariate(6.75, 0.75))))"),
        ex("segment", "'Large corporate' if lives >= 1000 else 'Mid-market'"),
        ex("funding", "'Health trust (ASO)' if lives >= 2500 and rnd.random() < 0.55 else 'Fully insured'"),
        ex("product_code", "'TC-TRUST' if funding.startswith('Health trust') else 'TC-CORP'"),
        ex("employees", "int(lives / rnd.uniform(1.35, 1.6))"),
        ex("cover_level", "rnd.choices(['Comprehensive', 'Core + outpatient £1,500', 'Core (in/day-patient only)'], [52, 36, 12])[0]"),
        ex("excess_gbp", "rnd.choices([0, 0, 100, 250], [40, 20, 30, 10])[0]"),
        ex("mental_health_cover", "'Full' if cover_level == 'Comprehensive' else rnd.choice(['Full', 'Outpatient £1,000'])"),
        col("broker", "choice", values=BROKERS, weights=[26, 22, 16, 14, 10, 12]),
        col("account_manager", "choice", values=["Lucy Fenwick", "Daniel Brooks", "Sophie Hartley", "Marcus Webb", "Aimee Lawson"],
            weights=[22, 22, 20, 18, 18]),
        ex("hr_contact_name", "fake.first_name() + ' ' + fake.last_name()"),
        ex("hr_contact_email", "(hr_contact_name.split(' ')[0] + '.' + hr_contact_name.split(' ')[-1]).lower().replace(\"'\", '') + '@' + client_name.split(' ')[0].lower() + client_name.split(' ')[1].lower().replace('&', 'and').replace('.', '') + '.co.uk'"),
        ex("inception_date", "date(rnd.randint(2004, 2025), rnd.choices(range(1, 13), [30, 8, 7, 14, 6, 6, 8, 5, 6, 8, 6, 9])[0], 1).isoformat()"),
        ex("renewal_date", "date(2027 if int(inception_date[5:7]) < 12 else 2026, int(inception_date[5:7]), 1).isoformat()"),
        ex("last_renewal_date", "date(int(renewal_date[:4]) - 1, int(renewal_date[5:7]), 1).isoformat()"),
        ex("premium_per_life_gbp", "round({'Comprehensive': 1460, 'Core + outpatient £1,500': 1180, 'Core (in/day-patient only)': 910}[cover_level] * rnd.uniform(0.9, 1.12) * (1.12 if region == 'London' else 1.0), 2)"),
        ex("annual_premium_gbp", "round(lives * premium_per_life_gbp, -2)"),
        ex("loss_ratio", "round(max(0.52, min(1.25, rnd.gauss(0.84, 0.12))), 2)"),
        ex("claims_paid_12m_gbp", "round(annual_premium_gbp * loss_ratio, -2)"),
        ex("proposed_rate_change_pct", "round(max(-2.0, min(24.0, 8.5 + (loss_ratio - 0.80) * 42 + rnd.uniform(-1.5, 1.5))), 1)"),
        ex("renewal_status",
           "'Accepted' if renewal_date == '2026-12-01' and rnd.random() < 0.8 else "
           "rnd.choices(['Terms issued', 'Negotiating', 'Accepted', 'At risk - broker marketing'], [40, 30, 18, 12 + (25 if loss_ratio > 1.0 else 0)])[0] if renewal_date <= '2027-01-01' else "
           "rnd.choices(['Terms in preparation', 'Terms issued'], [70, 30])[0] if renewal_date <= '2027-03-01' else 'In force'"),
        ex("retention_risk", "'High' if renewal_status.startswith('At risk') or proposed_rate_change_pct >= 15 else 'Medium' if proposed_rate_change_pct >= 11 else 'Low'"),
        ex("last_mi_pack_sent", "(d(renewal_date) - timedelta(days=rnd.choice([75, 90, 105, 270]))).date().isoformat()"),
        col("notes", "const", value=""),
    ],
}
# seed rows need derived numeric fields too: fill premium/claims/rate for seeds via post_sql below

# ------------------------------------------------------------------------------------------------ members
members = {
    "name": "members", "title": "Member Extract (claims & pre-authorisation population)", "department": "claims",
    "system": "Halcyon Policy & Claims",
    "description": "IDENTIFIABLE HEALTH-RELATED DATA - restricted to Insurance Operations. Members who appear in the pre-authorisation, claims or complaints extracts: name, date of birth, postcode, scheme, product, underwriting, excess and any recorded vulnerability.",
    "rows": 2600,
    "columns": [
        col("member_id", "seq", prefix="TM", start=4100001),
        col("segment", "choice", values=["Corporate", "SME", "Individual"], weights=[58, 16, 26]),
        col("scheme_id", "fk", table="corporate_schemes", column="scheme_id", weight_col="lives", when="segment == 'Corporate'",
            carry={"client_name": "client_name", "_scheme_product": "product_code", "_scheme_excess": "excess_gbp"}),
        col("client_name", "carried"),
        ex("product_code", "row.get('_scheme_product') if segment == 'Corporate' else 'TB-SME' if segment == 'SME' else rnd.choices(['TC-COMP', 'TC-ESS', 'TC-GP'], [50, 32, 18])[0]"),
        col("relationship", "choice", values=["Main member", "Partner", "Child"], weights=[64, 21, 15]),
        col("sex", "choice", values=["F", "M"], weights=[52, 48]),
        ex("first_name", "fake.first_name_female() if sex == 'F' else fake.first_name_male()"),
        col("last_name", "faker", provider="last_name"),
        ex("date_of_birth", "(as_of - timedelta(days=(rnd.randint(1, 20) if relationship == 'Child' else rnd.randint(28, 82) if segment == 'Individual' else rnd.randint(22, 66)) * 365 + rnd.randint(0, 364))).date().isoformat()"),
        col("postcode", "faker", provider="postcode"),
        ex("email", f"None if relationship == 'Child' else (first_name + '.' + last_name).lower().replace(' ', '').replace(\"'\", '') + str(rnd.randint(1, 99)) + '@' + choice({EMAIL_DOMAINS})"),
        ex("join_date", "max(d('2008-01-01' if segment == 'Individual' else '2012-01-01') + timedelta(days=rnd.randint(0, 6700 if segment == 'Individual' else 5300)), d(date_of_birth) + timedelta(days=rnd.randint(20, 90))).date().isoformat()"),
        ex("underwriting", "'MHD' if segment == 'Corporate' else rnd.choices(['Moratorium', 'MHD'], [72, 28])[0] if segment == 'SME' else rnd.choices(['Moratorium', 'FMU', 'CPME'], [58, 34, 8])[0]"),
        ex("excess_gbp", "(row.get('_scheme_excess') or 0) if segment == 'Corporate' else rnd.choice([0, 100, 250]) if segment == 'SME' else rnd.choices([0, 100, 250, 500, 1000], [18, 22, 30, 20, 10])[0]"),
        ex("outpatient_cover", "{'TC-ESS': 'Limited (£1,000 a year)', 'TC-GP': 'Full (guided)', 'TB-SME': rnd.choice(['Full', 'Limited (£1,500 a year)'])}.get(product_code, 'Full')"),
        ex("mental_health_cover", "'Day-patient & outpatient only' if product_code == 'TC-ESS' else 'Full'"),
        ex("vulnerability", "rnd.choices(['None', 'Health condition', 'Recent bereavement', 'Low financial resilience', 'Low digital capability', 'Hearing impairment'], [89, 4.5, 2, 2.5, 1.5, 0.5])[0]"),
        col("contact_preference", "choice", values=["Email", "MyTupa app", "Post", "Phone"], weights=[52, 32, 10, 6]),
        col("policy_status", "choice", values=["In force", "Lapsed", "Cancelled"], weights=[96, 2, 2]),
    ],
}

# ------------------------------------------------------------------------------------------------ pre-authorisations
TREAT = {  # specialty -> [(treatment, base cost, setting)]
    "Orthopaedics": [("Knee arthroscopy", 3800, "Day-patient"), ("Total hip replacement", 13500, "Inpatient"),
                     ("Total knee replacement", 14200, "Inpatient"), ("Carpal tunnel release", 2100, "Day-patient"),
                     ("Shoulder decompression", 6200, "Day-patient"), ("Orthopaedic consultation and X-ray", 420, "Outpatient")],
    "General surgery": [("Inguinal hernia repair", 3600, "Day-patient"), ("Laparoscopic cholecystectomy", 6900, "Inpatient"),
                        ("Surgical consultation", 280, "Outpatient")],
    "Gastroenterology": [("Colonoscopy", 1900, "Day-patient"), ("Gastroscopy", 1400, "Day-patient"), ("Gastroenterology consultation and tests", 650, "Outpatient")],
    "Cardiology": [("Echocardiogram", 750, "Outpatient"), ("Coronary angiogram", 3200, "Day-patient"),
                   ("Cardiology consultation", 450, "Outpatient"), ("Cardiac ablation", 9800, "Inpatient")],
    "Oncology": [("Chemotherapy (course)", 28000, "Day-patient"), ("Radiotherapy (course)", 18000, "Outpatient"),
                 ("Breast lump excision", 4200, "Day-patient"), ("Targeted cancer drug therapy (3 months)", 19500, "Day-patient"),
                 ("Oncology consultation and staging scans", 2400, "Outpatient")],
    "Mental health": [("Outpatient psychiatry (6 sessions)", 1500, "Outpatient"), ("CBT course (8 sessions)", 960, "Outpatient"),
                      ("Inpatient mental health admission (28 days)", 22000, "Inpatient"), ("Day-patient therapy programme", 6400, "Day-patient")],
    "Diagnostics": [("MRI scan (one body part)", 650, "Outpatient"), ("CT scan", 550, "Outpatient"), ("Ultrasound scan", 320, "Outpatient"),
                    ("PET-CT scan", 2100, "Outpatient")],
    "Gynaecology": [("Hysteroscopy", 2600, "Day-patient"), ("Laparoscopy for endometriosis", 5800, "Day-patient"), ("Gynaecology consultation", 300, "Outpatient")],
    "Dermatology": [("Mole removal", 650, "Outpatient"), ("Mohs surgery", 2400, "Day-patient"), ("Dermatology consultation", 250, "Outpatient")],
    "Ophthalmology": [("Cataract surgery (one eye)", 3100, "Day-patient"), ("Intravitreal injection", 900, "Outpatient")],
}
SPEC_W = {"Orthopaedics": 22, "General surgery": 9, "Gastroenterology": 9, "Cardiology": 6, "Oncology": 8, "Mental health": 11,
          "Diagnostics": 18, "Gynaecology": 6, "Dermatology": 5, "Ophthalmology": 6}
TCOST = {t: c for v in TREAT.values() for (t, c, s) in v}
TSET = {t: s for v in TREAT.values() for (t, c, s) in v}
PTYPES = {"Diagnostics": ["Diagnostic centre", "Private hospital"], "Mental health": ["Mental health"],
          "Oncology": ["Cancer centre", "Private hospital"], "Orthopaedics": ["Private hospital", "NHS private patient unit"],
          "Ophthalmology": ["Specialist clinic", "Private hospital"], "Gastroenterology": ["Specialist clinic", "Private hospital"],
          "Cardiology": ["Specialist clinic", "Private hospital"], "Dermatology": ["Specialist clinic", "Private hospital"]}
N_PA = 1850
DECLINE_TEXT = {
    "Declined - pre-existing condition": "Your policy has moratorium (or full medical) underwriting. The GP referral shows you had symptoms of, or advice about, this condition in the five years before your cover started, and you have not yet had two continuous years free of symptoms, treatment and advice since joining, so it is excluded at present.",
    "Declined - not covered by policy": "Your cover level does not include this type of treatment. The benefit table in your policy guide lists what is and is not included.",
    "Declined - chronic condition": "The treatment requested is for the ongoing management of a chronic condition. Your policy covers acute conditions (those likely to respond quickly to treatment) but not long-term management.",
    "Declined after clinical review": "Our clinical team reviewed the request with your consultant's report. The proposed treatment is not established as effective for your condition under NICE guidance, so it is not eligible under your policy. We have suggested an alternative that would be covered.",
}
pre_auths = {
    "name": "pre_authorisations", "title": "Pre-authorisations (specialist team, Jun-Nov 2026)", "department": "claims",
    "system": "Halcyon Policy & Claims",
    "description": "Pre-authorisation requests handled by the Leeds specialist team, 01/06/2026 to 30/11/2026: treatment, provider, estimated cost, decision, clinical review, turnaround and decline reason. Contains member names - restricted.",
    "rows": N_PA,
    "columns": [
        col("preauth_id", "seq", prefix="PA-26-", start=30001),
        col("member_id", "fk", table="members", column="member_id", filter="ref['policy_status'] == 'In force'",
            carry={"first_name": "first_name", "last_name": "last_name", "segment": "segment", "scheme_id": "scheme_id",
                   "client_name": "client_name", "product_code": "product_code", "underwriting": "underwriting",
                   "join_date": "join_date", "excess_gbp": "excess_gbp", "vulnerability": "vulnerability",
                   "member_relationship": "relationship"}),
        col("first_name", "carried"), col("last_name", "carried"), col("segment", "carried"), col("scheme_id", "carried"),
        col("client_name", "carried"), col("product_code", "carried"), col("underwriting", "carried"), col("join_date", "carried"),
        col("excess_gbp", "carried"), col("vulnerability", "carried"), col("member_relationship", "carried"),
        ex("request_date", f"{WEEKDAY}(d('2026-06-01') + timedelta(days=int((int(preauth_id[6:]) - 30001) * 182 / {N_PA})))" + ".date().isoformat()"),
        ex("request_time", "'%02d:%02d' % (rnd.randint(8, 18), rnd.choice([2, 9, 17, 24, 31, 38, 46, 53]))"),
        col("channel", "choice", values=["Phone", "MyTupa app", "ProviderLink"], weights=[42, 33, 25]),
        ex("specialty", f"rnd.choices({list(SPEC_W)!r}, {list(SPEC_W.values())!r})[0] if client_name != 'Harbourline Bank plc' else "
                        f"rnd.choices({list(SPEC_W)!r}, [16, 6, 7, 5, 20, 22, 14, 4, 3, 3])[0]"),
        ex("treatment", f"choice([t[0] for t in {TREAT!r}[specialty]])"),
        ex("setting", f"{TSET!r}[treatment]"),
        col("provider_id", "fk", table="providers", column="provider_id",
            filter=f"ref['provider_type'] in {PTYPES!r}.get(specialty, ['Private hospital'])",
            carry={"provider_name": "provider_name", "provider_tier": "network_tier"}),
        col("provider_name", "carried"), col("provider_tier", "carried"),
        ex("consultant", "('Radiology department' if specialty == 'Diagnostics' else ('Dr ' if specialty in ('Mental health', 'Oncology', 'Cardiology', 'Gastroenterology', 'Dermatology') else rnd.choice(['Mr ', 'Ms ', 'Miss '])) + fake.last_name())"),
        col("consultant_on_fee_schedule", "bool", p=0.86),
        ex("estimated_cost_gbp", f"round({TCOST!r}[treatment] * rnd.uniform(0.9, 1.2) * (1.3 if provider_tier == 'London Premium' else 1.0), 2)"),
        ex("clinical_review", "(specialty in ('Oncology', 'Mental health') and rnd.random() < 0.45) or (estimated_cost_gbp > 12000 and rnd.random() < 0.5) or rnd.random() < 0.04"),
        ex("decision",
           "(lambda r, recent, newjoin: "
           "'Pending - awaiting information' if recent and r < 0.22 else "
           "'Pending - clinical review' if recent and clinical_review and r < 0.75 else "
           "'Declined - not covered by policy' if (product_code == 'TC-ESS' and setting == 'Inpatient' and specialty == 'Mental health') or (treatment == 'Mole removal' and r < 0.35) else "
           "'Declined - pre-existing condition' if underwriting != 'MHD' and ((newjoin and r < 0.30) or r < 0.045) else "
           "'Declined - chronic condition' if specialty in ('Mental health', 'Dermatology', 'Gastroenterology', 'Cardiology') and r > 0.955 else "
           "(('Declined after clinical review' if r > 0.84 else 'Authorised after clinical review') if clinical_review else "
           "'Authorised - outpatient limit applies' if product_code == 'TC-ESS' and setting == 'Outpatient' else 'Authorised'))"
           "(rnd.random(), request_date >= '2026-11-24', (d(request_date) - d(join_date)).days < 730)"),
        ex("turnaround_hours",
           "None if decision.startswith('Pending') else round("
           "rnd.uniform(26, 120) * (1.6 if request_date >= '2026-10-01' else 1.0) if clinical_review else "
           "rnd.uniform(1.5, 28) if decision.startswith('Declined') else "
           "(rnd.uniform(0.1, 4.5) if rnd.random() < (0.91 - (0.13 if request_date >= '2026-10-01' else 0)) else rnd.uniform(7, 42)), 1)"),
        ex("decision_datetime", "None if turnaround_hours is None else min(d(request_date + 'T' + request_time) + timedelta(hours=turnaround_hours), d('2026-11-30T17:30')).strftime('%Y-%m-%dT%H:%M')"),
        ex("decided_same_day", "None if decision_datetime is None else decision_datetime[:10] == request_date"),
        ex("decision_reason", f"{DECLINE_TEXT!r}.get(decision, 'Outpatient benefit limit of £1,000 a year applies; remaining benefit confirmed to the member.' if 'limit' in decision else None)"),
        ex("handled_by", "choice(['Lewis Grant', 'Kirsty Lowe', 'Adam Shaw', 'Fatima Noor', 'Jordan Ellis', 'Seun Bakare', 'Kirsty Lowe', 'Adam Shaw'])"),
        ex("clinical_reviewer", "choice(['Dr Anita Rao (Medical Adviser)', 'Sian Pugh RN (Nurse Adviser)', 'Mark Dobson RN (Nurse Adviser)']) if clinical_review else None"),
    ],
}

# ------------------------------------------------------------------------------------------------ claims (one or two invoices per authorised pre-auth)
claims = {
    "name": "claims", "title": "Claims (Jun-Nov 2026)", "department": "claims", "system": "Halcyon Policy & Claims",
    "description": "Invoices received against specialist-team authorisations: billed amount, excess, eligible amount, amount paid, member shortfall, decision and settlement time.",
    "from_table": "pre_authorisations", "where": "decision.startswith('Authorised') and request_date <= '2026-11-16'",
    "explode": "[0] if rnd.random() < 0.55 else [0, 1]",
    "sort_by": "received_date",
    "columns": [
        ex("claim_id", "'CL-' + base['preauth_id'][3:] + '-' + str(item + 1)"),
        col("preauth_id", "base"), col("member_id", "base"), col("first_name", "base"), col("last_name", "base"),
        col("scheme_id", "base"), col("client_name", "base"), col("product_code", "base"), col("provider_id", "base"),
        col("member_relationship", "base"), col("provider_name", "base"), col("specialty", "base"), col("treatment", "base"), col("consultant", "base"),
        ex("invoice_type", "{'Inpatient': 'Hospital - inpatient', 'Day-patient': 'Hospital - day-patient', 'Outpatient': 'Outpatient'}[base['setting']] if item == 0 else ('Consultant fee' if base['setting'] != 'Outpatient' else 'Follow-up consultation')"),
        ex("treatment_date", "(d(base['request_date']) + timedelta(days=rnd.randint(3, 30))).date().isoformat()"),
        ex("received_date", "(d(treatment_date) + timedelta(days=rnd.randint(2, 21))).date().isoformat()"),
        ex("amount_billed_gbp", "round(base['estimated_cost_gbp'] * rnd.uniform(0.85, 1.12), 2) if item == 0 else round(rnd.uniform(180, 1400 if base['setting'] != 'Outpatient' else 260), 2)"),
        ex("decision",
           "(lambda r: 'Pended - awaiting information' if received_date >= '2026-11-25' and r < 0.45 else "
           "'Referred - counter-fraud review' if r > 0.993 else "
           "'Declined - treatment differs from authorisation' if r > 0.968 else "
           "'Paid in part - fee above schedule' if (invoice_type in ('Consultant fee', 'Follow-up consultation') or invoice_type == 'Outpatient') and not base['consultant_on_fee_schedule'] and r > 0.25 else "
           "'Paid in part - outpatient limit reached' if base['product_code'] == 'TC-ESS' and invoice_type in ('Outpatient', 'Follow-up consultation') and r > 0.6 else "
           "'Paid in full')(rnd.random())"),
        ex("excess_applied_gbp", "0 if item == 1 or decision.startswith(('Declined', 'Pended', 'Referred')) else min(base['excess_gbp'] or 0, amount_billed_gbp)"),
        ex("amount_paid_gbp", "0.0 if decision.startswith(('Declined', 'Pended', 'Referred')) else max(0.0, round((amount_billed_gbp * (rnd.uniform(0.62, 0.88) if decision.startswith('Paid in part') else 1.0)) - excess_applied_gbp, 2))"),
        ex("member_to_pay_gbp", "0.0 if decision.startswith(('Pended', 'Referred')) else round(amount_billed_gbp - amount_paid_gbp, 2)"),
        ex("decision_date", "None if decision.startswith(('Pended', 'Referred')) else min(d(received_date) + timedelta(days=rnd.choice([1, 1, 2, 2, 3, 4, 5, 7, 9, 12])), as_of).date().isoformat()"),
        ex("days_to_settle", "None if decision_date is None else (d(decision_date) - d(received_date)).days"),
        ex("payee", "'Member (reimbursement)' if rnd.random() < 0.12 else 'Provider'"),
        ex("assessor", "choice(['Megan Clarke', 'Tariq Hussain', 'Joanne Pryce', 'Callum Reed', 'Shannon Doyle', 'Priya Nair'])"),
        ex("letter_issued", "decision.startswith(('Declined', 'Paid in part'))"),
    ],
}

# ------------------------------------------------------------------------------------------------ complaints
N_CMP = 480
CMP_CATS = {
    "Insurance": (["Claim declined", "Renewal premium increase", "Pre-authorisation delay", "Shortfall / consultant fees",
                   "Service & communication", "Policy administration", "Cancellation & refunds", "Data protection", "Sales information (broker)"],
                  [24, 18, 13, 11, 14, 9, 5, 3, 3]),
    "Dental": (["Treatment outcome", "Fees & treatment plan costs", "Appointment access", "Staff attitude", "NHS / private treatment confusion"],
               [24, 26, 20, 14, 16]),
    "Care homes": (["Quality of care", "Fees & invoices", "Communication with family", "Missing belongings", "Visiting arrangements", "Medication"],
                   [30, 24, 20, 11, 5, 10]),
    "Clinics": (["Results follow-up", "Appointment cancelled", "Billing", "Clinician manner", "Report delay"], [24, 24, 20, 14, 18]),
}
CMP_SUMMARY = {
    "Claim declined": ["Member disputes a decline for a pre-existing condition; says earlier symptoms were unrelated.",
                       "Member unhappy that physiotherapy sessions over the outpatient limit were not paid.",
                       "Member says the adviser confirmed cover on the phone but the claim was later declined."],
    "Renewal premium increase": ["Member's premium rose by more than 20% at renewal with no claims; asks why.",
                                 "Retired member says the renewal increase is unaffordable and was not explained.",
                                 "Member found a cheaper quote for new customers and says loyal customers are penalised."],
    "Pre-authorisation delay": ["Surgery date at risk because pre-authorisation took over a week.",
                                "Member chased three times for a decision on an MRI scan.",
                                "Oncology drug request waiting for clinical review for nine days."],
    "Shortfall / consultant fees": ["Member billed a shortfall by a consultant who is not on the fee schedule; says nobody warned them.",
                                    "Anaesthetist invoice exceeded the fee schedule; member wants Tupa to pay the difference."],
    "Service & communication": ["Member was promised a call-back that never came.", "Letters sent to an old address after a change was notified.",
                                "Member found the decline letter confusing and full of jargon."],
    "Policy administration": ["Direct debit taken twice in one month.", "Child not added to the policy as requested.",
                              "Member's corporate leaver continuation option was not offered."],
    "Cancellation & refunds": ["Member cancelled within 14 days but refund not received.", "Refund of overpaid premium delayed."],
    "Data protection": ["Member received a letter addressed to another member.", "Member objects to their employer seeing claims information."],
    "Sales information (broker)": ["Member says the broker did not explain moratorium exclusions when switching insurer."],
    "Treatment outcome": ["Crown came loose within three months; patient wants a free replacement.", "Patient unhappy with the colour match of a filling.",
                          "Patient had pain after an extraction and says aftercare advice was poor."],
    "Fees & treatment plan costs": ["Final bill higher than the written treatment plan estimate.", "Patient charged a missed-appointment fee they say they cancelled.",
                                    "Patient says private options were pushed when NHS treatment was available."],
    "Appointment access": ["Patient cannot get an NHS check-up for nine months.", "Emergency appointment not available for a child with toothache."],
    "Staff attitude": ["Patient felt rushed and dismissed by the dentist.", "Receptionist was rude on the phone."],
    "NHS / private treatment confusion": ["Patient did not realise the hygienist appointment was private and chargeable.",
                                          "Patient charged privately for treatment they believed was NHS band 2."],
    "Quality of care": ["Daughter says her mother is often left in bed until late morning.", "Family concerned about weight loss not reported to them.",
                        "Family says call bells take too long to be answered at night."],
    "Fees & invoices": ["Family disputes a fee increase applied with less than 28 days' notice.", "Invoice charged for days after the resident died.",
                        "Top-up fee arrangement not explained clearly at admission."],
    "Communication with family": ["Family not told about a fall until the next day.", "Family could not get through to the home by phone for two days."],
    "Missing belongings": ["Resident's hearing aids lost in the laundry.", "Clothing missing and returned with other residents' names."],
    "Visiting arrangements": ["Family unhappy with restricted visiting during an outbreak."],
    "Medication": ["Family says pain relief was given late on several occasions.", "Resident's eye drops not given for two days after a GP change."],
    "Results follow-up": ["Patient not contacted about an abnormal blood test result for three weeks.", "Health assessment report did not explain cholesterol result."],
    "Appointment cancelled": ["GP appointment cancelled on the day for the second time.", "Corporate health assessment cancelled with no alternative offered."],
    "Billing": ["Patient charged for a scan that their insurer had authorised.", "Invoice sent to the wrong employer account."],
    "Clinician manner": ["Patient felt the GP was dismissive about their symptoms.", "Physiotherapist was late and rushed the session."],
    "Report delay": ["Health assessment report took five weeks to arrive.", "MRI report delayed, holding up a consultant appointment."],
}
BUS_SITE = {"Dental": "('Dental centre',)", "Care homes": "('Care home',)", "Clinics": "('Health clinic', 'Diagnostic centre')"}
complaints = {
    "name": "complaints", "title": "Complaints Register (all businesses)", "department": "risk", "system": "Halcyon (insurance) / SafeTrack (provision)",
    "description": "Every complaint received 01/12/2024 to 30/11/2026 across insurance, dental, care homes and clinics: category, outcome, redress, time to final response, 8-week compliance and ombudsman referrals.",
    "rows": N_CMP,
    "columns": [
        col("complaint_id", "seq", prefix="CMP-", start=25001),
        col("business", "choice", values=list(CMP_CATS), weights=[56, 19, 13, 12]),
        ex("received_date", f"{WEEKDAY}(d('2024-12-02') + timedelta(days=int(((int(complaint_id[4:]) - 25001) / {N_CMP}) ** 0.92 * 726)))" + ".date().isoformat()"),
        col("member_id", "fk", table="members", column="member_id", when="business == 'Insurance'",
            carry={"_first": "first_name", "_last": "last_name", "product_code": "product_code", "client_name": "client_name",
                   "_vuln": "vulnerability"}),
        col("product_code", "carried"), col("client_name", "carried"),
        col("site_id", "fk", table="sites", column="site_id", when="business != 'Insurance'",
            filter=f"ref['business'] in {{'Dental': ('Dental centre',), 'Care homes': ('Care home',), 'Clinics': ('Health clinic', 'Diagnostic centre')}}.get(business, ())",
            carry={"site_name": "site_name", "_nhs": "nhs_contract"}),
        col("site_name", "carried"),
        ex("complainant_name", "(row.get('_first') + ' ' + row.get('_last')) if business == 'Insurance' else fake.first_name() + ' ' + fake.last_name()"),
        ex("complainant_role", "rnd.choices(['Member', \"Member's representative\"], [93, 7])[0] if business == 'Insurance' else 'Patient' if business in ('Dental', 'Clinics') else rnd.choice([\"Resident's daughter\", \"Resident's son\", 'Resident', \"Resident's wife\", 'Attorney (LPA)'])"),
        ex("channel", "rnd.choices(['Phone', 'Email', 'Web form', 'Letter', 'Via broker', 'In person'], [38, 30, 16, 6, 4 if business == 'Insurance' else 0, 6])[0]"),
        ex("category", f"rnd.choices(*{CMP_CATS!r}[business])[0]"),
        ex("summary", f"choice({CMP_SUMMARY!r}[category])"),
        ex("nhs_funded", "None if business not in ('Dental',) else (row.get('_nhs') == 'Mainly NHS' or (row.get('_nhs') == 'Mixed NHS & private' and rnd.random() < 0.45))"),
        ex("vulnerable_customer", "None if business != 'Insurance' else (row.get('_vuln') != 'None' or rnd.random() < 0.04)"),
        ex("handler", "choice(['Ben Carter', 'Ben Carter', 'Holly Firth', 'Naveed Akhtar', 'Lorraine Mace']) if business == 'Insurance' else choice(['Patient Experience Team', 'Liam Foster', 'Practice manager', 'Home manager', 'Clinic manager']) if business != 'Care homes' else choice(['Home manager', 'Joanne Mercer', 'Patient Experience Team'])"),
        ex("resolved_by_src", "business == 'Insurance' and category in ('Service & communication', 'Policy administration', 'Cancellation & refunds', 'Pre-authorisation delay') and rnd.random() < 0.35"),
        ex("days_to_resolve", "rnd.randint(0, 3) if resolved_by_src else max(3, min(110, int(rnd.gauss({'Insurance': 27, 'Dental': 19, 'Care homes': 23, 'Clinics': 16}[business] + (24 if business == 'Insurance' and '2026-06-01' <= received_date <= '2026-09-15' else 0), 14 if business == 'Insurance' else 9))))"),
        ex("final_response_date", "(lambda f: f.date().isoformat() if f <= as_of else None)(d(received_date) + timedelta(days=days_to_resolve))"),
        ex("status", "'Closed' if final_response_date else 'Open'"),
        ex("outcome", "None if status == 'Open' else 'Resolved (summary resolution)' if resolved_by_src else rnd.choices(['Upheld', 'Partially upheld', 'Not upheld'], [30, 23, 47] if category != 'Renewal premium increase' else [10, 20, 70])[0]"),
        ex("redress_gbp", "0.0 if outcome in (None, 'Not upheld') else round(rnd.choice([25, 50, 75, 100, 150, 250]) if outcome.startswith('Resolved') or rnd.random() < 0.6 else rnd.uniform(150, 2400), 2)"),
        ex("within_8_weeks", "None if status == 'Open' else days_to_resolve <= 56"),
        ex("referral_body", "{'Insurance': 'Financial Ombudsman Service', 'Care homes': 'Local Government and Social Care Ombudsman', 'Clinics': 'ISCAS'}.get(business) or ('Parliamentary and Health Service Ombudsman' if nhs_funded else 'Dental Complaints Service')"),
        ex("escalated_to_ombudsman", "status == 'Closed' and outcome in ('Not upheld', 'Partially upheld') and rnd.random() < (0.13 if business == 'Insurance' else 0.05)"),
        ex("ombudsman_outcome", "None if not escalated_to_ombudsman else ('Ongoing' if (as_of - d(final_response_date)).days < 120 else rnd.choices(['Not upheld by ombudsman', 'Upheld - redress increased', 'Settled by agreement'], [60, 25, 15])[0])"),
        ex("root_cause", "None if status == 'Open' or outcome == 'Not upheld' else rnd.choice(['Process not followed', 'Unclear communication', 'System error', 'Staffing / capacity', 'Policy wording unclear', 'Third-party provider error'])"),
    ],
}

# ------------------------------------------------------------------------------------------------ clinical incidents (SafeTrack)
N_INC = 360
INC_CATS = {
    "Care home": (["Fall", "Pressure ulcer", "Medication error", "Safeguarding concern", "Choking / swallowing", "Infection outbreak",
                   "Unexplained injury", "Distressed behaviour / aggression", "Missing resident"], [34, 14, 16, 10, 4, 4, 8, 6, 4]),
    "Dental centre": (["Sharps injury (staff)", "Wrong tooth treated", "Medical emergency in surgery", "Decontamination failure",
                       "Radiography incident", "Allergic reaction", "Records / information governance", "Equipment fault"], [20, 5, 12, 14, 12, 8, 19, 10]),
    "Clinic": (["Abnormal result not followed up", "Patient fall", "Patient identification error", "Unintended radiation exposure",
                "Collapse / vasovagal episode", "Records / information governance", "Contrast reaction", "Delayed referral"], [22, 8, 10, 10, 18, 18, 6, 8]),
}
INC_DESC = {
    "Fall": "Resident found on the floor beside the bed during night checks.", "Pressure ulcer": "Category 3 pressure ulcer identified on the sacrum during personal care.",
    "Medication error": "Time-critical Parkinson's medicine given two hours late.", "Safeguarding concern": "Resident disclosed that a visitor had taken money from their purse.",
    "Choking / swallowing": "Resident coughing and distressed after being given a normal-texture meal instead of a modified diet.",
    "Infection outbreak": "Norovirus outbreak; eight residents and three staff with symptoms.", "Unexplained injury": "Bruising to the forearm found with no recorded cause.",
    "Distressed behaviour / aggression": "Resident struck a care assistant during personal care.", "Missing resident": "Resident with dementia left the building through a fire exit and was found nearby.",
    "Sharps injury (staff)": "Dental nurse sustained a needlestick injury while clearing the tray.", "Wrong tooth treated": "Filling placed in the adjacent tooth to the one charted.",
    "Medical emergency in surgery": "Patient had a hypoglycaemic episode in the chair; managed with glucose gel.",
    "Decontamination failure": "Autoclave cycle failed validation; instruments from two sessions recalled.", "Radiography incident": "Patient X-rayed twice because the first image was not saved.",
    "Allergic reaction": "Patient developed a rash after a chlorhexidine mouthwash.", "Records / information governance": "Letter containing treatment details sent to the wrong patient address.",
    "Equipment fault": "Dental chair motor failed mid-procedure.", "Abnormal result not followed up": "Raised PSA result from a health assessment not followed up for 19 days.",
    "Patient fall": "Patient fainted and fell after a blood test in the waiting area.", "Patient identification error": "Blood sample labelled with another patient's details.",
    "Unintended radiation exposure": "CT scan performed on the wrong body area because of a referral error.",
    "Collapse / vasovagal episode": "Patient collapsed during an exercise ECG; recovered on site.", "Contrast reaction": "Patient had a moderate reaction to MRI contrast; treated and observed.",
    "Delayed referral": "Urgent suspected-cancer referral sent eight days after the GP consultation.",
}
incidents = {
    "name": "clinical_incidents", "title": "Clinical Incidents (SafeTrack)", "department": "clinical", "system": "SafeTrack",
    "description": "Patient and resident safety incidents in care homes, dental centres and clinics, 01/12/2024 to 30/11/2026: category, harm, PSIRF response, duty of candour, notifications and learning.",
    "sharepoint_list": True, "list_title": "Clinical Incident Log", "list_rows": 400,
    "rows": N_INC,
    "columns": [
        col("incident_id", "seq", prefix="INC-", start=7001),
        col("business", "choice", values=list(INC_CATS), weights=[56, 22, 22]),
        ex("incident_date", f"(d('2024-12-01') + timedelta(days=int(((int(incident_id[4:]) - 7001) / {N_INC}) * 728))).date().isoformat()"),
        col("site_id", "fk", table="sites", column="site_id",
            filter="ref['business'] == business or (business == 'Clinic' and ref['business'] in ('Health clinic', 'Diagnostic centre'))",
            weight_col="headcount", carry={"site_name": "site_name"}),
        col("site_name", "carried"),
        ex("reported_date", "(d(incident_date) + timedelta(days=rnd.choices([0, 1, 2, 5], [60, 25, 10, 5])[0])).date().isoformat()"),
        ex("category", f"rnd.choices(*{INC_CATS!r}[business])[0]"),
        ex("description", f"{INC_DESC!r}[category]"),
        ex("harm_level", "rnd.choices(['No harm', 'Low harm', 'Moderate harm'], [55, 38, 7])[0] if category in ('Patient identification error', 'Records / information governance', 'Equipment fault', 'Sharps injury (staff)', 'Decontamination failure', 'Radiography incident', 'Missing resident', 'Collapse / vasovagal episode', 'Infection outbreak', 'Distressed behaviour / aggression') else rnd.choices(['No harm', 'Low harm', 'Moderate harm', 'Severe harm', 'Death'], [41, 37, 17, 3.5, 1.5 if business == 'Care home' and category in ('Fall', 'Choking / swallowing', 'Pressure ulcer') else 0])[0]"),
        ex("psirf_response", "'Patient safety incident investigation (PSII)' if harm_level in ('Severe harm', 'Death') and rnd.random() < 0.6 else 'After action review' if harm_level in ('Moderate harm', 'Severe harm', 'Death') else 'Local review'"),
        ex("duty_of_candour", "harm_level in ('Moderate harm', 'Severe harm', 'Death')"),
        ex("candour_letter_date", f"None if not duty_of_candour else (None if rnd.random() < 0.06 else min({WD}(d(reported_date), rnd.choices([3, 6, 9, 14, 21], [30, 30, 22, 12, 6])[0]), as_of).date().isoformat())"),
        ex("candour_within_10_working_days", f"None if not duty_of_candour else (candour_letter_date is not None and d(candour_letter_date) <= {WD}(d(reported_date), 10))"),
        ex("regulator_notified", "harm_level in ('Severe harm', 'Death') or (business == 'Care home' and category in ('Safeguarding concern', 'Missing resident', 'Unexplained injury') ) or (category == 'Pressure ulcer') or (category == 'Unintended radiation exposure')"),
        ex("safeguarding_referral", "category in ('Safeguarding concern', 'Unexplained injury') or (category == 'Pressure ulcer' and harm_level != 'Low harm' and rnd.random() < 0.5)"),
        ex("lead_reviewer", "choice(['Teresa Kowalski', 'Paul Brennan', 'Joanne Mercer', 'Home manager']) if business == 'Care home' else choice(['Dr Sian Llewellyn', 'Rhys Morgan', 'Practice manager']) if business == 'Dental centre' else choice(['Dr Joseph Mensah', 'Teresa Kowalski', 'Clinic manager'])"),
        ex("days_open", "max(1, int(rnd.gauss({'Local review': 12, 'After action review': 32, 'Patient safety incident investigation (PSII)': 85}[psirf_response], 8)))"),
        ex("closed_date", "(lambda c: c.date().isoformat() if c <= as_of else None)(d(reported_date) + timedelta(days=days_open))"),
        ex("status", "'Closed' if closed_date else ('Under investigation' if psirf_response != 'Local review' else 'Open')"),
        ex("learning_theme", "rnd.choice(['Handover communication', 'Agency staff induction', 'Equipment availability', 'Care plan not followed', 'Checking procedure skipped', 'Workload / staffing', 'Patient factors', 'IT / system design'])"),
    ],
}

# ------------------------------------------------------------------------------------------------ dental compliance audits
dental_audits = {
    "name": "dental_audits", "title": "Dental Practice Compliance Audits", "department": "dental", "system": "SmileTrack / audit workbook",
    "description": "Annual compliance audit of every dental centre in 2025 and 2026: infection control (HTM 01-05), radiography (IR(ME)R), records, medical emergencies, GDC registration, fire safety and training, with a RAG rating and actions.",
    "from_table": "sites", "where": "business == 'Dental centre'", "explode": "[2025, 2026]", "sort_by": "audit_date",
    "columns": [
        ex("audit_id", "'DCA-' + str(item) + '-' + base['site_id'][2:]"),
        col("site_id", "base"), col("site_name", "base"), col("region", "base"), col("nhs_contract", "base"), col("surgeries", "base"),
        ex("audit_date", f"{WEEKDAY}(d(str(item) + '-01-08') + timedelta(days=int(base['site_id'][2:]) * 7 + rnd.randint(-3, 3) + (6 if item == 2026 else 0))).date().isoformat()"),
        ex("auditor", "rnd.choices(['Rhys Morgan', 'Dr Sian Llewellyn', 'Claire Vaughan (contract auditor)'], [70, 10, 20])[0]"),
        ex("ipc_score_pct", "round(max(55, min(100, rnd.gauss(93.5, 3.5) - (19 if base['site_id'] == 'DC21' and item == 2026 else 0))), 1)"),
        ex("radiography_score_pct", "round(max(55, min(100, rnd.gauss(93, 3.5))), 1)"),
        ex("records_score_pct", "round(max(55, min(100, rnd.gauss(91.5, 4) - (16 if base['site_id'] == 'DC25' and item == 2026 else 0))), 1)"),
        ex("medical_emergency_kit", "rnd.choices(['Complete', 'Item expired', 'Item missing'], [86, 11, 3])[0]"),
        ex("gdc_registration_check", "'1 registration lapsed' if base['site_id'] == 'DC31' and item == 2026 else rnd.choices(['All current', 'Indemnity evidence missing'], [93, 7])[0]"),
        ex("fire_safety", "rnd.choices(['Compliant', 'Fire risk assessment overdue', 'Fire drill not recorded'], [88, 5, 7])[0]"),
        ex("training_compliance_pct", "round(max(60, min(100, rnd.gauss(93, 4))), 1)"),
        ex("overall_rag", "'Red' if min(ipc_score_pct, radiography_score_pct, records_score_pct) < 80 or gdc_registration_check.startswith('1') else 'Amber' if min(ipc_score_pct, radiography_score_pct, records_score_pct, training_compliance_pct) < 85 or medical_emergency_kit != 'Complete' or fire_safety != 'Compliant' or gdc_registration_check != 'All current' else 'Green'"),
        ex("actions_raised", "{'Red': rnd.randint(6, 11), 'Amber': rnd.randint(3, 6), 'Green': rnd.randint(0, 2)}[overall_rag]"),
        ex("actions_open", "0 if item == 2025 else (actions_raised if (as_of - d(audit_date)).days < 30 else int(actions_raised * (0.5 if overall_rag == 'Red' else 0.2)))"),
        ex("top_finding",
           "'Registrant GDC registration lapsed - removed from clinical rota until restored' if gdc_registration_check.startswith('1') else "
           "'Decontamination: autoclave validation logs incomplete and the dirty-to-clean flow compromised' if ipc_score_pct < 80 else "
           "'Records: medical history updates not recorded at every course of treatment; recall data exported outside SmileTrack' if records_score_pct < 80 else "
           "'Radiography: justification and grading of X-rays not recorded consistently' if radiography_score_pct < 85 else "
           "'Medical emergency kit: ' + medical_emergency_kit.lower() + ' (adrenaline / oxygen checks)' if medical_emergency_kit != 'Complete' else "
           "fire_safety if fire_safety != 'Compliant' else 'No significant findings; good practice in patient consent records'"),
        ex("follow_up_due", "(d(audit_date) + timedelta(days={'Red': 30, 'Amber': 90}[overall_rag])).date().isoformat() if overall_rag != 'Green' else None"),
    ],
}

# ------------------------------------------------------------------------------------------------ data protection incidents
N_DPI = 46
DP_SEEDS = [
    {"incident_ref": "DPI-144", "date_identified": "2026-09-22", "business": "Group functions", "team_or_site": "People & Technology",
     "incident_type": "Oversharing (SharePoint / Teams permissions)",
     "description": "Copilot readiness scan found the HR casework folder shared with 'Everyone except external users'. Access removed the same day; audit log showed 3 non-HR views.",
     "data_categories": "Employee relations case notes; health (occupational health reports)", "special_category_data": True,
     "individuals_affected": 212, "risk_rating": "Medium", "ico_reportable": False, "ico_reported_date": None, "reported_within_72h": None,
     "individuals_informed": "Not required", "root_cause": "Permissions inherited from a legacy site; no periodic access review",
     "status": "Closed", "owner": "Aisha Rahman"},
    {"incident_ref": "DPI-145", "date_identified": "2026-10-14", "business": "Insurance", "team_or_site": "Specialist pre-authorisation team",
     "incident_type": "Misdirected email",
     "description": "Decline letter for an oncology pre-authorisation emailed to a different member with the same surname. Recipient deleted it and confirmed in writing.",
     "data_categories": "Name, member number, diagnosis and treatment", "special_category_data": True, "individuals_affected": 1,
     "risk_rating": "High", "ico_reportable": True, "ico_reported_date": "2026-10-16", "reported_within_72h": True,
     "individuals_informed": "Yes", "root_cause": "Email address auto-completed from Outlook; no second check for special-category letters",
     "status": "Closed", "owner": "Aisha Rahman"},
    {"incident_ref": "DPI-146", "date_identified": "2026-11-18", "business": "Dental", "team_or_site": "Tupa Dental Swindon",
     "incident_type": "Oversharing (link shared externally)",
     "description": "Patient recall list (names, dates of birth, phone numbers and medical-history flags) exported from SmileTrack and shared with an 'anyone with the link' file link in a messaging group used to book locum dentists.",
     "data_categories": "Name, date of birth, contact details, medical-history flags", "special_category_data": True, "individuals_affected": 1486,
     "risk_rating": "High", "ico_reportable": True, "ico_reported_date": "2026-11-20", "reported_within_72h": True,
     "individuals_informed": "In progress", "root_cause": "Workaround for a recall campaign; external sharing allowed on the practice's OneDrive",
     "status": "Open - ICO engaged", "owner": "Aisha Rahman"},
]
DP_TYPES = ["Misdirected email", "Misdirected post", "Lost or stolen device", "Unauthorised access", "Oversharing (SharePoint / Teams permissions)",
            "Verbal disclosure", "Phishing / account compromise", "Third-party processor error", "Paper records left unsecured"]
dp_incidents = {
    "name": "dp_incidents", "title": "Data Protection Incident Log", "department": "risk", "system": "SharePoint list (DPO team)",
    "description": "Personal data incidents logged by the DPO team, 01/12/2024 to 30/11/2026, with the 72-hour ICO reporting decision.",
    "sharepoint_list": True, "list_title": "Data Protection Incident Log",
    "rows": N_DPI - len(DP_SEEDS), "seed_rows": DP_SEEDS, "sort_by": "date_identified",
    "columns": [
        col("incident_ref", "seq", prefix="DPI-", start=98),
        ex("date_identified", f"(d('2024-12-03') + timedelta(days=int((int(incident_ref[4:]) - 101) / {N_DPI - 3} * 690))).date().isoformat()"),
        col("business", "choice", values=["Insurance", "Dental", "Care homes", "Clinics", "Group functions"], weights=[38, 20, 18, 12, 12]),
        ex("team_or_site", "{'Insurance': choice(['Member Services', 'Claims', 'Specialist pre-authorisation team', 'Corporate Client Services', 'Customer Relations']), 'Group functions': choice(['Finance', 'People & Technology', 'Procurement'])}.get(business) or choice([s['site_name'] for s in tables['sites'] if s['business'] == {'Dental': 'Dental centre', 'Care homes': 'Care home', 'Clinics': 'Health clinic'}[business]])"),
        ex("incident_type", f"rnd.choices({DP_TYPES!r}, [30, 14, 8, 10, 8, 8, 7, 8, 7])[0]"),
        ex("description", "{'Misdirected email': 'Email containing personal data sent to the wrong recipient.', 'Misdirected post': 'Letter posted to a previous address.', 'Lost or stolen device': 'Encrypted laptop left on a train; remote wipe confirmed.', 'Unauthorised access': 'Staff member viewed a record without a business reason.', 'Oversharing (SharePoint / Teams permissions)': 'File with personal data found in a library open to all staff.', 'Verbal disclosure': 'Details discussed with a relative without consent.', 'Phishing / account compromise': 'Mailbox compromised after a phishing email; rules forwarding mail externally.', 'Third-party processor error': 'Print-and-post supplier inserted letters into the wrong envelopes.', 'Paper records left unsecured': 'Care notes left on a desk in a public area overnight.'}[incident_type]"),
        ex("data_categories", "choice(['Contact details', 'Name and policy number', 'Health information', 'Health information', 'Bank details', 'Care records'])"),
        ex("special_category_data", "data_categories in ('Health information', 'Care records')"),
        ex("individuals_affected", "rnd.choices([1, 2, 5, 20, 150], [64, 14, 10, 8, 4])[0]"),
        ex("risk_rating", "'High' if special_category_data and individuals_affected > 1 else 'Medium' if special_category_data or data_categories == 'Bank details' else 'Low'"),
        ex("ico_reportable", "risk_rating == 'High' and rnd.random() < 0.7"),
        ex("ico_reported_date", "(d(date_identified) + timedelta(days=rnd.choice([1, 2, 2, 3, 5]))).date().isoformat() if ico_reportable else None"),
        ex("reported_within_72h", "None if not ico_reportable else (d(ico_reported_date) - d(date_identified)).days <= 3"),
        ex("individuals_informed", "'Yes' if risk_rating == 'High' else 'Not required'"),
        ex("root_cause", "choice(['Human error - wrong recipient selected', 'Process not followed', 'Permissions too broad', 'Third-party error', 'Out-of-date contact details', 'Training gap'])"),
        ex("status", "'Closed' if (as_of - d(date_identified)).days > 30 else 'Open'"),
        ex("owner", "choice(['Aisha Rahman', 'Mia Thornton (Data Protection Analyst)'])"),
    ],
}

# ------------------------------------------------------------------------------------------------ expense claims (receipts series; planted anomalies)
PEOPLE = {p["id"]: p for p in json.loads((OUT.parent / "company.json").read_text(encoding="utf-8"))["people"]}
MERCH = {
    "Breakfast": [("The Morning Grind", ["Full English", 1, 8.95], ["Latte", 1, 3.30]), ("Platform Coffee House", ["Bacon roll", 1, 4.50], ["Americano", 1, 2.95]),
                  ("Sunny Side Kitchen", ["Porridge with berries", 1, 4.25], ["Pot of tea", 1, 2.10])],
    "Lunch": [("Station Kitchen", ["Chicken caesar wrap", 1, 6.25], ["Flat white", 1, 3.40]), ("The Green Pantry", ["Soup of the day", 1, 5.75], ["Sparkling water", 1, 1.90]),
              ("Brick Lane Deli", ["Halloumi flatbread", 1, 7.25], ["Orange juice", 1, 2.40]), ("Lunchbox & Co", ["Meal deal", 1, 6.50])],
    "Evening meal": [("The Copper Kettle", ["Chicken curry", 1, 14.50], ["Garlic naan", 1, 3.20], ["Soft drink", 1, 2.80]),
                     ("Saffron House", ["Lamb biryani", 1, 15.95], ["Mango lassi", 1, 3.50]),
                     ("The Anchor & Oak", ["Burger and fries", 1, 15.95], ["Lemonade", 1, 3.20]),
                     ("Bellini Trattoria", ["Mushroom risotto", 1, 16.50], ["Sparkling water", 1, 2.40], ["Tiramisu", 1, 5.95])],
}
CITY = {"Leeds": ("LS1", ["Boar Lane", "The Calls", "Briggate"]), "Manchester": ("M2", ["Deansgate", "King Street", "Oldham Street"]),
        "London": ("EC4A", ["Fleet Street", "Fetter Lane", "Holborn"]), "Exeter": ("EX1", ["High Street", "Gandy Street"]),
        "Cardiff": ("CF10", ["St Mary Street", "Queen Street"]), "Birmingham": ("B3", ["Colmore Row", "Newhall Street"]),
        "Bath": ("BA1", ["Milsom Street", "George Street"]), "Harrogate": ("HG1", ["Parliament Street", "James Street"]),
        "Bristol": ("BS1", ["Corn Street", "Welsh Back"]), "Taunton": ("TA1", ["East Street", "Fore Street"])}
EXP_PLAN = [  # claimant, category, city, purpose, anomaly
    ("P027", "Lunch", "Manchester", "Northlight Rail renewal meeting", None),
    ("P033", "Evening meal", "Exeter", "Practice compliance audits (South West)", None),
    ("P033", "Hotel", "Exeter", "Practice compliance audits (South West)", None),
    ("P037", "Evening meal", "Exeter", "Unannounced QAV - Ashcombe Lodge", None),
    ("P037", "Hotel", "Exeter", "Unannounced QAV - Ashcombe Lodge", None),
    ("P024", "Lunch", "London", "Tariff meeting - Kensal Park Hospital", None),
    ("P029", "Lunch", "Leeds", "Ops MI workshop", None),
    ("P031", "Taxi", "Manchester", "Diagnostic centre late shift cover", None),
    ("P034", "Lunch", "Leeds", "Practice managers' forum", None),
    ("P036", "Evening meal", "Bristol", "Care leadership away day", None),
    ("P036", "Hotel", "Bristol", "Care leadership away day", None),
    ("P039", "Lunch", "Bristol", "Quality committee", None),
    ("P027", "Evening meal", "Leeds", "Calderbrook Engineering renewal sign-off", "claim_mismatch"),
    ("P033", "Breakfast", "Cardiff", "Practice compliance audits (Wales)", None),
    ("P037", "Evening meal", "Taunton", "QAV - Willowmere Court", "alcohol_solo"),
    ("P012", "Client entertaining", "London", "Dinner with Harbourline Bank reward team (4 attendees, pre-approved CE-2611)", None),
    ("P024", "Evening meal", "Leeds", "Provider network review (Pennine Lodge)", "over_cap"),
    ("P033", "Hotel", "Leeds", "Practice compliance audits (Yorkshire)", "hotel_over_cap"),
    ("P031", "Taxi", "Manchester", "Running late for corporate health day", "taxi_daytime"),
    ("P026", "Lunch", "London", "Broker meeting - Arden Benefits", None),
    ("P020", "Lunch", "Leeds", "Copilot champions training", None),
    ("P022", "Lunch", "Leeds", "Copilot champions training", None),
    ("P037", "Breakfast", "Bath", "QAV - Hazelbrook House", None),
    ("P033", "Lunch", "Harrogate", "Practice compliance audit - Harrogate", None),
    ("P029", "Evening meal", "London", "Renewal pack deadline (late working)", "late_submission"),
    ("P034", "Evening meal", "Harrogate", "Late surgery cover (locum no-show)", None),
    ("P041", "Lunch", "Bath", "Care home cost review - Hazelbrook House", None),
    ("P044", "Taxi", "Bristol", "Out-of-hours server incident (23:40)", None),
    ("P030", "Lunch", "Manchester", "Clinic clinical governance visit", None),
    ("P037", "Hotel", "Taunton", "QAV - Willowmere Court", None),
    ("P027", "Breakfast", "Leeds", "Calderbrook Engineering renewal sign-off", None),
    ("P024", "Lunch", "Birmingham", "ScanPoint Imaging service review", None),
    ("P039", "Evening meal", "Birmingham", "Incident review training (overnight)", None),
    ("P033", "Evening meal", "Leeds", "Practice compliance audits (Yorkshire)", "duplicate_source"),
]
exp_rows = []
for k, (pid, cat, city, purpose, anomaly) in enumerate(EXP_PLAN):
    p = PEOPLE[pid]
    exp_date = date(2026, 9, 28) + timedelta(days=int(k * 1.65))
    exp_date += timedelta(days=(7 - exp_date.weekday()) if exp_date.weekday() >= 5 else 0)
    pfx, streets = CITY[city]
    addr = f"{R.randint(2, 120)} {R.choice(streets)}, {city} {pfx} {R.randint(1, 9)}{R.choice('ABDEFGHJLNPQRSTUWXY')}{R.choice('ABDEFGHJLNPQRSTUWXY')}"
    t = {"Breakfast": "07:%02d", "Lunch": "12:%02d", "Evening meal": "19:%02d", "Hotel": "08:%02d", "Taxi": "18:%02d", "Client entertaining": "20:%02d"}[cat] % R.randint(0, 59)
    if cat in MERCH:
        m = R.choice(MERCH[cat])
        merchant, lines = m[0], [list(x) for x in m[1:]]
    elif cat == "Hotel":
        merchant = R.choice(["Riverside Lodge Hotel", "The Station Hotel", "Harbour Inn & Suites", "Wellgate House Hotel"])
        rate = 168.0 if anomaly == "hotel_over_cap" else (R.choice([99.0, 109.0, 115.0]) if city != "London" else 172.0)
        lines = [["Room - 1 night (bed & breakfast)", 1, rate], ["City tax / parking", 1, 0.0 if R.random() < 0.6 else 12.0]]
        lines = [l for l in lines if l[2] > 0]
    elif cat == "Taxi":
        merchant = R.choice(["Citylink Cars", "Blue Line Taxis", "Northside Private Hire"])
        fare = 38.40 if anomaly == "taxi_daytime" else round(R.uniform(11, 24), 2)
        if anomaly == "taxi_daytime":
            t = "14:20"
        if pid == "P044":
            t = "23:40"
        lines = [["Journey fare", 1, fare]]
    else:  # client entertaining
        merchant = "Fenwick & Vine Brasserie"
        lines = [["Set menu (3 courses)", 4, 39.50], ["Bottle of house red", 2, 29.00], ["Sparkling water", 2, 4.50], ["Coffee", 4, 3.20]]
    if anomaly == "alcohol_solo":
        lines.append(["Pint of IPA", 2, 5.80])
    if anomaly == "over_cap":
        merchant = "Bellini Trattoria"
        lines = [["Ribeye steak", 1, 28.50], ["Side salad", 1, 4.50], ["Cheesecake", 1, 6.95], ["Sparkling water", 1, 2.40], ["Coffee", 1, 3.20]]
    if anomaly == "duplicate_source":
        merchant, lines = "The Copper Kettle", [["Chicken curry", 1, 14.50], ["Garlic naan", 1, 3.20], ["Soft drink", 1, 2.80]]
    total = round(sum(q * pr for _, q, pr in lines), 2)
    claimed = round(total + 10.0, 2) if anomaly == "claim_mismatch" else total
    submitted = exp_date + timedelta(days=47 if anomaly == "late_submission" else R.randint(1, 9))
    if anomaly == "late_submission":
        exp_date = date(2026, 9, 24)
        submitted = date(2026, 11, 10)
    mgr = p["manager"]
    status = ("Paid" if submitted < date(2026, 11, 6) and anomaly is None else "Approved" if submitted < date(2026, 11, 13) and anomaly is None
              else "Awaiting approval")
    if anomaly in ("over_cap",):
        status = "Paid"   # slipped through approval - for audit scenarios
    exp_rows.append({"claim_id": f"EXP-26-{901 + k:04d}", "claimant_id": pid, "claimant_name": p["name"].replace("Dr ", ""),
                     "department": p["department"], "expense_date": iso(exp_date), "category": cat, "purpose": purpose, "city": city,
                     "merchant": merchant, "merchant_address": addr, "merchant_vat_no": f"GB {R.randint(100, 999)} {R.randint(1000, 9999)} {R.randint(10, 99)}",
                     "receipt_time": t, "lines": str(lines), "receipt_total": total, "claimed_amount": claimed,
                     "payment": R.choice(["VISA CONTACTLESS ****", "MASTERCARD ****", "AMEX ****"]) + str(R.randint(1000, 9999)),
                     "submitted_date": iso(submitted), "approver_id": mgr, "approver_name": PEOPLE[mgr]["name"] if mgr else None,
                     "status": status})
# duplicate: last row re-uses an earlier receipt (same merchant, date, amount and time as an earlier claim by the same person)
src = next(r for r in exp_rows if r["claimant_id"] == "P033" and r["category"] == "Evening meal" and r["city"] == "Exeter")
dup = exp_rows[-1]
for key in ("expense_date", "merchant", "merchant_address", "merchant_vat_no", "receipt_time", "lines", "receipt_total", "claimed_amount", "payment", "city"):
    dup[key] = src[key]
dup["purpose"] = "Practice compliance audits (South West) - resubmitted"
dup["submitted_date"] = "2026-11-24"
dup["status"] = "Awaiting approval"
EXP_COLS = list(exp_rows[0].keys())

# ------------------------------------------------------------------------------------------------ shared-mailbox inbound emails
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from email_templates import BROKER_CONTACT, TEMPLATES  # noqa: E402

FMT = ("**{k: v for k, v in row.items() if not k.startswith('_')}, broker_contact=" + repr({k: v[0] for k, v in BROKER_CONTACT.items()})
       + ".get(row.get('broker'), ''), excess_gbp=next((m['excess_gbp'] for m in tables['members'] if m['member_id'] == row.get('member_id')), 0)")
inbound = {
    "name": "inbound_emails", "title": "Shared Mailbox Inbound Emails (16-30 Nov 2026)", "department": "claims",
    "system": "Microsoft 365 shared mailboxes",
    "description": "Inbound emails to the Member Services, Corporate Client Services and Care Home Enquiries mailboxes over the last fortnight, with triage ground truth (category, priority, route, SLA, expected action, flags).",
    "from_table": "sites", "where": "site_id == 'OFF02'", "explode": repr(TEMPLATES),
    "sort_by": "received",
    "columns": [
        col("email_id", "seq", prefix="MB-", start=4001),
        ex("mailbox", "{'members': 'memberservices@tupahealthcare.co.uk', 'corporate': 'corporate.clientservices@tupahealthcare.co.uk', 'care': 'care.enquiries@tupahealthcare.co.uk'}[item['mb']]"),
        col("claim_id", "fk", table="claims", column="claim_id", when="item['mb'] == 'members' and item['claim'] is not None",
            filter="ref['decision'].startswith(item['claim'] or 'Paid') and ref['received_date'] <= '2026-11-27' and ref['member_relationship'] != 'Child'",
            carry={"member_id": "member_id", "first_name": "first_name", "last_name": "last_name", "preauth_id": "preauth_id",
                   "provider_name": "provider_name", "treatment": "treatment", "amount_billed_gbp": "amount_billed_gbp",
                   "amount_paid_gbp": "amount_paid_gbp", "member_to_pay_gbp": "member_to_pay_gbp"}),
        col("member_id", "carried"), col("preauth_id", "carried"),
        col("scheme_id", "fk", table="corporate_schemes", column="scheme_id", when="item['mb'] == 'corporate'",
            filter="(ref['client_name'] == item['scheme']) if item['scheme'] else (ref['renewal_date'] <= '2027-04-01' and ref['broker'] != 'Direct (no broker)')",
            carry={"client_name": "client_name", "hr_contact_name": "hr_contact_name", "hr_contact_email": "hr_contact_email",
                   "broker": "broker", "renewal_date": "renewal_date", "lives": "lives"}),
        col("client_name", "carried"),
        col("site_id", "fk", table="sites", column="site_id", when="item['mb'] == 'care' and bool(item['home'])",
            filter="ref['business'] == 'Care home'", carry={"site_name": "site_name"}),
        col("site_name", "carried"),
        ex("received", "item['when'] or (lambda x: (x + timedelta(days=2 if x.weekday() == 5 and rnd.random() < 0.7 else 0)).strftime('%Y-%m-%dT%H:%M'))(d('2026-11-16') + timedelta(days=rnd.randint(0, 14), hours=rnd.choice([7, 8, 8, 9, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 21]), minutes=rnd.randint(0, 59)))"),
        ex("sender_name",
           "(row.get('first_name') + ' ' + row.get('last_name')) if item['sender'] == 'member' else "
           "row.get('hr_contact_name') if item['sender'] == 'hr' else "
           f"{BROKER_CONTACT!r}[row.get('broker')][0] if item['sender'] == 'broker' else "
           "row.get('provider_name') if item['sender'] == 'provider' else "
           "('Karen ' + row.get('last_name')) if item['sender'] == 'fixed_family' else "
           "(fake.first_name() + ' ' + fake.last_name()) if item['sender'] == 'family' else item['name']"),
        ex("sender_email",
           "next((m['email'] for m in tables['members'] if m['member_id'] == row.get('member_id')), None) if item['sender'] == 'member' else "
           "row.get('hr_contact_email') if item['sender'] == 'hr' else "
           f"{BROKER_CONTACT!r}[row.get('broker')][1] if item['sender'] == 'broker' else "
           "('patientservices@' + ''.join(c for c in row.get('provider_name').lower().split(' - ')[0] if c.isalnum()) + '.co.uk') if item['sender'] == 'provider' else "
           f"('karen.' + row.get('last_name').lower().replace(' ', '') + '@' + choice({EMAIL_DOMAINS})) if item['sender'] == 'fixed_family' else "
           f"((sender_name.split(' ')[0] + '.' + sender_name.split(' ')[-1]).lower().replace(\"'\", '') + '@' + choice({EMAIL_DOMAINS})) if item['sender'] == 'family' else item['email']"),
        ex("subject", f"item['subj'].format({FMT})"),
        ex("body", f"item['body'].format({FMT})"),
        ex("category", "item['cat']"), ex("priority", "item['pri']"), ex("route_to", "item['route']"),
        ex("sla", "item['sla']"), ex("expected_action", "item['action'].format(site_name=row.get('site_name') or 'the home')"),
        ex("flags", "item['flags']"), ex("vulnerable_customer", "item['vuln']"), ex("data_breach_risk", "item['breach']"),
    ],
}

# ------------------------------------------------------------------------------------------------ assemble
def data_table(name, title, dept, system, desc, cols, rows, **kw):
    return {"name": name, "title": title, "department": dept, "system": system, "description": desc, "columns": cols, "data": rows, **kw}


TABLES = [
    data_table("sites", "Sites & Locations", "hub", "Northstar Finance / SafeTrack",
               "Every Tupa location: offices, health clinics, the diagnostic centre, dental centres and care homes, with regulator, rating, beds or surgeries, headcount and vacancies.",
               SITE_COLS, sites),
    data_table("products", "Insurance Products", "underwriting", "Halcyon Policy & Claims",
               "Tupa Insurance products with lives and policies in force, average premium and the latest Consumer Duty fair value outcome.",
               PROD_COLS, PRODUCTS),
    data_table("providers", "Provider Network & Agreements", "underwriting", "Halcyon Policy & Claims / contract register",
               "Hospitals, diagnostic centres, cancer centres, mental health and therapy networks Tupa contracts with: tier, agreement dates, annual spend, tariff uplifts and status.",
               PROV_COLS, prov_rows),
    schemes, members, pre_auths, claims, complaints,
    data_table("residents", "Care Home Residents & Stays (pseudonymised)", "care", "CareLedger",
               "Every resident stay overlapping 01/12/2024-30/11/2026 (pseudonymised: reference and initials only): care type, funding, weekly fee, admission and leaving dates, DoLS and care plan review.",
               RES_COLS, res_rows),
    data_table("care_quality_visits", "Care Home Quality Assurance Visits", "care", "QAV workbook",
               "Internal Quality Assurance Visits to every care home since December 2024, rated against the five CQC key questions, with quality indicators and actions.",
               qav_cols, qav_rows, sort_by="visit_date"),
    incidents, dental_audits,
    data_table("clinic_activity", "Clinic Activity (monthly)", "clinics", "ClinicOne",
               "Monthly activity for each health clinic and the diagnostic centre, December 2024 to November 2026: health assessments, GP, physio, mental health, scans, DNA rate, NPS and revenue.",
               CA_COLS, ca_rows),
    dp_incidents,
    data_table("expense_claims", "Expense Claims (Oct-Nov 2026)", "people", "Outlay",
               "Staff expense claims with receipt details for October and November 2026, awaiting or after approval.",
               EXP_COLS, [[r[c] for c in EXP_COLS] for r in exp_rows], sharepoint_list=True, list_title="Expense Claims"),
    inbound,
]
# products for corporate lives come from the schemes table
POST_SQL = [
    "DELETE FROM claims WHERE received_date > '2026-11-30'",
    "UPDATE products SET lives_in_force = (SELECT SUM(lives) FROM corporate_schemes WHERE product_code = products.product_code), "
    "policies = (SELECT COUNT(*) FROM corporate_schemes WHERE product_code = products.product_code), "
    "avg_annual_premium_gbp = (SELECT ROUND(SUM(annual_premium_gbp) / SUM(lives), 0) FROM corporate_schemes WHERE product_code = products.product_code) "
    "WHERE product_code IN ('TC-CORP', 'TC-TRUST')",
]
DERIVED = [
    {"name": "preauth_monthly", "title": "Pre-authorisation Performance (monthly)", "department": "claims",
     "sql": "SELECT substr(request_date, 1, 7) AS month, COUNT(*) AS requests, SUM(decision LIKE 'Authorised%') AS authorised, "
            "SUM(decision LIKE 'Declined%') AS declined, SUM(decision LIKE 'Pending%') AS pending, SUM(clinical_review) AS clinical_reviews, "
            "ROUND(100.0 * SUM(decided_same_day) / SUM(decision NOT LIKE 'Pending%'), 1) AS same_day_pct, "
            "ROUND(AVG(turnaround_hours), 1) AS avg_turnaround_hours, "
            "ROUND(AVG(CASE WHEN clinical_review THEN turnaround_hours END), 1) AS avg_clinical_review_hours "
            "FROM pre_authorisations GROUP BY 1 ORDER BY 1"},
    {"name": "claims_monthly", "title": "Claims Performance (monthly)", "department": "claims",
     "sql": "SELECT substr(received_date, 1, 7) AS month, COUNT(*) AS claims, ROUND(SUM(amount_billed_gbp), 2) AS billed_gbp, "
            "ROUND(SUM(amount_paid_gbp), 2) AS paid_gbp, ROUND(SUM(member_to_pay_gbp), 2) AS member_to_pay_gbp, "
            "SUM(decision LIKE 'Declined%') AS declined, SUM(decision LIKE 'Paid in part%') AS part_paid, "
            "SUM(decision LIKE 'Pended%' OR decision LIKE 'Referred%') AS pended_or_referred, ROUND(AVG(days_to_settle), 1) AS avg_days_to_settle "
            "FROM claims GROUP BY 1 ORDER BY 1"},
    {"name": "complaints_monthly", "title": "Complaints MI (monthly by business)", "department": "risk",
     "sql": "SELECT substr(received_date, 1, 7) AS month, business, COUNT(*) AS received, SUM(status = 'Closed') AS closed, "
            "SUM(outcome IN ('Upheld', 'Partially upheld')) AS upheld_or_partly, SUM(resolved_by_src) AS summary_resolutions, "
            "ROUND(100.0 * SUM(within_8_weeks) / NULLIF(SUM(status = 'Closed'), 0), 1) AS within_8_weeks_pct, "
            "ROUND(AVG(CASE WHEN status = 'Closed' THEN days_to_resolve END), 1) AS avg_days_to_resolve, "
            "SUM(escalated_to_ombudsman) AS ombudsman_referrals, ROUND(SUM(redress_gbp), 2) AS redress_gbp "
            "FROM complaints GROUP BY 1, 2 ORDER BY 1, 2"},
    {"name": "care_occupancy_monthly", "title": "Care Home Occupancy (month end)", "department": "care",
     "sql": "WITH RECURSIVE m(month_end) AS (SELECT '2024-12-31' UNION ALL SELECT date(month_end, '+1 day', '+1 month', '-1 day') FROM m WHERE month_end < '2026-11-30') "
            "SELECT substr(m.month_end, 1, 7) AS month, s.site_id, s.site_name, s.beds, "
            "(SELECT COUNT(*) FROM residents r WHERE r.site_id = s.site_id AND r.admission_date <= min(m.month_end, '2026-11-30') "
            "AND (r.leave_date IS NULL OR r.leave_date > min(m.month_end, '2026-11-30'))) AS occupied "
            "FROM m CROSS JOIN sites s WHERE s.business = 'Care home' ORDER BY 1, 2"},
    {"name": "renewal_pipeline", "title": "Corporate Renewal Pipeline (Dec 2026 - May 2027)", "department": "sales",
     "sql": "SELECT renewal_date, COUNT(*) AS schemes, SUM(lives) AS lives, ROUND(SUM(annual_premium_gbp), 0) AS premium_gbp, "
            "ROUND(AVG(proposed_rate_change_pct), 1) AS avg_rate_change_pct, SUM(retention_risk = 'High') AS high_risk_schemes, "
            "ROUND(SUM(CASE WHEN retention_risk = 'High' THEN annual_premium_gbp ELSE 0 END), 0) AS premium_at_high_risk_gbp "
            "FROM corporate_schemes WHERE renewal_date BETWEEN '2026-12-01' AND '2027-05-01' GROUP BY 1 ORDER BY 1"},
]

if __name__ == "__main__":
    spec = {"seed": 2026, "locale": "en_GB", "tables": TABLES, "post_sql": POST_SQL, "derived": DERIVED}
    OUT.write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {OUT}: {len(TABLES)} tables, {len(DERIVED)} derived; residents {len(res_rows)}, QAVs {len(qav_rows)}, "
          f"clinic months {len(ca_rows)}, emails {len(TEMPLATES)}, expenses {len(exp_rows)}")
