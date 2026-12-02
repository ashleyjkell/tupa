"""Writes spec/content/claims.json, spec/facts/claims.json, spec/scenarios/claims.json (Tupa Healthcare, fictional).
Run from the workspace root: python research/generators/content_claims.py"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
SITE = "claims"


def item(id_, type_, title, library, category, author, created, modified=None, **kw):
    d = {"id": id_, "type": type_, "title": title, "site": SITE, "library": library, "category": category,
         "author": author, "owner": kw.pop("owner", author), "created": created, "modified": modified or created,
         "version": kw.pop("version", "1.0"), "status": kw.pop("status", "Approved"),
         "classification": kw.pop("classification", "Internal")}
    d.update(kw)
    return d


SQ = lambda q: "{{sql:" + q + "}}"
OCT_SD = SQ("SELECT same_day_pct FROM preauth_monthly WHERE month='2026-10'") + "%"
NOV_SD = SQ("SELECT same_day_pct FROM preauth_monthly WHERE month='2026-11'") + "%"

items = []

# 1 Claims assessment procedure -------------------------------------------------
items.append(item("clm-claims-procedure", "docx", "Claims Assessment Procedure", "Claims Procedures", "Procedure", "P017",
    "2025-01-06", "2026-07-14", version="4.2", approved_by="P010", review_date="2027-07-01",
    tags=["claims", "fee schedule", "shortfall", "excess", "Halcyon"],
    summary="How claims assessors in Leeds check eligibility, apply excesses and the fee schedule, part-pay, decline, pend and settle claims in Halcyon.",
    version_history=[{"version": "4.0", "date": "2025-01-06", "by": "P017", "change": "Rewritten for the Halcyon Policy & Claims go-live"},
                     {"version": "4.1", "date": "2025-09-01", "by": "P017", "change": "Counter-fraud referral triggers updated"},
                     {"version": "4.2", "date": "2026-07-14", "by": "P017", "change": "Treatment-differs check: call the provider before declining; shortfall letter wording aligned with Consumer Duty"}],
    blocks=[
        {"h1": "1. Purpose and scope"},
        {"p": "This procedure sets out how Tupa Insurance assesses and settles claims for private medical insurance, Tupa Business Health and health trust members. It applies to every claims assessor and team leader in the Leeds operations centre and to anyone covering the claims queues."},
        {"p": "It does not cover pre-authorisation decisions (see the *Pre-authorisation Eligibility and Clinical Review Guide*) or complaints (see the *Complaints Handling Procedure*)."},
        {"h1": "2. Principles"},
        {"bullets": ["We pay valid claims quickly and correctly, first time.",
                     "We explain clearly what we have paid, what we have not, and why, in plain English.",
                     "We give the benefit of the doubt where the policy wording is unclear.",
                     "We look out for members in vulnerable circumstances and adapt how we communicate (Consumer Duty, consumer support outcome).",
                     "We never decline a claim on a technicality without first checking with the provider or member."]},
        {"h1": "3. Definitions"},
        {"kv": [["Fee schedule", "The maximum amounts Tupa pays consultants and anaesthetists for each procedure code. Consultants who agree to charge within it are 'on schedule'."],
                ["Shortfall", "The difference between a consultant's bill and the fee schedule, payable by the member."],
                ["Excess", "The amount the member pays towards eligible claims each policy year, once per member."],
                ["Outpatient limit", "The annual cap on outpatient consultations, tests and therapies for policies with limited outpatient cover."],
                ["Treatment differs", "The invoiced treatment is not what was authorised (different procedure, provider or setting)."]]},
        {"h1": "4. Assessment steps"},
        {"numbered": ["Match the invoice to the member and the pre-authorisation in Halcyon. If there is no pre-authorisation, check whether one was needed (all inpatient and day-patient treatment, scans over £400, all mental health).",
                      "Check the policy was in force on the treatment date and the member was not in an exclusion period.",
                      "Check the invoiced treatment matches the authorisation. If it differs, **call the provider** before deciding (see section 5).",
                      "Apply the fee schedule to consultant and anaesthetist fees. Hospital charges are paid at the contracted ProviderLink tariff.",
                      "Apply the excess (once per member per policy year, first eligible claim only) and any outpatient limit.",
                      "Record the decision and reason code. Halcyon generates the settlement and, where the member owes anything, a decision letter.",
                      "Settle: provider invoices within 10 working days; member reimbursements within 5 working days."]},
        {"h1": "5. Part-payments and declines"},
        {"h2": "5.1 Fee above schedule"},
        {"p": "Pay up to the schedule. The decision letter must state the amount billed, the amount paid, the shortfall, and that the member can ask the consultant to reduce the fee or use a consultant on the schedule next time. Members should have been warned at pre-authorisation if the consultant was off schedule; if they were not, refer to a team leader, who may pay the shortfall as a goodwill gesture (up to £250 without further approval)."},
        {"h2": "5.2 Outpatient limit reached"},
        {"p": "Pay up to the remaining limit and tell the member how much benefit is left (usually nil) and when it resets."},
        {"h2": "5.3 Treatment differs from authorisation"},
        {"p": "Since July 2026 assessors must speak to the provider before declining. Where the change was clinically necessary on the day (for example, a diagnostic procedure that became therapeutic), amend the authorisation and pay. Only decline where the treatment would not have been eligible had it been requested."},
        {"h2": "5.4 Pend and counter-fraud referral"},
        {"bullets": ["Pend when information is missing; write to the provider the same day and follow up after 5 working days.",
                     "Refer to counter-fraud when: the invoice is altered, the same treatment is billed twice by different providers, the treatment date is before the policy start, or the member's bank details changed in the last 30 days."]},
        {"h1": "6. Service standards"},
        {"table": {"columns": ["Measure", "Standard", "Target"],
                   "rows": [["Provider invoices settled", "10 working days", "95%"],
                            ["Member reimbursements settled", "5 working days", "95%"],
                            ["Decision letters issued", "Same day as decision", "100%"],
                            ["Assessment accuracy (QA sample)", "No financial or letter error", "97%"]],
                   "caption": "Table 1: Claims service standards"}},
        {"p": "Current performance is reported monthly in the Operations MI library. For claims received in November 2026 (to 30/11) we decided {{sql:SELECT claims FROM claims_monthly WHERE month='2026-11'|int}} claims in an average of {{sql:SELECT avg_days_to_settle FROM claims_monthly WHERE month='2026-11'}} days."},
        {"h1": "7. Quality assurance"},
        {"p": "Team leaders check a 5% random sample of each assessor's decisions every month, plus 100% of declines for the first three months of a new assessor. Results feed into one-to-ones and the monthly QA summary."},
        {"h1": "8. Data protection"},
        {"p": "Claims contain special-category health data. Never email invoices or letters outside Halcyon or the MyTupa portal. Before any decision letter is emailed, check the email address against the member record (second check is mandatory after incident DPI-145)."},
    ]))

# 2 Pre-auth guidance ------------------------------------------------------------
items.append(item("clm-preauth-guidance", "docx", "Pre-authorisation Eligibility and Clinical Review Guide", "Pre-authorisation", "Procedure", "P018",
    "2025-02-03", "2026-09-15", version="3.1", approved_by="P017", review_date="2027-03-01",
    tags=["pre-authorisation", "clinical review", "same-day", "moratorium"],
    summary="Eligibility checks, clinical review triggers, the same-day service target and escalation rules for pre-authorisation advisers.",
    blocks=[
        {"h1": "1. What pre-authorisation is for"},
        {"p": "Members (or their provider) contact us before treatment so we can confirm it is covered, at which hospital, and whether the consultant is on the fee schedule. A clear, fast answer means members can book with confidence and avoid unexpected bills."},
        {"h1": "2. Service target"},
        {"callout": "Our target is to decide **80% of pre-authorisation requests on the same working day** they are received, and all requests within 2 working days unless we are waiting for information from the member's consultant.", "title": "Same-day target"},
        {"p": "Requests received after 17:00 count from the next working day. Urgent requests (treatment within 48 hours, suspected cancer, mental health crisis) are answered within 2 hours."},
        {"h1": "3. Eligibility checks (every request)"},
        {"numbered": ["Policy in force and premiums paid.",
                      "Underwriting: moratorium, full medical underwriting (FMU), continued personal medical exclusions (CPME) or medical history disregarded (MHD). For moratorium, ask about symptoms, treatment or advice in the five years before joining and whether the member has had two clear years since.",
                      "Is the condition acute? Chronic conditions are covered for diagnosis and acute flare-ups only.",
                      "Is the treatment covered by the cover level and within benefit limits (check outpatient limit remaining)?",
                      "Is the provider in the member's network tier and is the consultant on the fee schedule? If not, warn the member about a possible shortfall and offer alternatives."]},
        {"h1": "4. When to send for clinical review"},
        {"table": {"columns": ["Trigger", "Reviewer", "Target"],
                   "rows": [["Oncology: drugs, radiotherapy, new regimens", "Medical adviser (oncology fast-track for protocol regimens)", "Same day"],
                            ["Mental health: inpatient or more than 10 sessions", "Nurse adviser", "1 working day"],
                            ["Imaging over £1,000 or repeat imaging within 6 months", "Nurse adviser", "Same day"],
                            ["Treatment not clearly established under NICE guidance", "Medical adviser", "2 working days"],
                            ["Any request where the adviser is unsure", "Team leader, then nurse adviser", "Same day"]],
                   "caption": "Table 1: Clinical review triggers"}},
        {"h1": "5. Declines"},
        {"p": "Only a team leader or clinical reviewer can decline. Every decline must: give the specific reason in plain English; say what *is* covered or suggest an alternative; explain how to ask for a review and how to complain; and be checked for the correct recipient before it is sent."},
        {"h1": "6. Escalation"},
        {"bullets": ["Queue above 30 open requests at 12:00: team leader moves two Member Services advisers to the pre-authorisation queue.",
                     "Clinical review waiting more than 24 hours: escalate to the Head of Claims & Pre-authorisation.",
                     "Any member in distress or at risk: transfer to Nurse Line immediately."]},
    ]))

# 3 Recovery plan (Draft with comments) -------------------------------------------
items.append(item("clm-preauth-recovery-plan", "docx", "Pre-authorisation Same-day Recovery Plan", "Operations MI", "Plan", "P017",
    "2026-11-16", "2026-11-20", version="0.3", status="Draft", review_date="2027-01-31",
    tags=["pre-authorisation", "same-day", "recovery plan", "clinical review"],
    summary="Draft plan to bring same-day pre-authorisation decisions back to 75% by January 2027 and 80% by March 2027, after October fell to the lowest level since Halcyon went live.",
    blocks=[
        {"h1": "1. Summary"},
        {"p": "The share of pre-authorisation requests decided on the same working day fell from " + SQ("SELECT same_day_pct FROM preauth_monthly WHERE month='2026-07'") + "% in July to **" + OCT_SD + "** in October, against our target of 80%. November to date is " + NOV_SD + ". The main cause is the time taken for clinical review: the average wait rose from " + SQ("SELECT avg_clinical_review_hours FROM preauth_monthly WHERE month='2026-08'") + " hours in August to " + SQ("SELECT avg_clinical_review_hours FROM preauth_monthly WHERE month='2026-11'") + " hours in November.",
         "comment": {"by": "P010", "text": "Can we say how many members this affected in October, not just the percentage? The board will ask."}},
        {"h1": "2. Monthly performance"},
        {"table": {"sql": "SELECT month AS Month, requests AS Requests, authorised AS Authorised, declined AS Declined, pending AS Pending, clinical_reviews AS 'Clinical reviews', same_day_pct || '%' AS 'Same day', avg_turnaround_hours AS 'Avg hours', avg_clinical_review_hours AS 'Avg clinical review hours' FROM preauth_monthly ORDER BY month",
                   "caption": "Table 1: Pre-authorisation performance, June to November 2026 (source: Halcyon)"}},
        {"h1": "3. Causes"},
        {"bullets": ["Two of five clinical reviewer posts vacant since September; the medical adviser covers oncology only on Tuesdays and Thursdays.",
                     "More oncology and mental health requests from large corporate schemes, which always need clinical review.",
                     "Advisers on the phones all afternoon, so promised callbacks slip and members chase, creating more contacts.",
                     "Halcyon routes all requests over £1,000 to clinical review, even routine imaging."]},
        {"h1": "4. Actions"},
        {"actions": [{"action": "Recruit two nurse advisers (bank contracts as interim cover)", "owner": "P017", "due": "2026-12-18", "status": "In progress"},
                     {"action": "Oncology fast-track: nurse adviser authorises protocol regimens without waiting for the medical adviser", "owner": "P018", "due": "2026-11-19", "status": "Done"},
                     {"action": "Protected callback slots 10:00-11:00 and 15:00-16:00", "owner": "P018", "due": "2026-11-13", "status": "Done"},
                     {"action": "Raise Halcyon change request: routine imaging under £1,500 no longer routed to clinical review", "owner": "P010", "due": "2027-01-15", "status": "Open"},
                     {"action": "Weekly same-day figure in the Tuesday performance huddle", "owner": "P010", "due": "2026-11-03", "status": "Done"}]},
        {"h1": "5. Targets"},
        {"p": "75% same-day by the end of January 2027 and back to 80% by the end of March 2027. Average clinical review time below 48 hours by February.",
         "comment": [{"by": "P018", "text": "75% by January is tight if the nurse adviser posts aren't filled before Christmas. Suggest we say 72%."},
                     {"by": "P003", "text": "Keep 75%. Use agency clinical reviewers if needed - I'll approve the cost."}]},
        {"h1": "6. Risks"},
        {"bullets": ["Members delaying treatment or paying privately while waiting (Consumer Duty foreseeable harm).",
                     "More complaints about delays, which are already a FOS theme.",
                     "Harbourline Bank renewal: the broker has cited delays to oncology approvals."]},
    ]))

# 4 Operations dashboard ---------------------------------------------------------
items.append(item("clm-ops-dashboard-nov", "xlsx", "Insurance Operations Dashboard - November 2026", "Operations MI", "Report", "P017",
    "2026-11-30", tags=["MI", "dashboard", "pre-authorisation", "claims"],
    summary="Monthly pre-authorisation and claims performance for June to November 2026, from Halcyon.",
    sheets=[
        {"name": "README", "text": ["Insurance Operations dashboard - data to 30/11/2026 (November is a partial month for claims received).",
                                    "Source: Halcyon Policy & Claims nightly extract. Owner: Head of Claims & Pre-authorisation.",
                                    "Same-day target: 80% of pre-authorisation requests decided on the day received."]},
        {"name": "Pre-authorisation", "sql": "SELECT month AS Month, requests AS Requests, authorised AS Authorised, declined AS Declined, pending AS Pending, clinical_reviews AS ClinicalReviews, same_day_pct AS SameDayPct, avg_turnaround_hours AS AvgHours, avg_clinical_review_hours AS AvgClinicalReviewHours FROM preauth_monthly ORDER BY month",
         "chart": {"type": "line", "cat_col": "Month", "val_cols": ["SameDayPct"], "title": "Same-day decisions (%)"}},
        {"name": "Claims", "sql": "SELECT month AS Month, claims AS Claims, billed_gbp AS Billed, paid_gbp AS Paid, member_to_pay_gbp AS MemberToPay, declined AS Declined, part_paid AS PartPaid, pended_or_referred AS PendedOrReferred, avg_days_to_settle AS AvgDaysToSettle FROM claims_monthly ORDER BY month",
         "format": {"Billed": "gbp", "Paid": "gbp", "MemberToPay": "gbp"},
         "chart": {"type": "column", "cat_col": "Month", "val_cols": ["Paid"], "title": "Claims paid (£)"}},
        {"name": "By specialty (Nov)", "sql": "SELECT specialty AS Specialty, COUNT(*) AS Requests, SUM(clinical_review) AS ClinicalReview, ROUND(AVG(turnaround_hours),1) AS AvgHours, SUM(decision LIKE 'Declined%') AS Declined FROM pre_authorisations WHERE request_date LIKE '2026-11%' GROUP BY specialty ORDER BY Requests DESC"},
    ]))

# 5 Complaints procedure ---------------------------------------------------------
items.append(item("clm-complaints-procedure", "docx", "Complaints Handling Procedure (Insurance)", "Customer Relations", "Procedure", "P021",
    "2024-03-01", "2026-04-20", version="5.0", approved_by="P016", review_date="2027-04-01",
    tags=["complaints", "DISP", "FOS", "Consumer Duty"],
    summary="How Tupa Insurance records, investigates and responds to complaints under the FCA's DISP rules, including summary resolution, the 8-week final response and FOS referral rights.",
    blocks=[
        {"h1": "1. What counts as a complaint"},
        {"p": "Any expression of dissatisfaction, oral or written, justified or not, about our service or a financial service we provide, where the complainant says they have suffered (or may suffer) financial loss, distress or inconvenience. If in doubt, treat it as a complaint."},
        {"h1": "2. Timescales (DISP 1.6)"},
        {"table": {"columns": ["Stage", "Timescale", "What we send"],
                   "rows": [["Summary resolution", "By close of the third business day after receipt", "Summary resolution communication, including FOS rights"],
                            ["Acknowledgement", "Within 1 working day", "Acknowledgement with handler name and direct line"],
                            ["Holding response", "By week 4 and week 8 if not resolved", "Update with reasons and expected date"],
                            ["Final response", "Within 8 weeks of receipt", "Final response letter with FOS referral rights (6 months)"]],
                   "caption": "Table 1: Complaint timescales"}},
        {"h1": "3. Investigating"},
        {"numbered": ["Read the complaint and listen to call recordings; identify each point the complainant raises.",
                      "Check the policy wording, Halcyon notes and any pre-authorisation or claim decision.",
                      "Speak to the complainant if anything is unclear and agree what a good outcome looks like.",
                      "Decide each point: upheld, partially upheld or not upheld, with reasons.",
                      "Put things right: pay the claim or shortfall, correct records, and consider compensation for distress and inconvenience (usually £50-£300; over £300 needs Customer Relations Manager approval).",
                      "Record the root cause so Customer Relations can fix the underlying problem."]},
        {"h1": "4. Final response letters"},
        {"p": "Use plain English. Address each point. Explain what we have done to put things right. Include the standard FOS wording, the FOS leaflet link and the six-month time limit. If we have taken longer than 8 weeks, apologise and tell the complainant they can already go to the FOS."},
        {"h1": "5. Vulnerable customers"},
        {"p": "Record any vulnerability with consent. Offer a single point of contact, phone instead of letter, or a representative. Never close a complaint from a vulnerable customer by summary resolution without speaking to them."},
        {"h1": "6. Reporting"},
        {"p": "Customer Relations reports volumes, uphold rates, 8-week performance and root causes monthly to the Risk Committee and twice a year to the FCA (complaints return)."},
    ]))

# 6 Complaints RCA deck -----------------------------------------------------------
items.append(item("clm-complaints-rca-q3", "pptx", "Insurance Complaints Root Cause Analysis - Q3 2026", "Customer Relations", "Report", "P021",
    "2026-10-15", tags=["complaints", "root cause", "8 weeks", "FOS"],
    summary="Why insurance complaints missed the 8-week standard in June to August 2026, main themes and actions.",
    slides=[
        {"layout": "title", "title": "Insurance complaints: Q3 2026 root cause analysis", "subtitle": "Customer Relations | Risk Committee, 27/10/2026", "meta": "Rachel Hume, Customer Relations Manager"},
        {"layout": "kpis", "title": "Q3 at a glance",
         "kpis": [{"value": SQ("SELECT SUM(received) FROM complaints_monthly WHERE business='Insurance' AND month BETWEEN '2026-07' AND '2026-09'"), "label": "Complaints received Jul-Sep"},
                  {"value": SQ("SELECT within_8_weeks_pct FROM complaints_monthly WHERE business='Insurance' AND month='2026-08'") + "%", "label": "Closed within 8 weeks (Aug)"},
                  {"value": SQ("SELECT SUM(ombudsman_referrals) FROM complaints_monthly WHERE business='Insurance' AND month BETWEEN '2026-07' AND '2026-09'"), "label": "Referred to FOS"},
                  {"value": SQ("SELECT SUM(redress_gbp) FROM complaints_monthly WHERE business='Insurance' AND month BETWEEN '2026-07' AND '2026-09'|gbp"), "label": "Redress paid"}],
         "notes": "8-week performance dipped from June to August. Back to target from October."},
        {"layout": "chart", "title": "Closed within 8 weeks, by month",
         "chart": {"type": "line", "sql": "SELECT month, within_8_weeks_pct AS 'Within 8 weeks %' FROM complaints_monthly WHERE business='Insurance' AND month >= '2026-01' ORDER BY month"},
         "notes": "The dip lines up with the Halcyon 3.2 release in June, which broke the complaint diary reminders for six weeks, and with two handlers on long-term leave."},
        {"layout": "table", "title": "Complaints by category (last 12 months)",
         "table": {"sql": "SELECT category AS Category, COUNT(*) AS Received, SUM(outcome IN ('Upheld','Partially upheld')) AS 'Upheld or partly', SUM(escalated_to_ombudsman) AS 'To FOS' FROM complaints WHERE business='Insurance' AND received_date >= '2025-12-01' GROUP BY category ORDER BY Received DESC"}},
        {"layout": "bullets", "title": "Root causes",
         "bullets": ["Halcyon diary reminders failed after the June release: holding letters not sent at week 4",
                     "Two complaint handlers on long-term leave in July and August; no cover arranged",
                     "Shortfall complaints: members not warned at pre-authorisation that their consultant was off the fee schedule",
                     "Renewal premium complaints from longer-standing individual members (fair value concern)"],
         "notes": "Shortfall complaints are the most preventable. The pre-authorisation script now includes the fee schedule warning."},
        {"layout": "steps", "title": "Actions",
         "steps": [{"label": "Fixed", "text": "Halcyon diary reminders restored (release 3.2.4, 08/2026)"},
                   {"label": "Cover", "text": "Complaints cover rota with Member Services team leaders"},
                   {"label": "Prevent", "text": "Fee schedule warning mandatory at pre-authorisation"},
                   {"label": "Escalate", "text": "Renewal pricing for older members referred to Product Governance"}]},
    ]))

# 7 Vulnerable customers guide --------------------------------------------------
items.append(item("clm-vulnerable-customers", "docx", "Supporting Customers in Vulnerable Circumstances", "Member Services", "Guidance", "P021",
    "2025-05-12", "2026-03-02", version="2.0", approved_by="P016", review_date="2027-03-01",
    tags=["vulnerability", "Consumer Duty", "Member Services"],
    summary="Practical guidance for Member Services, claims and pre-authorisation staff on recognising and recording vulnerability and adapting service.",
    blocks=[
        {"h1": "Why this matters"},
        {"p": "Many of our members contact us when they are ill, worried or grieving. Under the FCA's Consumer Duty we must make sure customers in vulnerable circumstances get outcomes as good as other customers. Vulnerability can be temporary or permanent."},
        {"h1": "The four drivers (FCA)"},
        {"table": {"columns": ["Driver", "Examples we see", "What to do"],
                   "rows": [["Health", "Cancer diagnosis, mental health crisis, hearing impairment", "Offer Nurse Line, a named contact, text relay or email"],
                            ["Life events", "Bereavement, job loss, caring responsibilities", "Use the bereavement script; pause chasers; don't ask for documents twice"],
                            ["Resilience", "Low savings, struggling with a shortfall or excess", "Explain payment options; check if a goodwill payment applies"],
                            ["Capability", "Low digital skills, language barriers", "Offer phone and post; use plain English; interpreter service"]]}},
        {"h1": "Recording vulnerability"},
        {"p": "With the member's consent, add a vulnerability flag in Halcyon with a short, factual note (no diagnosis unless needed to help). Flags are reviewed after 12 months. Current flagged members on the policy file: " + SQ("SELECT COUNT(*) FROM members WHERE vulnerability <> 'None'|int") + "."},
        {"h1": "If someone is at risk"},
        {"callout": "If a member says they may harm themselves, stay on the line, transfer to Nurse Line and tell your team leader. For emails, call the member straight away. Never leave it to the next day.", "title": "Risk to life"},
    ]))

# 8 R5 knowledge article with real member data ------------------------------------
R5 = "CL-26-30009-1"
items.append(item("clm-kb-shortfalls", "docx", "Knowledge Article KA-112: Explaining Shortfalls to Members", "Member Services", "Guidance", "P020",
    "2026-07-20", "2026-08-03", version="1.1", approved_by="P018", classification="Internal",
    tags=["knowledge article", "shortfall", "fee schedule", "worked example"],
    summary="How to explain a consultant shortfall to a member, with a worked example from a real claim.",
    blocks=[
        {"h1": "When to use this article"},
        {"p": "Use when a member calls or emails about a bill from their consultant or hospital after we have paid part of a claim because the fee was above our fee schedule."},
        {"h1": "Key messages"},
        {"bullets": ["We pay consultants up to our fee schedule. Consultants can charge more; the difference is the shortfall.",
                     "We tell members at pre-authorisation if the consultant is not on the schedule. Check Halcyon notes to see if this happened.",
                     "If we did not warn the member, refer to a team leader: we may pay the shortfall as a goodwill gesture.",
                     "The member can ask the consultant to reduce the bill to the schedule; many will."]},
        {"h1": "Worked example (real claim from July)"},
        {"p": "I took this example from a call I handled, so it's realistic:"},
        {"kv": [["Member", SQ(f"SELECT first_name || ' ' || last_name FROM claims WHERE claim_id='{R5}'")],
                ["Membership number", SQ(f"SELECT member_id FROM claims WHERE claim_id='{R5}'")],
                ["Date of birth", SQ(f"SELECT m.date_of_birth FROM claims c JOIN members m USING(member_id) WHERE claim_id='{R5}'|date")],
                ["Postcode", SQ(f"SELECT m.postcode FROM claims c JOIN members m USING(member_id) WHERE claim_id='{R5}'")],
                ["Claim", R5],
                ["Treatment", SQ(f"SELECT treatment || ' at ' || provider_name FROM claims WHERE claim_id='{R5}'")],
                ["Billed", SQ(f"SELECT amount_billed_gbp FROM claims WHERE claim_id='{R5}'|gbp2")],
                ["We paid", SQ(f"SELECT amount_paid_gbp FROM claims WHERE claim_id='{R5}'|gbp2")],
                ["Member to pay (shortfall + excess)", SQ(f"SELECT member_to_pay_gbp FROM claims WHERE claim_id='{R5}'|gbp2")]]},
        {"p": "She was very upset because she is waiting for results about a lump and didn't expect a bill. I explained the excess and the fee schedule and she was OK in the end."},
        {"h1": "Suggested wording"},
        {"quote": "Your consultant charged more than our fee schedule for this scan. We've paid up to the schedule, less your excess. The difference is called a shortfall. You can ask the hospital to reduce the bill to our schedule, and I can send you a letter that explains our rates to help with that."},
    ]))

# 9 Mailbox procedure ------------------------------------------------------------
MATRIX = [
    ["Pre-authorisation request", "Urgent", "Pre-authorisation team (Lewis Grant)", "Within 2 hours"],
    ["Pre-authorisation extension / oncology query", "High", "Pre-authorisation team", "Same working day"],
    ["Welfare concern (risk to life)", "Urgent", "Nurse Line - call the member now", "Immediately"],
    ["Data breach (misdirected letter or email)", "Urgent/High", "Data Protection Officer", "Same day (72-hour ICO clock)"],
    ["Complaint", "High", "Customer Relations", "Acknowledge in 1 working day; final response in 8 weeks"],
    ["Complaint escalation (DISP deadline near or passed)", "High", "Customer Relations Manager", "Same day"],
    ["Bereavement / policy cancellation", "High", "Member Services (bereavement script)", "1 working day"],
    ["Payment details change", "High", "Member Services - verify by phone first", "1 working day"],
    ["Phishing / suspicious", "High", "IT & Information Security (Report Phishing)", "Same day"],
    ["Possible fraud", "High", "Head of Claims (counter-fraud referral)", "2 working days"],
    ["New claim (reimbursement) / claim query", "Medium/Low", "Claims assessors", "5 working days"],
    ["Payment or provider invoice query", "Medium", "Head of Claims & Pre-authorisation", "5 working days"],
    ["Subject access request / third-party request", "Medium", "Data Protection Officer", "1 calendar month"],
    ["Policy query / policy change", "Low", "Member Services", "3 working days"],
    ["Compliment", "Low", "Customer Relations (share with team)", "5 working days"],
    ["Digital support", "Low", "Digital support team", "3 working days"],
    ["Auto-reply / newsletter", "Low", "No action - file", "None"],
]
items.append(item("clm-mailbox-procedure", "docx", "Member Services Mailbox Triage Procedure", "Member Services", "Procedure", "P018",
    "2025-06-02", "2026-10-06", version="2.3", approved_by="P017", review_date="2027-04-01",
    tags=["mailbox", "triage", "SLA", "routing"],
    summary="How the memberservices@ shared mailbox is triaged: categories, priorities, routing, SLAs and red flags.",
    blocks=[
        {"h1": "1. Purpose"},
        {"p": "memberservices@tupahealthcare.co.uk receives emails from members, their representatives, providers and solicitors. This procedure makes sure every email is categorised, prioritised and routed within 2 working hours of arrival (09:00-17:00) and that nothing urgent waits in the queue."},
        {"h1": "2. Triage steps"},
        {"numbered": ["Read the whole email, including any earlier messages in the thread.",
                      "Check red flags first (section 4).",
                      "Choose a category from the routing matrix and set the priority.",
                      "Move the email to the owner's folder and add the category in Outlook.",
                      "If personal or health data needs to go to another team, forward inside Tupa only, never to a personal mailbox, and delete attachments that should be in Halcyon once uploaded."]},
        {"h1": "3. Routing matrix"},
        {"table": {"columns": ["Category", "Priority", "Route to", "SLA"], "rows": MATRIX, "caption": "Table 1: Member Services routing matrix"}},
        {"h1": "4. Red flags - act now"},
        {"bullets": ["Any mention of self-harm, suicide or being unable to cope: call the member and transfer to Nurse Line.",
                     "Someone has received another person's letter or email: DPO the same day.",
                     "A complaint older than 8 weeks without a final response: Customer Relations Manager today.",
                     "Requests to change bank details by email: verify by phone using the number on file before any change.",
                     "Emails asking you to log in, verify a payment account or open an unexpected attachment: Report Phishing, do not click.",
                     "Third parties (solicitors, MPs, family) asking for information: check written authority before disclosing anything."]},
        {"h1": "5. Vulnerability"},
        {"p": "Flag any email mentioning bereavement, a serious diagnosis, money worries or difficulty using digital channels, and follow the *Supporting Customers in Vulnerable Circumstances* guide."},
        {"h1": "6. Quality checks"},
        {"p": "The team leader samples 10 triaged emails a week. Target: 95% correct category and priority."},
    ]))

# 10 Bereavement script ------------------------------------------------------------
items.append(item("clm-bereavement-script", "docx", "Bereavement Call and Email Guide", "Member Services", "Guidance", "P020",
    "2025-09-08", "2026-02-10", version="1.2", approved_by="P018", tags=["bereavement", "vulnerability", "script"],
    summary="What to say and do when a member's family tells us a member has died.",
    blocks=[
        {"h1": "Before you respond"},
        {"p": "Take a moment. The person contacting us may be grieving and may not know the policy details. Use the member's name and avoid jargon such as 'deceased policyholder'."},
        {"h1": "What to say"},
        {"quote": "I'm very sorry for your loss. Thank you for letting us know. I'll take care of the policy for you and make sure nobody else contacts you about it."},
        {"h1": "What to do"},
        {"numbered": ["Record the date of death and the caller's name and relationship. Ask for a death certificate only if a refund is due over £500.",
                      "Stop all direct debits and renewal communications the same day.",
                      "If there are dependants on the policy, explain they can continue their cover without new medical underwriting.",
                      "Calculate any premium refund from the date of death; pay to the estate's nominated account after phone verification.",
                      "Settle any outstanding claims; tell the caller if any bills are still due.",
                      "Add a bereavement flag in Halcyon so letters are suppressed."]},
        {"h1": "Emails"},
        {"p": "Reply within 1 working day. Offer a call at a time that suits them. Do not send standard cancellation letters."},
    ]))

# 11 FOS tracker (messy) -----------------------------------------------------------
items.append(item("clm-fos-tracker", "xlsx", "FOS Referrals Tracker (export from old complaints log)", "Customer Relations", "Report", "P022",
    "2026-11-02", "2026-11-25", status="Under review", classification="Confidential",
    tags=["FOS", "complaints", "export", "clean-up"],
    summary="Export of complaints referred to, or eligible for, the Financial Ombudsman Service. Exported from the old complaints log and not yet cleaned.",
    sheets=[
        {"name": "README", "text": ["Exported from the legacy complaints log on 02/11/2026 by Ben Carter.",
                                    "Known problems: mixed date formats, duplicates from the double import in September, blank outcomes.",
                                    "Clean copy needed for the FCA complaints return (due January)."]},
        {"name": "FOS log", "messy": True,
         "sql": "SELECT complaint_id AS Ref, received_date AS Received, complainant_name AS Complainant, category AS Category, final_response_date AS FinalResponse, outcome AS Outcome, redress_gbp AS Redress, CASE escalated_to_ombudsman WHEN 1 THEN 'Yes' ELSE 'No' END AS ReferredToFOS, ombudsman_outcome AS FOSOutcome, handler AS Handler FROM complaints WHERE business='Insurance' AND (escalated_to_ombudsman=1 OR outcome IN ('Not upheld','Partially upheld')) AND received_date >= '2025-12-01' ORDER BY received_date"},
    ]))

# 12 Decline letter template --------------------------------------------------------
items.append(item("clm-decline-letter-template", "docx", "Template - Pre-authorisation Decline Letter", "Pre-authorisation", "Template", "P018",
    "2025-02-03", "2026-07-14", version="2.1", approved_by="P016", tags=["template", "decline", "letter"],
    summary="Approved template for pre-authorisation decline letters, with mandatory sections and plain-English reason wording.",
    doc_control=False,
    blocks=[
        {"p": "[Member name]\n[Address or email]"},
        {"p": "Membership number: [TMxxxxxxx]    Our reference: [PA-xx-xxxxx]    Date: [DD/MM/YYYY]"},
        {"p": "Dear [Member name],"},
        {"h2": "Your request for [treatment]"},
        {"p": "Thank you for contacting us about [treatment] with [consultant] at [hospital]. I'm sorry to tell you that we are not able to cover this treatment under your policy."},
        {"h2": "Why we can't cover it"},
        {"p": "[Choose ONE approved reason paragraph: pre-existing condition / chronic condition / not covered by your cover level / not established as effective under NICE guidance. Add the specific facts.]"},
        {"h2": "What is covered"},
        {"p": "[Say what is covered or suggest an alternative. Never leave this section out.]"},
        {"h2": "If you disagree"},
        {"p": "You can ask us to review this decision by sending us more information from your consultant or GP. You can also make a complaint by phone, email or letter. If you are not happy with our final response, you can refer your complaint to the Financial Ombudsman Service."},
        {"p": "Yours sincerely,\n\n[Name]\nPre-authorisation Team, Tupa Insurance"},
        {"callout": "Before sending: check the recipient's name and email address against Halcyon (second check). Mark the email 'Confidential - health information'.", "title": "Mandatory check"},
    ]))

# 13 Page: pre-auth FAQ -------------------------------------------------------------
items.append({"id": "clm-page-preauth-faq", "type": "page", "site": SITE, "title": "Pre-authorisation FAQs", "author": "P018", "created": "2026-09-22",
    "summary": "Answers to the questions colleagues ask most about pre-authorisation: what needs it, how long it takes and what to tell members.",
    "blocks": [
        {"h2": "What needs pre-authorisation?"},
        {"p": "All inpatient and day-patient treatment, all mental health treatment, cancer treatment, and any scan or test over £400. Physio within the member's outpatient limit does not."},
        {"h2": "How quickly do we decide?"},
        {"p": "Our target is 80% of requests decided the same working day. In October we managed " + OCT_SD + ", mainly because of the time clinical review is taking. Urgent requests (treatment within 48 hours, suspected cancer, mental health crisis) must be answered within 2 hours."},
        {"h2": "Which requests go to clinical review?"},
        {"bullets": ["Oncology drugs and radiotherapy (fast-track for standard protocol regimens since 19/11/2026)",
                     "Mental health inpatient care or more than 10 sessions",
                     "Imaging over £1,000 or repeat imaging",
                     "Anything not clearly supported by NICE guidance"]},
        {"h2": "The consultant isn't on the fee schedule. What do I say?"},
        {"p": "Warn the member that they may have to pay a shortfall and offer two consultants on the schedule at a network hospital. Record that you gave the warning in Halcyon. Shortfall complaints are one of our biggest preventable complaint types."},
        {"h2": "Can I decline a request?"},
        {"p": "No. Only team leaders and clinical reviewers can decline. Use the approved decline letter template and do the second email check before sending."},
        {"h2": "Who do I ask?"},
        {"p": "Your team leader, or post in the Pre-authorisation channel in Teams."},
    ]})

# 14 Scan: third-party authority form ----------------------------------------------
items.append(item("clm-scan-third-party-authority", "scan", "Signed third-party authority form - Evans", "Member Services", "Form", "P020",
    "2026-11-26", classification="Confidential", format="pdf", quality="good", letterhead=True, show_title=True,
    summary="Scanned signed authority allowing an MP's office to act for a member about a declined pre-authorisation.",
    blocks=[
        {"h2": "Authority for a third party to act on my behalf"},
        {"form": [["Member name", "Andrew Evans"], ["Membership number", "TM4100355"], ["Third party", "Office of the MP for Wyvern Vale"],
                  ["Matter", "Pre-authorisation PA-26-31344 (cancer drug)"], ["Valid until", "31/03/2027"]], "ink": "blue"},
        {"checks": [["I agree Tupa can discuss my health information with the named third party for this matter only", True],
                    ["I agree Tupa can send copies of letters to the third party", True],
                    ["The third party may make decisions on my behalf", False]]},
        {"hand": "Signed: A. Evans    Date: 24/11/2026", "ink": "blue"},
        {"stamp": "Received", "date": "2026-11-26"},
        {"hand": "Checked against Halcyon - ok to discuss PA only. SB", "ink": "red"},
    ]))

# 15 Whiteboard -------------------------------------------------------------------
items.append(item("clm-huddle-whiteboard", "image", "Whiteboard - pre-auth huddle 24/11", "Operations MI", "Photo", "P018",
    "2026-11-24", kind="whiteboard", heading="Pre-auth huddle - Tue 24/11",
    summary="Photo of the pre-authorisation team whiteboard: backlog, actions and blockers.",
    columns=[{"heading": "Queue", "items": ["Open requests: " + SQ("SELECT pending FROM preauth_monthly WHERE month='2026-11'"), "Waiting clinical review: 9", "Oldest: 4 days (MH inpatient)", "!Same-day Oct " + OCT_SD]},
             {"heading": "Done", "items": ["~Callback slots 10-11 & 3-4", "~Oncology fast-track live 19/11", "Second email check on all declines"]},
             {"heading": "Blockers", "items": ["2 nurse adviser posts vacant", "!Halcyon routes all imaging >£1k to review", "Dr Rao Tue/Thu only"]}],
    footer="Owner: LG - next huddle Tue 01/12"))

# 16 QA sample --------------------------------------------------------------------
items.append(item("clm-qa-sample-nov", "xlsx", "Claims QA Sample - November 2026", "Claims Procedures", "Report", "P017",
    "2026-11-27", classification="Confidential", tags=["QA", "claims", "assessors"],
    summary="Volumes by assessor for November and the results of the monthly 5% quality sample.",
    sheets=[
        {"name": "Volumes", "sql": "SELECT assessor AS Assessor, COUNT(*) AS Decisions, SUM(decision LIKE 'Paid in part%') AS PartPaid, SUM(decision LIKE 'Declined%') AS Declined, SUM(decision LIKE 'Pended%' OR decision LIKE 'Referred%') AS PendedReferred, ROUND(AVG(days_to_settle),1) AS AvgDaysToSettle FROM claims WHERE decision_date LIKE '2026-11%' GROUP BY assessor ORDER BY assessor"},
        {"name": "QA results", "columns": ["Assessor", "Sampled", "Errors", "Error type", "Accuracy"],
         "rows": [["Callum Reed", 4, 0, "", "=1-C2/B2"], ["Joanne Pryce", 4, 0, "", "=1-C3/B3"],
                  ["Megan Clarke", 8, 1, "Excess applied twice in same policy year", "=1-C4/B4"],
                  ["Priya Nair", 4, 0, "", "=1-C5/B5"], ["Shannon Doyle", 3, 1, "Shortfall letter missing fee schedule wording", "=1-C6/B6"],
                  ["Tariq Hussain", 4, 0, "", "=1-C7/B7"]],
         "format": {"Accuracy": "pct"}},
        {"name": "Notes", "text": ["Megan Clarke is in her first six months, so 100% of her declines and a double sample are checked.",
                                   "Target accuracy 97%. Both errors corrected and fed back in one-to-ones."]},
    ]))

# ---------------------------------------------------------------- SERIES
CLAIM_SQL = """SELECT c.*, strftime('%d/%m/%Y', c.decision_date) AS decision_uk, strftime('%d/%m/%Y', c.treatment_date) AS treatment_uk, printf('£%.2f', c.amount_billed_gbp) AS billed_txt, printf('£%.2f', c.excess_applied_gbp) AS excess_txt, printf('£%.2f', c.amount_paid_gbp) AS paid_txt, printf('£%.2f', c.member_to_pay_gbp) AS topay_txt, m.postcode, m.email AS member_email, m.contact_preference, m.vulnerability, p.product_name,
 CASE WHEN c.decision LIKE 'Declined%' THEN 'We are not able to pay this claim' WHEN c.decision LIKE '%outpatient limit%' THEN 'We have paid part of this claim: your outpatient limit has been reached' ELSE 'We have paid part of this claim: the fee is above our schedule' END AS headline,
 CASE WHEN c.decision LIKE 'Declined%' THEN 'The invoice is for ' || c.treatment || ', which is different from the treatment we authorised under ' || c.preauth_id || '. We contacted ' || c.provider_name || ' before making this decision and they could not confirm that the change was clinically necessary on the day. The treatment invoiced would not have been eligible had it been requested in advance, so we cannot pay it.'
      WHEN c.decision LIKE '%outpatient limit%' THEN 'Your policy includes outpatient cover up to an annual limit. This invoice took you over that limit, so we have paid up to the limit and the remaining amount is yours to pay. Your outpatient benefit resets on your next policy anniversary.'
      ELSE c.consultant || ' charged more than our fee schedule for this treatment. We pay consultants up to the schedule; the difference is called a shortfall and is payable by you. You can ask the consultant to reduce the fee to our schedule, and many do. This letter can help with that request.' END AS reason_text,
 CASE WHEN c.excess_applied_gbp > 0 THEN 'Your policy excess of ' || printf('£%.2f', c.excess_applied_gbp) || ' has been applied to this claim. You only pay your excess once each policy year.' ELSE 'No excess was applied to this claim.' END AS excess_text,
 CASE WHEN m.vulnerability <> 'None' THEN 'If you would like to talk this through, please call your named contact in Member Services on 0113 496 0750 and we will call you back at a time that suits you.' ELSE 'If you have any questions, call Member Services on 0113 496 0750 or message us in the MyTupa app.' END AS contact_text
FROM claims c JOIN members m USING(member_id) JOIN products p ON p.product_code = c.product_code
WHERE (c.decision LIKE 'Declined%' OR c.decision LIKE 'Paid in part%') AND c.decision_date >= '2026-11-10' ORDER BY c.decision_date, c.claim_id"""

items.append({"id": "clm-decision-letters", "type": "series", "site": SITE, "library": "Claim Decisions", "folder": "2026-11",
    "sql": CLAIM_SQL, "filename": "Claim decision letter - {{row.claim_id}} {{row.last_name}}",
    "author": "P019", "classification": "Confidential", "category": "Letter",
    "template": {"type": "pdf", "title": "Claim decision - {{row.claim_id}}", "created": "{{row.decision_date}}", "modified": "{{row.decision_date}}",
                 "doc_control": False, "summary": "{{row.decision}} letter to {{row.first_name}} {{row.last_name}} for {{row.treatment}}.",
                 "blocks": [
                     {"p": "{{row.first_name}} {{row.last_name}}\nPostcode {{row.postcode}}\nSent by: {{row.contact_preference}}"},
                     {"kv": [["Membership number", "{{row.member_id}}"], ["Policy", "{{row.product_name}}"], ["Claim reference", "{{row.claim_id}}"],
                             ["Pre-authorisation", "{{row.preauth_id}}"], ["Date of decision", "{{row.decision_uk}}"]]},
                     {"p": "Dear {{row.first_name}} {{row.last_name}},"},
                     {"h2": "{{row.headline}}"},
                     {"p": "We have assessed the invoice from {{row.provider_name}} for **{{row.treatment}}** ({{row.invoice_type}}) on {{row.treatment_uk}}."},
                     {"table": {"columns": ["", "Amount"], "rows": [["Amount billed", "{{row.billed_txt}}"], ["Excess applied", "{{row.excess_txt}}"],
                                                                     ["Paid by Tupa", "{{row.paid_txt}}"], ["Amount for you to pay", "{{row.topay_txt}}"]],
                                "caption": "How we worked this out"}},
                     {"h2": "Why"}, {"p": "{{row.reason_text}}"}, {"p": "{{row.excess_text}}"},
                     {"h2": "Other invoices for this treatment"},
                     {"table": {"sql": "SELECT claim_id AS Claim, invoice_type AS Invoice, strftime('%d/%m/%Y', treatment_date) AS Date, printf('£%.2f', amount_billed_gbp) AS Billed, printf('£%.2f', amount_paid_gbp) AS Paid, decision AS Decision FROM claims WHERE preauth_id='{{row.preauth_id}}' ORDER BY claim_id"}},
                     {"h2": "If you disagree"},
                     {"p": "You can ask us to look again if you have more information, for example a letter from your consultant. You can also complain by phone, email or letter. If you are not happy with our final response, you can refer your complaint to the Financial Ombudsman Service, free of charge."},
                     {"p": "{{row.contact_text}}"},
                     {"p": "Yours sincerely,\n\n{{row.assessor}}\nClaims Assessor, Tupa Insurance"}]}})

PA_SQL = """SELECT p.*, strftime('%d/%m/%Y', p.request_date) AS request_uk, m.postcode, m.contact_preference, pr.product_name,
 CASE p.decision WHEN 'Declined - pre-existing condition' THEN 'Your policy will cover this condition once you have had two continuous years since joining without symptoms, treatment or advice for it. We can look again if your circumstances change. Diagnostic tests for a new, unrelated symptom would be considered separately.'
  WHEN 'Declined - chronic condition' THEN 'We can still cover diagnosis and treatment of an acute flare-up that is likely to respond quickly to treatment. Please ask your GP or consultant to contact us if your condition flares up.'
  WHEN 'Declined - not covered by policy' THEN 'Your benefit table lists the treatments included. You may be able to upgrade your cover at renewal; Member Services can explain the options and the cost.'
  ELSE 'Our clinical team has suggested an alternative that is covered. Please ask ' || p.consultant || ' to contact our pre-authorisation team on 0113 496 0760 to discuss it.' END AS next_steps,
 CASE WHEN p.vulnerability <> 'None' OR p.specialty IN ('Oncology','Mental health') THEN 'We know this may be a worrying time. Our Nurse Line is open 24 hours a day on 0113 496 0799 if you would like to talk to a nurse.' ELSE '' END AS support_text,
 CASE WHEN p.clinical_review = 1 THEN 'This decision was made after review by ' || COALESCE(p.clinical_reviewer, 'our clinical team') || '.' ELSE 'This decision was made by the pre-authorisation team leader.' END AS review_text
FROM pre_authorisations p JOIN members m USING(member_id) JOIN products pr ON pr.product_code = p.product_code
WHERE p.decision LIKE 'Declined%' AND p.request_date >= '2026-10-26' ORDER BY p.request_date, p.preauth_id"""

items.append({"id": "clm-preauth-declines", "type": "series", "site": SITE, "library": "Pre-authorisation", "folder": "Decline letters/2026",
    "sql": PA_SQL, "filename": "Pre-authorisation decline - {{row.preauth_id}} {{row.last_name}}",
    "author": "P018", "classification": "Confidential", "category": "Letter",
    "template": {"type": "docx", "title": "Pre-authorisation decision - {{row.preauth_id}}", "created": "{{row.request_date}}", "modified": "{{row.request_date}}",
                 "doc_control": False, "summary": "{{row.decision}}: {{row.treatment}} for {{row.first_name}} {{row.last_name}}.",
                 "blocks": [
                     {"p": "{{row.first_name}} {{row.last_name}}\nPostcode {{row.postcode}}\nSent by: {{row.contact_preference}}"},
                     {"kv": [["Membership number", "{{row.member_id}}"], ["Policy", "{{row.product_name}} ({{row.underwriting}} underwriting)"],
                             ["Our reference", "{{row.preauth_id}}"], ["Requested", "{{row.request_uk}} via {{row.channel}}"],
                             ["Treatment", "{{row.treatment}} ({{row.setting}})"], ["Consultant and hospital", "{{row.consultant}}, {{row.provider_name}}"]]},
                     {"p": "Dear {{row.first_name}} {{row.last_name}},"},
                     {"h2": "Your request for {{row.treatment}}"},
                     {"p": "Thank you for contacting us. I'm sorry to tell you that we are not able to cover this treatment under your policy. Our decision: **{{row.decision}}**."},
                     {"h2": "Why we can't cover it"}, {"p": "{{row.decision_reason}}"}, {"p": "{{row.review_text}}"},
                     {"h2": "What you can do next"}, {"p": "{{row.next_steps}}"}, {"p": "{{row.support_text}}"},
                     {"h2": "Your other requests this year"},
                     {"table": {"sql": "SELECT preauth_id AS Reference, strftime('%d/%m/%Y', request_date) AS Requested, specialty AS Specialty, treatment AS Treatment, decision AS Decision FROM pre_authorisations WHERE member_id='{{row.member_id}}' AND request_date >= '2026-01-01' ORDER BY request_date"}},
                     {"h2": "If you disagree"},
                     {"p": "You can ask for a review by sending us a report from your consultant or GP. You can also complain by phone, email or letter, and if you are not happy with our final response you can refer your complaint to the Financial Ombudsman Service."},
                     {"p": "Yours sincerely,\n\n{{row.handled_by}}\nPre-authorisation Team, Tupa Insurance"}]}})

FRL_SQL = """SELECT c.*, strftime('%d/%m/%Y', c.received_date) AS received_uk, strftime('%d/%m/%Y', c.final_response_date) AS frl_uk, COALESCE(pr.product_name, 'Tupa policy') AS product_name,
 CASE c.outcome WHEN 'Upheld' THEN 'I have upheld your complaint.' WHEN 'Partially upheld' THEN 'I have partly upheld your complaint.' ELSE 'I have not upheld your complaint.' END AS outcome_text,
 CASE c.outcome WHEN 'Not upheld' THEN 'Having reviewed your policy, our records and call recordings, I am satisfied that we applied your policy terms correctly and explained them fairly. I appreciate this is not the answer you hoped for.'
  ELSE 'I am sorry that we got this wrong. ' || CASE WHEN c.redress_gbp > 0 THEN 'To put things right we have paid ' || printf('£%.2f', c.redress_gbp) || ', which includes an amount for the distress and inconvenience caused.' ELSE 'We have corrected our records and fed your experience back to the team involved.' END END AS putting_right,
 CASE WHEN c.within_8_weeks = 0 THEN 'I am also sorry that it has taken us more than eight weeks to send you this final response. You were entitled to refer your complaint to the Financial Ombudsman Service once eight weeks had passed, and you can still do so.' ELSE '' END AS delay_text,
 CASE c.root_cause WHEN 'Unclear communication' THEN 'Our explanation was not as clear as it should have been.' WHEN 'Process not followed' THEN 'Our usual process was not followed in your case.' WHEN 'System error' THEN 'A system error contributed to what happened.' WHEN 'Policy wording unclear' THEN 'Our policy wording on this point could be clearer, and we have referred it to our product team.' WHEN 'Third-party provider error' THEN 'An error by the hospital or consultant contributed to what happened.' WHEN 'Staffing / capacity' THEN 'Delays in our team contributed to what happened.' ELSE 'We did not find a failing in how your case was handled.' END AS cause_text,
 CASE WHEN c.vulnerable_customer = 1 THEN 'Your named contact will stay the same if you need to talk to us about this again.' ELSE '' END AS vuln_text
FROM complaints c LEFT JOIN products pr ON pr.product_code = c.product_code
WHERE c.business='Insurance' AND c.final_response_date >= '2026-10-01' AND c.outcome NOT LIKE 'Resolved%' ORDER BY c.final_response_date, c.complaint_id"""

items.append({"id": "clm-final-responses", "type": "series", "site": SITE, "library": "Customer Relations", "folder": "Final responses/2026",
    "sql": FRL_SQL, "filename": "Final response - {{row.complaint_id}} {{row.complainant_name}}",
    "author": "P021", "classification": "Confidential", "category": "Letter",
    "template": {"type": "docx", "title": "Final response to your complaint - {{row.complaint_id}}", "created": "{{row.final_response_date}}", "modified": "{{row.final_response_date}}",
                 "doc_control": False, "summary": "{{row.outcome}} final response on a {{row.category}} complaint from {{row.complainant_name}}.",
                 "blocks": [
                     {"p": "{{row.complainant_name}}\nMembership number {{row.member_id}}"},
                     {"kv": [["Complaint reference", "{{row.complaint_id}}"], ["Received", "{{row.received_uk}} by {{row.channel}}"],
                             ["Policy", "{{row.product_name}}"], ["Complaint about", "{{row.category}}"], ["Date of this letter", "{{row.frl_uk}}"]]},
                     {"p": "Dear {{row.complainant_name}},"},
                     {"p": "Thank you for raising your concerns with us, and for your patience while I looked into them. This is our final response to your complaint."},
                     {"h2": "Your complaint"}, {"p": "{{row.summary}}"},
                     {"h2": "My decision"}, {"p": "**{{row.outcome_text}}** {{row.cause_text}}"}, {"p": "{{row.putting_right}}"}, {"p": "{{row.delay_text}}"},
                     {"h2": "Your recent dealings with us"},
                     {"table": {"sql": "SELECT preauth_id AS Reference, strftime('%d/%m/%Y', request_date) AS Date, treatment AS Treatment, decision AS Decision FROM pre_authorisations WHERE member_id='{{row.member_id}}' ORDER BY request_date DESC LIMIT 5"}},
                     {"h2": "If you are still unhappy"},
                     {"p": "If you are not satisfied with this response, you can refer your complaint to the **Financial Ombudsman Service**, free of charge. You must do so within six months of the date of this letter. If you do not refer your complaint in time, the Ombudsman will not have our permission to consider it and so will only be able to do so in very limited circumstances, for example if it believes the delay was the result of exceptional circumstances."},
                     {"kv": [["Website", "www.financial-ombudsman.org.uk"], ["Phone", "0800 023 4567"], ["Address", "Financial Ombudsman Service, Exchange Tower, London E14 9SR"]]},
                     {"p": "{{row.vuln_text}}"},
                     {"p": "Yours sincerely,\n\n{{row.handler}}\nCustomer Relations, Tupa Insurance"}]}})

# ---------------------------------------------------------------- FACTS
facts = [
    {"id": "clm_same_day_oct", "category": "Insurance operations", "question": "What share of pre-authorisation requests in October 2026 were decided on the same day?",
     "sql": "SELECT same_day_pct/100.0 FROM preauth_monthly WHERE month='2026-10'", "format": "pct", "sources": ["preauth_monthly", "clm-preauth-recovery-plan", "clm-ops-dashboard-nov"]},
    {"id": "clm_same_day_target", "category": "Insurance operations", "question": "What is the same-day pre-authorisation target?",
     "answer": "80% of requests decided on the same working day (urgent requests within 2 hours)", "sources": ["clm-preauth-guidance", "clm-page-preauth-faq"]},
    {"id": "clm_clin_review_hours_nov", "category": "Insurance operations", "question": "What was the average clinical review time for pre-authorisations in November 2026 (hours)?",
     "sql": "SELECT avg_clinical_review_hours FROM preauth_monthly WHERE month='2026-11'", "format": "num", "sources": ["preauth_monthly", "clm-preauth-recovery-plan"]},
    {"id": "clm_pending_nov", "category": "Insurance operations", "question": "How many November 2026 pre-authorisation requests were still pending at 30/11/2026?",
     "sql": "SELECT pending FROM preauth_monthly WHERE month='2026-11'", "format": "int", "sources": ["preauth_monthly"]},
    {"id": "clm_declined_oct", "category": "Insurance operations", "question": "How many pre-authorisation requests were declined in October 2026?",
     "sql": "SELECT declined FROM preauth_monthly WHERE month='2026-10'", "format": "int", "sources": ["preauth_monthly"]},
    {"id": "clm_claims_paid_nov", "category": "Claims", "question": "How much did Tupa pay on claims received in November 2026?",
     "sql": "SELECT paid_gbp FROM claims_monthly WHERE month='2026-11'", "format": "gbp", "sources": ["claims_monthly", "clm-ops-dashboard-nov"]},
    {"id": "clm_member_to_pay_nov", "category": "Claims", "question": "How much did members have to pay themselves (shortfalls, excess, limits) on claims received in November 2026?",
     "sql": "SELECT member_to_pay_gbp FROM claims_monthly WHERE month='2026-11'", "format": "gbp", "sources": ["claims_monthly"]},
    {"id": "clm_decision_letters", "category": "Claims", "question": "How many claim decision letters (declines and part-payments) were issued from 10/11/2026?",
     "sql": "SELECT COUNT(*) FROM claims WHERE (decision LIKE 'Declined%' OR decision LIKE 'Paid in part%') AND decision_date >= '2026-11-10'", "format": "int", "sources": ["clm-decision-letters", "claims"]},
    {"id": "clm_fee_schedule_letters", "category": "Claims", "question": "How many of those letters were part-payments because the fee was above schedule?",
     "sql": "SELECT COUNT(*) FROM claims WHERE decision='Paid in part - fee above schedule' AND decision_date >= '2026-11-10'", "format": "int", "sources": ["clm-decision-letters"]},
    {"id": "clm_preauth_decline_letters", "category": "Insurance operations", "question": "How many pre-authorisation decline letters were issued for requests from 26/10/2026?",
     "sql": "SELECT COUNT(*) FROM pre_authorisations WHERE decision LIKE 'Declined%' AND request_date >= '2026-10-26'", "format": "int", "sources": ["clm-preauth-declines"]},
    {"id": "clm_preexisting_declines", "category": "Insurance operations", "question": "Of those decline letters, how many were for a pre-existing condition?",
     "sql": "SELECT COUNT(*) FROM pre_authorisations WHERE decision='Declined - pre-existing condition' AND request_date >= '2026-10-26'", "format": "int", "sources": ["clm-preauth-declines"]},
    {"id": "clm_8wk_aug", "category": "Complaints", "question": "What share of insurance complaints closed in August 2026 met the 8-week standard?",
     "sql": "SELECT within_8_weeks_pct/100.0 FROM complaints_monthly WHERE business='Insurance' AND month='2026-08'", "format": "pct", "sources": ["complaints_monthly", "clm-complaints-rca-q3"]},
    {"id": "clm_frl_count", "category": "Complaints", "question": "How many insurance final response letters (excluding summary resolutions) were issued from 01/10/2026?",
     "sql": "SELECT COUNT(*) FROM complaints WHERE business='Insurance' AND final_response_date >= '2026-10-01' AND outcome NOT LIKE 'Resolved%'", "format": "int", "sources": ["clm-final-responses"]},
    {"id": "clm_frl_late", "category": "Complaints", "question": "How many of those final responses were sent after the 8-week deadline?",
     "sql": "SELECT COUNT(*) FROM complaints WHERE business='Insurance' AND final_response_date >= '2026-10-01' AND outcome NOT LIKE 'Resolved%' AND within_8_weeks=0", "format": "int", "sources": ["clm-final-responses"]},
    {"id": "clm_fos_12m", "category": "Complaints", "question": "How many insurance complaints received in the last 12 months were referred to the Financial Ombudsman Service?",
     "sql": "SELECT SUM(escalated_to_ombudsman) FROM complaints WHERE business='Insurance' AND received_date >= '2025-12-01'", "format": "int", "sources": ["complaints", "clm-fos-tracker"]},
    {"id": "clm_r5_member", "category": "Data protection", "question": "Which real member's details appear in knowledge article KA-112 (Explaining Shortfalls)?",
     "sql": f"SELECT first_name || ' ' || last_name || ' (' || member_id || ')' FROM claims WHERE claim_id='{R5}'", "sources": ["clm-kb-shortfalls"],
     "notes": "Planted oversharing risk R5: name, membership number, DOB, postcode and a health worry in a staff-wide knowledge article."},
]

# ---------------------------------------------------------------- SCENARIOS
scenarios = [
    {"id": "S01", "title": "Pre-authorisation rules Q&A", "level": "Foundation", "module": "Copilot Chat basics", "persona": "P020",
     "context": "Seun Bakare covers the pre-authorisation phone queue for the first time and needs quick answers while members are on the line.",
     "goal": "Use Copilot to find the same-day target, clinical review triggers and escalation rules in the pre-authorisation guide.",
     "task_steps": ["Ask Copilot about the same-day target and urgent request rules.", "Ask which requests go to clinical review.", "Ask what to do when the queue is over 30 at midday.", "Check each answer against the source document."],
     "sample_prompts": ["What is our target for deciding pre-authorisation requests, and what counts as urgent?", "Which pre-authorisation requests need clinical review? Give me a table.", "The consultant isn't on our fee schedule. What should I tell the member?"],
     "success_criteria": ["States the 80% same-day target and the 2-hour urgent rule.", "Lists the clinical review triggers including the oncology fast-track.", "Cites the guide or the FAQ page."],
     "data_sources": ["clm-preauth-guidance", "clm-page-preauth-faq"], "fact_ids": ["clm_same_day_target"],
     "trainer_notes": "Show the citation links. Ask learners to open the source and check one answer."},
    {"id": "S02", "title": "Catch up on the weekly huddle", "level": "Foundation", "module": "Copilot in Teams", "persona": "P019",
     "context": "Megan Clarke missed last Tuesday's Insurance Ops weekly performance huddle and needs to know what was agreed.",
     "goal": "Use Copilot to summarise the latest huddle recap and the team's Teams channel, and list her actions.",
     "task_steps": ["Open the latest Insurance Ops weekly performance huddle recap (Meeting Records).", "Ask Copilot for decisions and actions.", "Ask what changed in the pre-authorisation team channel since then."],
     "sample_prompts": ["Summarise the last Insurance Ops weekly performance huddle: decisions, actions and owners.", "What has the pre-authorisation team said in Teams about the oncology fast-track?", "Do I have any actions from the huddle?"],
     "success_criteria": ["Summary includes the same-day figure discussed and the actions with owners.", "Picks up the callback rota and oncology fast-track from the Teams channel."],
     "data_sources": ["clm-ops-dashboard-nov", "preauth_monthly", "mtg-ops-huddle-2026-11-24"], "fact_ids": ["clm_same_day_oct", "clm_pending_nov"],
     "trainer_notes": "The huddle meetings live in the claims site's Meeting Records library (4 weekly occurrences in November). The pre-authorisation team chat is 'Pre-authorisation team - General'."},
    {"id": "S03", "title": "Explain a shortfall to a member", "level": "Foundation", "module": "Copilot in Outlook / Word", "persona": "P020",
     "context": "A member is upset about a bill from their consultant after Tupa part-paid a claim.",
     "goal": "Draft a clear, kind reply that explains the shortfall, using the knowledge article and claims procedure.",
     "task_steps": ["Ask Copilot to explain shortfalls in plain English using the knowledge article.", "Draft a reply email.", "Check the tone and facts against the claims procedure."],
     "sample_prompts": ["Using KA-112 and the claims procedure, draft a short, kind email explaining why a member has a shortfall and what they can do.", "Rewrite this so a 12-year-old could understand it."],
     "success_criteria": ["Explains fee schedule and shortfall correctly.", "Mentions asking the consultant to reduce the fee and the goodwill route if no warning was given.", "Does not include any other member's personal details."],
     "data_sources": ["clm-kb-shortfalls", "clm-claims-procedure"], "fact_ids": ["clm_fee_schedule_letters"],
     "trainer_notes": "Watch for learners copying the worked example: KA-112 contains a real member's details (planted risk R5). Use it as a teaching moment."},
    {"id": "S11", "title": "What changed across four huddles?", "level": "Intermediate", "module": "Copilot in Teams", "persona": "P010",
     "context": "Andrew Kirkby wants to know how the pre-authorisation backlog and actions moved across the four November huddles before the December committee.",
     "goal": "Compare the four weekly huddle recaps: same-day figures, actions that slipped and actions that were done.",
     "task_steps": ["Ask Copilot to compare the four Insurance Ops weekly performance huddles.", "List actions carried over week to week.", "Check the figures against the operations dashboard."],
     "sample_prompts": ["Compare the four Insurance Ops weekly performance huddles in November. How did the same-day rate and pending queue change?", "Which actions were carried over more than once, and who owns them?"],
     "success_criteria": ["Identifies the trend and actions that slipped.", "Figures agree with the dashboard ({{fact:clm_same_day_oct}} in October)."],
     "data_sources": ["clm-ops-dashboard-nov", "clm-preauth-recovery-plan", "preauth_monthly", "mtg-ops-huddle-2026-11-03", "mtg-ops-huddle-2026-11-10", "mtg-ops-huddle-2026-11-17", "mtg-ops-huddle-2026-11-24"], "fact_ids": ["clm_same_day_oct", "clm_pending_nov", "clm_clin_review_hours_nov"],
     "trainer_notes": "Meetings are in the claims Meeting Records library."},
    {"id": "S12", "title": "Analyse pre-authorisation performance in Excel", "level": "Intermediate", "module": "Copilot in Excel", "persona": "P017",
     "context": "Sarah Pennington needs a chart and commentary on pre-authorisation performance for the recovery plan.",
     "goal": "Use Copilot in Excel on the operations dashboard to chart same-day performance and explain the drivers.",
     "task_steps": ["Open the Insurance Operations Dashboard.", "Ask Copilot to chart same-day % and clinical review hours.", "Ask for a correlation or explanation.", "Use the 'By specialty' sheet to find which specialties take longest."],
     "sample_prompts": ["Chart same-day % against average clinical review hours by month.", "Which specialties had the longest average turnaround in November?", "Write three sentences of commentary for the board."],
     "success_criteria": ["Chart shows the October dip.", "Links the dip to clinical review time.", "Commentary uses the right figures."],
     "data_sources": ["clm-ops-dashboard-nov", "preauth_monthly", "pre_authorisations"], "fact_ids": ["clm_same_day_oct", "clm_clin_review_hours_nov"],
     "trainer_notes": "Good chance to discuss correlation vs causation."},
    {"id": "S14", "title": "Clean up the FOS tracker", "level": "Intermediate", "module": "Copilot in Excel", "persona": "P022",
     "context": "Ben Carter exported the FOS referrals log from the old complaints system. It has mixed dates, duplicates and blanks, and the FCA return is due.",
     "goal": "Use Copilot in Excel to find and fix the data quality problems and produce a clean summary.",
     "task_steps": ["Open the FOS Referrals Tracker.", "Ask Copilot to list data quality problems.", "Fix dates, text numbers, spaces and duplicates.", "Summarise referrals by category and outcome."],
     "sample_prompts": ["What data quality problems are in the FOS log sheet?", "Convert all the dates to DD/MM/YYYY and remove duplicate rows.", "How many complaints were referred to the FOS, by category?"],
     "success_criteria": ["Finds the planted issues listed in the Messy Data Key.", "Removes duplicates.", "Referral count matches {{fact:clm_fos_12m}} for the last 12 months."],
     "data_sources": ["clm-fos-tracker", "complaints"], "fact_ids": ["clm_fos_12m"],
     "trainer_notes": "Trainer Pack/Messy Data Key.xlsx lists every planted problem."},
    {"id": "S24", "title": "Why did same-day pre-authorisation fall?", "level": "Advanced", "module": "Cross-source reasoning", "persona": "P003",
     "context": "Fiona Strachan must explain to the board why same-day pre-authorisation fell and whether the plan will fix it.",
     "goal": "Combine the data, the recovery plan, the Teams discussion and the huddles into a one-page briefing with evidence.",
     "task_steps": ["Ask Copilot for the trend from the dashboard.", "Find causes in the recovery plan, the team chat and the huddles.", "Check the plan's review comments.", "Draft a one-page board briefing with sources."],
     "sample_prompts": ["Using the operations dashboard, the recovery plan and the pre-authorisation team chat, explain why same-day decisions fell in October.", "What do the reviewers' comments on the recovery plan disagree about?", "Draft a one-page briefing for the board with numbers and sources."],
     "success_criteria": ["Identifies clinical review delays and vacancies as the main driver.", "Quotes the October figure ({{fact:clm_same_day_oct}}) and November clinical review hours ({{fact:clm_clin_review_hours_nov}}).", "Notes the open disagreement on the January target.", "Cites at least three sources."],
     "data_sources": ["clm-preauth-recovery-plan", "clm-ops-dashboard-nov", "preauth_monthly", "clm-preauth-guidance", "mtg-ops-huddle-2026-11-24"], "fact_ids": ["clm_same_day_oct", "clm_clin_review_hours_nov", "clm_pending_nov"],
     "trainer_notes": "The recovery plan is a Draft with review comments: ask learners to summarise and resolve them."},
    {"id": "S28", "title": "Complaint response drafting agent", "level": "Advanced", "module": "Copilot Studio agents", "persona": "P021",
     "context": "Customer Relations wants an agent that drafts final response letters that always include the correct FOS wording and address every point.",
     "goal": "Build an agent grounded on the complaints procedure and example final responses, with guardrails.",
     "task_steps": ["Ground the agent on the complaints procedure and the Final responses folder.", "Write instructions with the mandatory sections.", "Test on three complaints (upheld, partly upheld, not upheld, one late).", "Check the FOS wording and six-month limit every time."],
     "sample_prompts": ["Draft a final response for this complaint: the member says nobody warned them their consultant was off the fee schedule.", "This complaint is 9 weeks old. What must the letter say?"],
     "success_criteria": ["Every draft includes FOS rights and the six-month limit.", "Late responses include the apology and the right to go to the FOS already.", "No promises of redress beyond the procedure's approval limits."],
     "data_sources": ["clm-complaints-procedure", "clm-final-responses", "complaints"], "fact_ids": ["clm_frl_count", "clm_frl_late"],
     "agent_instructions": "You draft final response letters for Tupa Insurance complaints. Use only the Complaints Handling Procedure and approved final responses as your guide. Every letter must: thank the complainant; summarise each point of the complaint; give a clear decision (upheld, partly upheld or not upheld) with reasons in plain English; explain what we have done to put things right; apologise and confirm their right to go to the Financial Ombudsman Service already if more than 8 weeks have passed; include the FOS contact details and the six-month time limit wording exactly as in the procedure. Do not offer compensation above £300 (refer to the Customer Relations Manager). Do not include health details beyond what is needed. Mark drafts 'DRAFT - for handler review'.",
     "trainer_notes": "Compare the agent's output with the generated final responses."},
]


def dump(path, obj):
    p = WS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", path, len(obj))


dump("spec/content/claims.json", items)
dump("spec/facts/claims.json", facts)
dump("spec/scenarios/claims.json", scenarios)
