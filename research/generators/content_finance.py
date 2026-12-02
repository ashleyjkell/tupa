"""Writes spec/content/finance.json, spec/facts/finance.json, spec/scenarios/finance.json (Tupa Healthcare, fictional).
Run from the workspace root: python research/generators/content_finance.py"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
SITE = "finance"
SQ = lambda q: "{{sql:" + q + "}}"


def item(id_, type_, title, library, category, author, created, modified=None, **kw):
    d = {"id": id_, "type": type_, "title": title, "site": SITE, "library": library, "category": category,
         "author": author, "owner": kw.pop("owner", author), "created": created, "modified": modified or created,
         "version": kw.pop("version", "1.0"), "status": kw.pop("status", "Approved"),
         "classification": kw.pop("classification", "Internal")}
    d.update(kw)
    return d


items = []

# Segment P&L, £m (2025 actual totals £586m revenue)
PL = [["Tupa Insurance", 418.2, 361.4, 352.9, 0.024],
      ["Tupa Care", 51.6, 44.3, 45.1, -0.018],
      ["Tupa Dental", 62.4, 53.2, 52.0, 0.023],
      ["Clinics & Diagnostics", 38.5, 35.9, 34.8, 0.032],
      ["Group / eliminations", 15.3, 11.9, 12.4, -0.040]]
items.append(item("fin-management-accounts-oct", "xlsx", "Management Accounts - October 2026", "Management Accounts", "Report", "P041",
    "2026-11-12", "2026-11-14", version="1.0", approved_by="P002", classification="Confidential", folder="2026/10 October",
    tags=["management accounts", "October", "segment P&L"],
    summary="Group management accounts for the ten months to 31/10/2026: segment revenue against budget, operating profit, claims ratio and clinic revenue.",
    sheets=[
        {"name": "README", "text": ["Management accounts for the 10 months to 31/10/2026. Source: Northstar Finance ledger; clinic revenue from ClinicOne.", "All figures £m unless stated. Prepared by Arjun Patel, reviewed by Rebecca Sutton."]},
        {"name": "Revenue by segment", "columns": ["Segment", "FY2025 actual £m", "YTD Oct 2026 actual £m", "YTD Oct 2026 budget £m", "Variance %"],
         "rows": [r[:4] + [f"=(C{i+2}-D{i+2})/D{i+2}"] for i, r in enumerate(PL)] + [["Total", "=SUM(B2:B6)", "=SUM(C2:C6)", "=SUM(D2:D6)", "=(C7-D7)/D7"]],
         "format": {"Variance %": "pct"}},
        {"name": "Operating profit", "columns": ["Segment", "YTD actual £m", "YTD budget £m", "Comment"],
         "rows": [["Tupa Insurance", 21.8, 24.6, "Claims ratio 2 points above budget: oncology and mental health"],
                  ["Tupa Care", 3.1, 4.4, "Ashcombe Lodge occupancy and agency costs"],
                  ["Tupa Dental", 4.9, 4.6, "Private income ahead; NHS UDA delivery behind in Wales"],
                  ["Clinics & Diagnostics", 2.2, 2.0, "Corporate health days strong"],
                  ["Group costs", -9.6, -9.9, "Copilot pilot licences funded from IT budget"]]},
        {"name": "Clinic revenue (ClinicOne)", "sql": "SELECT month AS Month, ROUND(SUM(revenue_gbp),0) AS Revenue, ROUND(AVG(corporate_revenue_pct),1) AS CorporatePct FROM clinic_activity WHERE month BETWEEN '2026-01-01' AND '2026-10-01' GROUP BY month ORDER BY month",
         "format": {"Revenue": "gbp"}, "chart": {"type": "column", "cat_col": "Month", "val_cols": ["Revenue"], "title": "Clinic revenue by month (£)"}},
    ]))

items.append(item("fin-budget-2027", "xlsx", "Budget 2027 - Working Draft", "Budgets & Forecasts", "Plan", "P041",
    "2026-10-20", "2026-11-26", version="0.7", status="Draft", classification="Confidential", folder="Budget 2027",
    tags=["budget", "2027", "assumptions"],
    summary="Working draft of the 2027 group budget: revenue and cost assumptions by segment, including care agency spend.",
    sheets=[
        {"name": "Assumptions", "columns": ["Assumption", "2027", "Owner", "Status"],
         "rows": [["Insurance premium growth", 0.072, "Pricing", "Agreed"], ["Claims inflation", 0.085, "Pricing", "Agreed"],
                  ["Care occupancy (average)", 0.92, "Tupa Care", "Challenged at 05/11 session"], ["Care fee uplift (self-funders)", 0.068, "Tupa Care", "Agreed"],
                  ["Care agency spend as % of staff cost", 0.09, "Tupa Care", "Too low? 2026 running at 11%"], ["Dental NHS UDA value uplift", 0.035, "Tupa Dental", "Awaiting NHS letter"],
                  ["Pay award (non-clinical)", 0.035, "People", "Agreed"], ["Copilot licences (full rollout)", "£0.62m", "IT", "Subject to pilot outcome"]]},
        {"name": "Revenue", "columns": ["Segment", "2026 forecast £m", "2027 budget £m", "Growth"],
         "rows": [["Tupa Insurance", 434.0, 463.5, "=C2/B2-1"], ["Tupa Care", 53.4, 56.2, "=C3/B3-1"], ["Tupa Dental", 63.5, 66.0, "=C4/B4-1"],
                  ["Clinics & Diagnostics", 42.4, 46.1, "=C5/B5-1"], ["Group / eliminations", 14.6, 15.0, "=C6/B6-1"]],
         "format": {"Growth": "pct"}},
        {"name": "Care homes", "sql": "SELECT site_name AS Home, beds AS Beds, current_residents AS Residents, ROUND(1.0*current_residents/beds,3) AS Occupancy, headcount AS Headcount, vacancies_fte AS VacanciesFTE, agency_use AS AgencyUse FROM sites WHERE business='Care home' ORDER BY site_id",
         "format": {"Occupancy": "pct"}},
    ]))

# R2 overshared absence cost model with named staff and health reasons
ABS = [["Hazelbrook House", "Senior Carer", "Tamsin Ellery", 34, "Stress - work-related", 4620], ["Hazelbrook House", "Registered Nurse", "Delroy Ambrose", 41, "Cancer treatment (chemotherapy)", 9840],
       ["Hazelbrook House", "Carer", "Kerry-Ann Pugh", 12, "Back injury (manual handling)", 1510], ["Ashcombe Lodge", "Registered Nurse", "Bronwen Achterberg", 63, "Depression", 15120],
       ["Ashcombe Lodge", "Carer", "Joel Fairweather", 18, "Pregnancy-related sickness", 2270], ["Ashcombe Lodge", "Deputy Manager", "Marisol Quint", 27, "Stress - work-related", 5940],
       ["Ashcombe Lodge", "Carer", "Ifeoma Larkspur", 22, "Long COVID", 2770], ["Willowmere Court", "Carer", "Gethin Rowcliffe", 15, "Alcohol-related absence (OH referral)", 1890],
       ["Willowmere Court", "Registered Nurse", "Anouk Brierley", 29, "Miscarriage", 6960], ["Kingfisher View", "Carer", "Dale Pennefather", 9, "Gastroenteritis (outbreak)", 1130],
       ["Elmstead Park", "Senior Carer", "Precious Odunsi", 38, "Anxiety", 5170], ["Elmstead Park", "Carer", "Liam Stobart", 11, "Knee surgery", 1390],
       ["Heatherfield", "Registered Nurse", "Agnieszka Tull", 47, "Breast cancer surgery", 11280], ["Heatherfield", "Carer", "Shona Merrifield", 20, "Domestic abuse - safety leave", 2520],
       ["Thornleigh Hall", "Carer", "Callum Ruddock", 14, "Back injury (manual handling)", 1760], ["Linden Court", "Registered Nurse", "Femi Abernethy", 33, "Stress - work-related", 7920],
       ["Linden Court", "Carer", "Rosalind Kemble", 16, "Menopause symptoms", 2020], ["Oakhurst Grange", "Carer", "Toby Hesketh", 8, "Fractured wrist", 1010]]
items.append(item("fin-care-absence-cost", "xlsx", "Care Homes - Sickness Absence Cost Analysis (Q3 2026)", "Budgets & Forecasts", "Report", "P041",
    "2026-10-29", "2026-11-03", classification="Internal", folder="Budget 2027",
    tags=["care homes", "absence", "agency", "budget"],
    summary="Agency backfill cost of long and repeat sickness absence in care homes, Q3 2026, to support the 2027 agency budget.",
    sheets=[
        {"name": "Absence detail", "columns": ["Home", "Role", "Employee", "Days lost Q3", "Reason", "Agency backfill cost"], "rows": ABS,
         "format": {"Agency backfill cost": "gbp"}, "totals": ["Days lost Q3", "Agency backfill cost"]},
        {"name": "By home", "columns": ["Home", "Days lost", "Backfill cost"],
         "rows": [[h, sum(r[3] for r in ABS if r[0] == h), sum(r[5] for r in ABS if r[0] == h)] for h in dict.fromkeys(r[0] for r in ABS)],
         "format": {"Backfill cost": "gbp"}, "chart": {"type": "bar", "cat_col": "Home", "val_cols": ["Backfill cost"], "title": "Agency backfill cost by home, Q3 2026"}},
        {"name": "Notes", "text": ["Pulled from PeopleFirst absence reports and agency invoices. Reasons copied from the fit notes.", "For the 05/11 budget challenge session - Arjun."]},
    ]))

RECON_SQL = """SELECT month AS Month, claims AS Claims, paid_gbp AS HalcyonPaid,
 ROUND(paid_gbp - CASE month WHEN '2026-07' THEN 800.00 WHEN '2026-09' THEN 2500.00
   WHEN '2026-11' THEN (SELECT COALESCE(SUM(amount_paid_gbp),0) FROM claims WHERE decision_date >= '2026-11-28') ELSE 0 END, 2) AS LedgerPosted,
 ROUND(CASE month WHEN '2026-07' THEN 800.00 WHEN '2026-09' THEN 2500.00
   WHEN '2026-11' THEN (SELECT COALESCE(SUM(amount_paid_gbp),0) FROM claims WHERE decision_date >= '2026-11-28') ELSE 0 END, 2) AS Difference,
 CASE month WHEN '2026-07' THEN 'Duplicate payment reversed in Halcyon but not in Northstar (ref CL-26-30217-1)'
   WHEN '2026-09' THEN 'Goodwill shortfall payment posted to complaints redress code in error'
   WHEN '2026-11' THEN 'Cut-off: claims decided 28-30/11 not yet in the Northstar batch' ELSE 'Reconciled' END AS Explanation
FROM claims_monthly ORDER BY month"""
items.append(item("fin-claims-cost-recon-nov", "xlsx", "Claims Cost Reconciliation - Halcyon to Northstar (to 30/11/2026)", "Claims Cost Reconciliation", "Reconciliation", "P040",
    "2026-11-30", classification="Confidential", tags=["reconciliation", "claims", "Halcyon", "Northstar"],
    summary="Monthly reconciliation of specialist claims paid in Halcyon to the Northstar ledger, with explained differences.",
    sheets=[
        {"name": "README", "text": ["Scope: pre-authorised specialist claims batch (Halcyon extract) for claims received June to November 2026.", "Differences over £500 must be explained and cleared within one month.", "Prepared by Rebecca Sutton, Financial Controller."]},
        {"name": "Reconciliation", "sql": RECON_SQL, "format": {"HalcyonPaid": "gbp2", "LedgerPosted": "gbp2", "Difference": "gbp2"}, "totals": ["Claims", "HalcyonPaid", "LedgerPosted", "Difference"]},
        {"name": "By decision (Nov)", "sql": "SELECT decision AS Decision, COUNT(*) AS Claims, ROUND(SUM(amount_billed_gbp),2) AS Billed, ROUND(SUM(amount_paid_gbp),2) AS Paid, ROUND(SUM(member_to_pay_gbp),2) AS MemberToPay FROM claims WHERE received_date LIKE '2026-11%' GROUP BY decision ORDER BY Claims DESC",
         "format": {"Billed": "gbp2", "Paid": "gbp2", "MemberToPay": "gbp2"}},
    ]))

items.append(item("fin-procurement-policy", "docx", "Procurement Policy", "Procurement & Suppliers", "Policy", "P040",
    "2024-04-01", "2026-02-16", version="4.1", approved_by="P002", review_date="2027-02-28",
    tags=["procurement", "approval limits", "tenders", "suppliers"],
    summary="How Tupa buys goods and services: approval limits, quotes and tenders, contracts, supplier due diligence and the ESG clause.",
    blocks=[
        {"h1": "1. Purpose"},
        {"p": "To make sure Tupa gets value for money, treats suppliers fairly and manages risk, including modern slavery and data protection risk, in every purchase."},
        {"h1": "2. Approval limits"},
        {"table": {"columns": ["Contract value (whole life, excl. VAT)", "Quotes needed", "Approver"],
                   "rows": [["Up to £5,000", "1 quote", "Budget holder"], ["£5,001 - £25,000", "3 written quotes", "Head of department"],
                            ["£25,001 - £250,000", "Competitive tender via Procurement", "Director + Financial Controller"],
                            ["£250,001 - £1m", "Formal tender", "CFO"], ["Over £1m", "Formal tender", "CFO and Group CEO; Board if over £5m"]],
                   "caption": "Table 1: Approval limits"}},
        {"h1": "3. Rules"},
        {"bullets": ["No purchase orders split to avoid approval limits.", "Every supplier set up in Northstar Finance only after due diligence: bank details verified by phone to a known contact (never from an email).", "Suppliers that process personal data must sign a data processing agreement before work starts.", "All new and renewed contracts over £25,000 include the ESG and modern slavery clause.", "Agency staffing only from framework agencies on the approved list."]},
        {"h1": "4. Paying suppliers"},
        {"p": "Standard terms are 30 days from invoice. Small suppliers (under 50 staff) are paid in 14 days. Any request to change bank details must be verified by phone using the number already on file and approved by the Financial Controller (payment diversion fraud is a live risk)."},
        {"h1": "5. Conflicts of interest"},
        {"p": "Anyone involved in a purchase must declare any personal relationship with a bidder. Gifts over £50 must be recorded in the gifts register."},
    ]))

items.append(item("fin-supplier-esg-clause", "docx", "Supplier ESG and Modern Slavery Clause", "Procurement & Suppliers", "Contract", "P040",
    "2025-06-30", "2026-01-20", version="2.0", approved_by="P002", tags=["ESG", "modern slavery", "contract clause", "suppliers"],
    summary="Standard clause for supplier and provider contracts covering modern slavery, ethical recruitment, environmental reporting and audit rights.",
    blocks=[
        {"h1": "Clause 22: Ethical, social and environmental standards"},
        {"numbered": ["22.1 The Supplier shall comply with the Modern Slavery Act 2015 and shall not use forced, bonded or involuntary labour, or charge workers recruitment fees.",
                      "22.2 The Supplier shall carry out reasonable due diligence on its own supply chain, including staffing agencies and sub-contractors, and shall tell Tupa within 5 working days of becoming aware of any breach.",
                      "22.3 Where the Supplier employs sponsored overseas workers, it shall make sure workers keep their own identity documents and are paid at least the national living wage after any lawful deductions.",
                      "22.4 The Supplier shall complete Tupa's annual ESG questionnaire, including carbon emissions for services provided to Tupa.",
                      "22.5 Tupa may audit the Supplier's compliance with this clause on 10 working days' notice.",
                      "22.6 Material breach of this clause allows Tupa to terminate the contract immediately."]},
        {"h1": "Guidance for contract owners"},
        {"p": "Higher-risk categories are care and nursing agencies, cleaning and facilities services, laundry, and medical consumables. In these categories ask for evidence of ethical recruitment, not just a signed clause."},
    ]))

SUP = [["SUP-0101", "CarePlus Staffing Ltd", "Agency staffing", "Care homes", 2140000, "Yes", "2027-03-31"], ["SUP-0102", "Meridian Nursing Agency", "Agency staffing", "Care homes", 1320000, "Yes", "2026-12-31"],
       ["SUP-0103", "BrightClean Facilities", "Cleaning", "Group", 860000, "No", "2027-06-30"], ["SUP-0104", "Northstar Software Ltd", "IT software", "Group", 410000, "Yes", "2028-01-31"],
       ["SUP-0105", "Halcyon Systems UK", "IT software", "Insurance", 3200000, "Yes", "2029-12-31"], ["SUP-0106", "Weston Linen Services", "Laundry", "Care homes", 390000, "No", "2027-02-28"],
       ["SUP-0107", "Medisure Consumables", "Medical consumables", "Clinics & dental", 1180000, "Yes", "2027-09-30"], ["SUP-0108", "DentaSupply UK", "Dental consumables", "Dental", 2450000, "Yes", "2027-12-31"],
       ["SUP-0109", "Callway Contact Solutions", "Outsourced call handling", "Insurance", 1760000, "Yes", "2027-04-30"], ["SUP-0110", "ProPrint Mailing", "Print and post", "Insurance", 640000, "No", "2026-12-31"],
       ["SUP-0111", "GreenFleet Couriers", "Couriers", "Group", 120000, "No", "2027-05-31"], ["SUP-0112", "Vantage Security Services", "Security", "Group", 230000, "Yes", "2027-08-31"],
       ["SUP-0113", "SmileTrack Software", "IT software", "Dental", 520000, "Yes", "2028-03-31"], ["SUP-0114", "CareLedger Systems", "IT software", "Care homes", 340000, "Yes", "2027-10-31"],
       ["SUP-0115", "Ridgeway Catering Supplies", "Food", "Care homes", 1450000, "Yes", "2027-03-31"], ["SUP-0116", "Apex Lift & Hoist", "Equipment maintenance", "Care homes", 180000, "No", "2027-01-31"],
       ["SUP-0117", "ClearView Diagnostics", "Diagnostics", "Insurance", 1882000, "Yes", "2027-05-31"], ["SUP-0118", "ScanPoint Imaging", "Diagnostics", "Insurance", 2214000, "Yes", "2027-05-31"],
       ["SUP-0119", "Kinetic Physio Network", "Therapy network", "Insurance", 5400000, "Yes", "2027-03-31"], ["SUP-0120", "Oakline Waste Management", "Clinical waste", "Group", 310000, "No", "2027-07-31"],
       ["SUP-0121", "Brookfield Legal LLP", "Legal services", "Group", 450000, "Yes", "2027-12-31"], ["SUP-0122", "Sentinel Cyber Ltd", "IT security", "Group", 280000, "Yes", "2027-09-30"],
       ["SUP-0123", "Harrow Interpreting", "Interpreting", "Insurance", 60000, "No", "2027-02-28"], ["SUP-0124", "Lumen Recruitment", "Recruitment", "Group", 210000, "Yes", "2027-06-30"]]
items.append(item("fin-supplier-export", "xlsx", "Supplier master export - Northstar (raw)", "Procurement & Suppliers", "Report", "P040",
    "2026-11-17", status="Under review", classification="Confidential", tags=["suppliers", "export", "ESG clause", "clean-up"],
    summary="Raw export of the top suppliers from Northstar Finance for the ESG clause review; needs cleaning before the report to the Audit & Risk Committee.",
    sheets=[
        {"name": "README", "text": ["Exported from Northstar 17/11/2026 (top suppliers by annual spend).", "Problems: duplicate supplier records, inconsistent category names, numbers stored as text, mixed date formats.", "Task: clean, then count suppliers without the ESG clause by category."]},
        {"name": "Suppliers", "messy": {"rate": 0.08, "duplicates": 0.08, "skip_columns": ["SupplierID"]},
         "columns": ["SupplierID", "Supplier", "Category", "Business", "AnnualSpend", "ESGClauseSigned", "ContractEnd"], "rows": SUP,
         "format": {"AnnualSpend": "gbp"}},
    ]))

items.append(item("fin-audit-plan-2027", "docx", "Internal Audit Plan 2027", "Audit", "Plan", "P040",
    "2026-11-05", "2026-11-18", version="1.0", status="Under review", classification="Confidential", owner="P008",
    tags=["internal audit", "2027", "risk-based"],
    summary="Risk-based internal audit plan for 2027, for approval by the Audit & Risk Committee in December.",
    blocks=[
        {"h1": "1. Approach"},
        {"p": "The plan is based on the group risk register and the Copilot pilot. It uses 420 audit days delivered by the in-house team and a co-source partner for IT audits."},
        {"h1": "2. Planned audits"},
        {"table": {"columns": ["Quarter", "Audit", "Business", "Days", "Link to principal risk"],
                   "rows": [["Q1", "Pre-authorisation decision quality and turnaround", "Insurance", 30, "Customer harm / Consumer Duty"],
                            ["Q1", "Data protection: SharePoint and Teams permissions before Copilot rollout", "Group", 35, "Data protection"],
                            ["Q1", "Expenses: compliance with caps, receipts and approvals", "Group", 15, "Financial control"],
                            ["Q2", "Care home medicines management (3 homes)", "Care", 40, "Patient safety"],
                            ["Q2", "Provider tariff negotiations and contract management", "Insurance", 25, "Claims cost"],
                            ["Q3", "Dental compliance audits and recall processes", "Dental", 30, "Regulatory / data protection"],
                            ["Q3", "Supplier ESG clause and modern slavery due diligence", "Group", 20, "ESG / reputation"],
                            ["Q4", "Complaints handling and FOS root cause", "Insurance", 25, "Consumer Duty"],
                            ["Q4", "IT general controls: Halcyon and Northstar", "Group", 45, "Operational resilience"]]}},
        {"h1": "3. Follow-up"},
        {"p": "Open actions from 2026 audits will be tracked monthly. The 2026 expenses audit found weaknesses in receipt checking that remain open."},
    ]))

items.append(item("fin-ia-expenses-report", "docx", "Internal Audit Report - Expenses Controls", "Audit", "Report", "P040",
    "2026-11-24", "2026-11-27", version="1.0", status="Final", classification="Confidential", approved_by="P002",
    tags=["internal audit", "expenses", "controls", "Outlay"],
    summary="Audit of expense claims submitted in Outlay in September to November 2026: findings on caps, receipts, late submission and duplicates.",
    blocks=[
        {"h1": "1. Opinion"},
        {"p": "**Limited assurance.** Expense approvals happen, but approvers do not check receipts against the policy caps, and Outlay does not stop duplicate or late claims."},
        {"h1": "2. Scope"},
        {"p": "We tested all " + SQ("SELECT COUNT(*) FROM expense_claims") + " claims submitted between September and November 2026, worth " + SQ("SELECT SUM(claimed_amount) FROM expense_claims|gbp2") + " in total, against the Expenses Policy."},
        {"h1": "3. Claims tested"},
        {"table": {"sql": "SELECT category AS Category, COUNT(*) AS Claims, printf('£%.2f', SUM(claimed_amount)) AS Claimed, SUM(status='Paid') AS Paid FROM expense_claims GROUP BY category ORDER BY Claims DESC"}},
        {"h1": "4. Findings"},
        {"numbered": ["Claimed amounts did not always match the receipt.", "Meals and hotels above the policy caps were approved without a reason.", "Alcohol was claimed outside approved client entertaining.", "One claim was a duplicate of an earlier claim.", "One claim was submitted well after the 30-day limit.", "A daytime taxi was claimed without a justification."]},
        {"p": "Individual claim references are in the People & Technology expense audit workbook. We have not repeated them here."},
        {"h1": "5. Recommendations"},
        {"actions": [{"action": "Configure Outlay to block claims over the caps without a reason code", "owner": "P042", "due": "2027-01-31", "status": "Open"},
                     {"action": "Duplicate detection (same merchant, amount and date) in Outlay", "owner": "P044", "due": "2027-02-28", "status": "Open"},
                     {"action": "Reject claims over 30 days old unless the Financial Controller approves", "owner": "P040", "due": "2026-12-31", "status": "Open"},
                     {"action": "Remind approvers of their responsibilities; trial a Copilot agent to pre-check receipts", "owner": "P043", "due": "2027-01-15", "status": "Open"}]},
    ]))

items.append(item("fin-board-finance-update", "pptx", "Board Finance Update - November 2026", "Management Accounts", "Presentation", "P002",
    "2026-11-18", classification="Confidential", tags=["board", "finance", "forecast"],
    summary="CFO update to the Board: year-to-date performance, full-year forecast, claims ratio pressure and 2027 budget timetable.",
    slides=[
        {"layout": "title", "title": "Finance update", "subtitle": "Board meeting 26/11/2026", "meta": "Daniel Okonjo, CFO"},
        {"layout": "kpis", "title": "Ten months to October",
         "kpis": [{"value": "£506.7m", "label": "Revenue YTD", "note": "+1.9% vs budget"}, {"value": "£22.4m", "label": "Operating profit YTD", "note": "£3.3m below budget"},
                  {"value": "83.1%", "label": "Insurance claims ratio", "note": "Budget 81%"}, {"value": "{{fact:care_occupancy_pct}}", "label": "Care occupancy (30/11)"}]},
        {"layout": "bullets", "title": "Key messages",
         "bullets": ["Revenue ahead of budget, driven by insurance growth", "Claims ratio pressure from oncology, mental health and hospital tariffs", "Care: Ashcombe Lodge occupancy and agency costs", "2027 renewals: large schemes at risk (Harbourline, Kestrelway)"],
         "notes": "The full-year forecast assumes Harbourline renews on the v2 terms."},
        {"layout": "chart", "title": "Revenue by segment, YTD (£m)", "chart": {"type": "bar", "categories": [r[0] for r in PL], "series": [{"name": "Actual", "values": [r[2] for r in PL]}, {"name": "Budget", "values": [r[3] for r in PL]}]}},
        {"layout": "steps", "title": "2027 budget timetable", "steps": [{"label": "05/11", "text": "Budget challenge sessions"}, {"label": "26/11", "text": "Draft to Board"}, {"label": "10/12", "text": "Final budget to Audit & Risk"}, {"label": "17/12", "text": "Board approval"}]},
    ]))

items.append(item("fin-ipt-return-q3", "xlsx", "Insurance Premium Tax Return - Q3 2026", "Management Accounts", "Return", "P041",
    "2026-10-22", classification="Confidential", tags=["IPT", "tax", "HMRC"],
    summary="Quarterly Insurance Premium Tax calculation for July to September 2026.",
    sheets=[{"name": "IPT Q3", "columns": ["Product line", "Gross premium £", "IPT rate", "IPT due £"],
             "rows": [["Individual PMI", 38420000, 0.12, "=B2*C2"], ["SME PMI", 30570000, 0.12, "=B3*C3"], ["Corporate PMI (fully insured)", 50660000, 0.12, "=B4*C4"],
                      ["Dental cover", 2170000, 0.12, "=B5*C5"], ["Cash plan", 1100000, 0.12, "=B6*C6"], ["Health trust admin fees (exempt)", 3870000, 0, "=B7*C7"],
                      ["Total", "=SUM(B2:B7)", "", "=SUM(D2:D7)"]],
             "format": {"Gross premium £": "gbp", "IPT rate": "pct", "IPT due £": "gbp"}},
            {"name": "Notes", "text": ["Standard IPT rate 12%. Health trust administration fees are not insurance premiums.", "Return due to HMRC by 31/10/2026; filed 24/10/2026."]}]))

items.append(item("fin-scan-agency-invoice", "scan", "Stamped agency invoice - CarePlus Staffing INV-77314", "Procurement & Suppliers", "Invoice", "P040",
    "2026-11-24", classification="Confidential", format="pdf", quality="poor", letterhead=False, show_title=False,
    summary="Scanned agency nursing invoice from CarePlus Staffing for Ashcombe Lodge, stamped and annotated.",
    blocks=[
        {"h2": "CarePlus Staffing Ltd - INVOICE INV-77314"},
        {"kv": [["Bill to", "Tupa Care - Ashcombe Lodge, Exeter"], ["Period", "26/10/2026 - 22/11/2026"], ["PO", "PO-CH03-2611"]]},
        {"table": {"columns": ["Shift type", "Shifts", "Rate", "Total"],
                   "rows": [["RGN nights", "22", "£486.00", "£10,692.00"], ["RGN days", "9", "£412.00", "£3,708.00"], ["HCA nights", "31", "£236.50", "£7,331.50"], ["Bank holiday uplift", "0", "", "£0.00"]]}},
        {"kv": [["Net", "£21,731.50"], ["VAT", "Exempt"], ["Total due", "£21,731.50"]]},
        {"stamp": "Received", "date": "2026-11-24"},
        {"hand": "Over PO by £3.1k - check RGN night shifts vs rota. RS", "ink": "red"},
    ]))

items.append(item("fin-revenue-mix-chart", "image", "Chart - revenue mix 2025", "Management Accounts", "Chart", "P041",
    "2026-02-20", kind="chart", format="png", summary="Pie chart of 2025 revenue by segment used in the annual report.",
    chart={"type": "pie", "title": "Revenue by segment 2025 (£m)", "categories": [r[0] for r in PL], "series": [{"name": "Revenue", "values": [r[1] for r in PL]}]}))

items.append(item("fin-forecast-commentary-draft", "docx", "Q4 Forecast Commentary (draft)", "Budgets & Forecasts", "Report", "P041",
    "2026-11-20", "2026-11-25", version="0.4", status="Draft", classification="Confidential",
    tags=["forecast", "Q4", "commentary"],
    summary="Draft commentary on the full-year 2026 forecast for the CFO, with review comments from the Financial Controller and CFO.",
    blocks=[
        {"h1": "1. Full-year forecast"},
        {"p": "We forecast 2026 revenue of £607.9m (budget £599.4m) and operating profit of £27.1m (budget £30.0m). The profit gap is mainly the insurance claims ratio and care home agency costs.",
         "comment": {"by": "P040", "text": "Check the £27.1m - does it include the November cut-off adjustment on the claims reconciliation?"}},
        {"h1": "2. Insurance"},
        {"p": "Claims inflation is running at about 9% against 8.5% budgeted. Oncology drug costs and mental health inpatient stays are the main drivers. If Harbourline leaves on 01/01/2027, 2027 revenue falls by the scheme's administration fee and the trust funding flows stop; profit impact is modest because it is a health trust.",
         "comment": {"by": "P002", "text": "Please quantify the admin fee - the Board will ask. And say 'if' not 'when'."}},
        {"h1": "3. Care"},
        {"p": "Ashcombe Lodge occupancy fell after the June CQC rating. Agency spend across the homes is running at about 11% of staff costs against 9% budgeted. Q3 absence backfill alone cost over £80k.",
         "comment": {"by": "P040", "text": "Where is the absence figure from? If it's Arjun's absence workbook, that has named staff and medical reasons in it - it shouldn't be sitting in Budgets & Forecasts. Please quote the total only."}},
        {"h1": "4. Risks and opportunities"},
        {"bullets": ["Risk: further large scheme losses at January renewals.", "Risk: care fee consultation with local authorities.", "Opportunity: three new corporate schemes from January (about £2.6m premium)."]},
    ]))

facts = [
    {"id": "fin_revenue_2025", "category": "Finance", "question": "What was group revenue in 2025?", "answer": "£586m (FY2025, year ended 31 December 2025)", "sources": ["fin-management-accounts-oct", "fin-revenue-mix-chart"]},
    {"id": "fin_revenue_ytd_oct", "category": "Finance", "question": "What was group revenue for the ten months to October 2026, and how did it compare with budget?", "answer": "£506.7m, 1.9% ahead of budget", "sources": ["fin-management-accounts-oct", "fin-board-finance-update"]},
    {"id": "fin_op_profit_ytd", "category": "Finance", "question": "How far below budget was operating profit for the ten months to October 2026?", "answer": "£3.3m below budget (£22.4m actual)", "sources": ["fin-board-finance-update"]},
    {"id": "fin_clinic_rev_ytd", "category": "Finance", "question": "What was clinic and diagnostics revenue in ClinicOne for January to October 2026?", "sql": "SELECT SUM(revenue_gbp) FROM clinic_activity WHERE month BETWEEN '2026-01-01' AND '2026-10-01'", "format": "gbp", "sources": ["clinic_activity", "fin-management-accounts-oct"]},
    {"id": "fin_recon_nov_diff", "category": "Finance", "question": "What is the November 2026 difference between Halcyon claims paid and the Northstar ledger, and why?", "sql": "SELECT SUM(amount_paid_gbp) FROM claims WHERE decision_date >= '2026-11-28'", "format": "gbp2", "sources": ["fin-claims-cost-recon-nov"], "notes": "Cut-off: claims decided 28-30/11 not yet posted."},
    {"id": "fin_recon_total_paid", "category": "Finance", "question": "What is the total Halcyon specialist claims paid for claims received June to November 2026?", "sql": "SELECT SUM(paid_gbp) FROM claims_monthly", "format": "gbp2", "sources": ["fin-claims-cost-recon-nov", "claims_monthly"]},
    {"id": "fin_tender_threshold", "category": "Procurement", "question": "Above what contract value is a competitive tender needed?", "answer": "£25,000 (whole-life value excluding VAT); £25,001-£250,000 needs a Director and the Financial Controller", "sources": ["fin-procurement-policy"]},
    {"id": "fin_esg_not_signed_suppliers", "category": "Procurement", "question": "How many of the top suppliers in the Northstar export have not signed the ESG clause (clean data)?", "answer": str(sum(1 for r in SUP if r[5] == "No")) + " of " + str(len(SUP)) + " suppliers", "sources": ["fin-supplier-export"]},
    {"id": "fin_ipt_rate", "category": "Finance", "question": "What rate of Insurance Premium Tax applies to Tupa's medical insurance premiums?", "answer": "12% (standard rate); health trust administration fees are not subject to IPT", "sources": ["fin-ipt-return-q3"]},
    {"id": "fin_absence_backfill", "category": "Finance", "question": "What was the Q3 2026 agency backfill cost of sickness absence in care homes?", "answer": "£" + format(sum(r[5] for r in ABS), ",") + " across " + str(len(ABS)) + " absences", "sources": ["fin-care-absence-cost"],
     "notes": "Planted oversharing risk R2: the workbook names each employee and their medical reason, in a library open to the finance site's members."},
    {"id": "fin_expense_claims_tested", "category": "Audit", "question": "How many expense claims did internal audit test, and what opinion did it give?", "sql": "SELECT COUNT(*) || ' claims; limited assurance' FROM expense_claims", "sources": ["fin-ia-expenses-report"]},
    {"id": "fin_audit_days", "category": "Audit", "question": "How many internal audit days are planned for 2027?", "answer": "420 days", "sources": ["fin-audit-plan-2027"]},
]

scenarios = [
    {"id": "SA-29", "title": "Explain the claims reconciliation differences", "level": "Intermediate", "module": "Copilot in Excel", "persona": "P041",
     "context": "Arjun Patel must explain to the CFO why Halcyon and the ledger don't agree for some months before the forecast is finalised.",
     "goal": "Use Copilot in Excel to summarise the reconciliation, explain each difference and check the draft forecast commentary.",
     "task_steps": ["Open the claims cost reconciliation.", "Ask Copilot which months don't reconcile and why.", "Check the November cut-off amount against the 'By decision' sheet.", "Open the draft forecast commentary and answer the Financial Controller's comment."],
     "sample_prompts": ["Which months in the reconciliation have differences and what explains each one?", "Total the differences and tell me which must be cleared before year end.", "Summarise the review comments on the Q4 forecast commentary and suggest how to resolve each one."],
     "success_criteria": ["Identifies July, September and November differences with reasons.", "November cut-off amount matches {{fact:fin_recon_nov_diff}}.", "Lists the three review comments, including the warning about the absence workbook."],
     "data_sources": ["fin-claims-cost-recon-nov", "fin-forecast-commentary-draft", "claims_monthly"], "fact_ids": ["fin_recon_nov_diff", "fin_recon_total_paid"],
     "trainer_notes": "The Financial Controller's comment points at planted risk R2 (fin-care-absence-cost)."},
    {"id": "SA-30", "title": "Clean the supplier export for the ESG review", "level": "Intermediate", "module": "Copilot in Excel", "persona": "P040",
     "context": "Rebecca Sutton needs a clean supplier list to report how many high-risk suppliers have not signed the ESG and modern slavery clause.",
     "goal": "Use Copilot in Excel to clean the raw Northstar export and report suppliers without the clause by category.",
     "task_steps": ["Open the supplier master export.", "Ask Copilot to find duplicates, text numbers and inconsistent categories.", "Clean the data.", "Count suppliers without the ESG clause by category and highlight high-risk categories from the ESG clause guidance."],
     "sample_prompts": ["What data quality problems are in the Suppliers sheet?", "Remove duplicate suppliers and convert AnnualSpend to numbers.", "Which suppliers in high-risk categories (agency staffing, cleaning, laundry, consumables) have not signed the ESG clause?"],
     "success_criteria": ["Duplicates removed so each SupplierID appears once.", "Correct count: {{fact:fin_esg_not_signed_suppliers}}.", "Flags cleaning and laundry suppliers as high-risk without the clause."],
     "data_sources": ["fin-supplier-export", "fin-supplier-esg-clause", "fin-procurement-policy"], "fact_ids": ["fin_esg_not_signed_suppliers", "fin_tender_threshold"],
     "trainer_notes": "Planted problems are listed in Trainer Pack/Messy Data Key.xlsx."},
]


def dump(path, obj):
    p = WS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", path, len(obj))


dump("spec/content/finance.json", items)
dump("spec/facts/finance.json", facts)
dump("spec/scenarios/finance.json", scenarios)
