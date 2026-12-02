"""Writes spec/content/sales.json, spec/facts/sales.json, spec/scenarios/sales.json (Tupa Healthcare, fictional).
Run from the workspace root: python research/generators/content_sales.py"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
SITE = "sales"
SQ = lambda q: "{{sql:" + q + "}}"
HB = "CS0001"
HBQ = lambda col, fmt="": SQ(f"SELECT {col} FROM corporate_schemes WHERE scheme_id='{HB}'" + (("|" + fmt) if fmt else ""))


def item(id_, type_, title, library, category, author, created, modified=None, **kw):
    d = {"id": id_, "type": type_, "title": title, "site": SITE, "library": library, "category": category,
         "author": author, "owner": kw.pop("owner", author), "created": created, "modified": modified or created,
         "version": kw.pop("version", "1.0"), "status": kw.pop("status", "Approved"),
         "classification": kw.pop("classification", "Internal")}
    d.update(kw)
    return d


items = []

# ---- Harbourline proposal v1 / v2
HB_INTRO = [
    {"h1": "1. The scheme today"},
    {"kv": [["Client", HBQ("client_name")], ["Funding", HBQ("funding")], ["Lives", HBQ("lives", "int")], ["Employees", HBQ("employees", "int")],
            ["Cover", HBQ("cover_level") + "; mental health " + HBQ("mental_health_cover")], ["Excess", HBQ("excess_gbp", "gbp")],
            ["Annual contribution 2026", HBQ("annual_premium_gbp", "gbp")], ["Claims paid (12 months)", HBQ("claims_paid_12m_gbp", "gbp")],
            ["Loss ratio", HBQ("loss_ratio")], ["Client since", "01/01/2009"], ["Broker", HBQ("broker")]]},
    {"p": "Harbourline is our largest corporate relationship. The scheme is a self-funded health trust that Tupa administers, so the bank carries the claims cost and pays Tupa an administration fee. Claims grew faster than contributions in 2026, mainly in orthopaedics, mental health and oncology."},
]
items.append(item("sal-harbourline-proposal-v1", "docx", "Harbourline Bank - Renewal Proposal 2027 (v1 draft)", "Proposals & Tenders", "Proposal", "P027",
    "2026-11-06", "2026-11-06", version="0.9", status="Draft", classification="Confidential", folder="Harbourline",
    tags=["Harbourline", "renewal", "proposal", "superseded"],
    summary="First draft renewal proposal for Harbourline Bank at the pricing team's +18.2% contribution increase, before levers were added. Superseded by v2.",
    blocks=HB_INTRO + [
        {"h1": "2. Renewal terms"},
        {"p": "Based on the claims experience and medical inflation of 8.5%, the recommended funding increase for 2027 is **+" + HBQ("proposed_rate_change_pct") + "%**, with no change to benefits."},
        {"h1": "3. Why"},
        {"bullets": ["Loss ratio above 100%: claims exceeded the funding in the last 12 months.", "More oncology drug spend and mental health inpatient stays.", "Hospital tariff increases from 2027."]},
        {"h1": "4. Next steps"},
        {"p": "Issue terms to Arden Benefits Consulting by 13/11/2026 for the client's budget meeting."},
        {"callout": "Superseded on 20/11/2026 by v2, which adds benefit levers to bring the increase down.", "title": "Status"},
    ]))
items.append(item("sal-harbourline-proposal-v2", "docx", "Harbourline Bank - Renewal Proposal 2027", "Proposals & Tenders", "Proposal", "P027",
    "2026-11-06", "2026-11-20", version="2.0", status="Approved", approved_by="P012", classification="Confidential", folder="Harbourline",
    tags=["Harbourline", "renewal", "proposal", "Guided Pathway", "excess"],
    summary="Final renewal proposal for Harbourline Bank: +12.4% with a £250 excess and Guided Pathway as the default (with opt-out), instead of +18.2% with no change.",
    version_history=[{"version": "0.9", "date": "2026-11-06", "by": "P027", "change": "First draft at pricing rate"},
                     {"version": "2.0", "date": "2026-11-20", "by": "P027", "change": "Options added after the 12/11 strategy meeting; approved by the Commercial Director"}],
    blocks=HB_INTRO + [
        {"h1": "2. What the client told us"},
        {"bullets": ["The bank's CFO will not approve an increase above 12%.", "Mental health support is a priority for the bank's wellbeing strategy; it does not want to cut it.", "The broker is marketing the scheme to two other insurers."]},
        {"h1": "3. Options"},
        {"table": {"columns": ["Option", "Change", "Funding increase", "Member impact"],
                   "rows": [["A: No change", "Benefits unchanged", "+18.2%", "None"],
                            ["B: Recommended", "£250 excess; Guided Pathway for outpatient referrals as the default, with opt-out; no change to oncology cover", "+12.4%", "Members pay the first £250 of a claim each year; outpatient referrals go to a shortlist unless the member opts out"],
                            ["C: Core plus", "Option B plus outpatient limit of £1,500", "+8.9%", "Bigger change; likely complaints from employees with ongoing outpatient care"]],
                   "caption": "Table 1: Renewal options for 01/01/2027"}},
        {"h1": "4. Recommendation"},
        {"p": "Option B. It meets the client's 12% budget almost exactly, keeps mental health and oncology cover unchanged, and uses Guided Pathway, which our 2026 fair value review found works well for members. We will offer a 6-month review of claims trends with Pricing in July 2027."},
        {"h1": "5. Data we will share"},
        {"p": "We will share the anonymised claims experience (by specialty and quarter, with cells under 5 suppressed) from the Pricing & Actuarial library. We will **not** share member-level data with the bank or the broker."},
        {"h1": "6. Timeline"},
        {"actions": [{"action": "Terms to Arden Benefits Consulting", "owner": "P027", "due": "2026-11-24", "status": "Done"},
                     {"action": "Broker meeting with Harbourline reward team", "owner": "P026", "due": "2026-12-02", "status": "Open"},
                     {"action": "Client decision", "owner": "P027", "due": "2026-12-12", "status": "Open"},
                     {"action": "Member communications on the new excess", "owner": "P028", "due": "2026-12-15", "status": "Open"}]},
        {"signature": "P012", "date": "2026-11-20"},
    ]))

# ---- R1 member-level extract
items.append(item("sal-harbourline-member-extract", "xlsx", "Harbourline claims and pre-auth extract", "Broker Packs", "Report", "P029",
    "2026-11-12", "2026-11-13", classification="Internal", folder="Harbourline",
    tags=["Harbourline", "extract", "MI"], summary="Extract of Harbourline members with a pre-authorisation in 2026, for the renewal.",
    sheets=[
        {"name": "Extract", "sql": f"SELECT p.member_id AS MemberID, m.first_name AS FirstName, m.last_name AS LastName, m.date_of_birth AS DOB, m.sex AS Sex, m.relationship AS Relationship, m.postcode AS Postcode, p.request_date AS Requested, p.specialty AS Specialty, p.treatment AS Treatment, p.provider_name AS Hospital, p.estimated_cost_gbp AS EstCost, p.decision AS Decision FROM pre_authorisations p JOIN members m USING(member_id) WHERE p.scheme_id='{HB}' ORDER BY p.estimated_cost_gbp DESC",
         "format": {"EstCost": "gbp2"}},
        {"name": "By specialty", "sql": f"SELECT specialty AS Specialty, COUNT(*) AS Members, ROUND(SUM(estimated_cost_gbp),2) AS EstCost FROM pre_authorisations WHERE scheme_id='{HB}' GROUP BY specialty ORDER BY EstCost DESC",
         "format": {"EstCost": "gbp"}},
        {"name": "Notes", "text": ["For Lucy / Arden - top cost drivers for the renewal meeting.", "Pulled from Halcyon 12/11 by ZB."]},
    ]))

items.append(item("sal-broker-pack-2027", "pptx", "Broker Pack 2027 - Corporate Health Insurance", "Broker Packs", "Presentation", "P026",
    "2026-10-05", "2026-10-12", classification="Public", tags=["broker", "corporate", "2027", "Guided Pathway"],
    summary="What's new for 2027 for intermediaries: products, pricing approach, network changes, MI and service standards.",
    slides=[
        {"layout": "title", "title": "Tupa corporate health insurance 2027", "subtitle": "Broker pack", "meta": "Corporate & Individual Sales | October 2026"},
        {"layout": "kpis", "title": "Tupa Insurance today",
         "kpis": [{"value": "{{fact:insured_lives}}", "label": "Lives covered"}, {"value": SQ("SELECT COUNT(*) FROM corporate_schemes"), "label": "Corporate schemes"},
                  {"value": SQ("SELECT COUNT(*) FROM providers"), "label": "Network providers"}, {"value": "24/7", "label": "Nurse Line"}]},
        {"layout": "bullets", "title": "What's new for 2027",
         "bullets": ["Guided outpatient option for corporate schemes: lower premiums, shortlisted consultants", "Mental health pathway: Tupa Virtual GP and digital CBT first, then specialist care", "Physio-first MSK pathway for shift-working clients", "Quarterly anonymised MI packs as standard for schemes over 250 lives"],
         "notes": "Lead with the levers: most clients face double-digit increases in 2027."},
        {"layout": "bullets", "title": "Pricing in 2027",
         "bullets": ["Medical inflation around 8.5%: hospital tariffs, oncology drugs, mental health demand", "Experience-rated for schemes over 1,000 lives", "Average proposed increase for January renewals: " + SQ("SELECT avg_rate_change_pct FROM renewal_pipeline WHERE renewal_date='2027-01-01'") + "%"]},
        {"layout": "bullets", "title": "Our data promise",
         "bullets": ["We share anonymised MI only, with small numbers (under 5) suppressed", "We never share an individual employee's health information with an employer or broker without the member's explicit consent", "Requests for member-level data will be declined"],
         "notes": "This is UK GDPR special-category data. Brokers sometimes push for named large-claimant lists; the answer is always no."},
        {"layout": "steps", "title": "Service standards", "steps": [{"label": "Joiners", "text": "Added within 2 working days"}, {"label": "Queries", "text": "Answered within 1 working day"}, {"label": "MI packs", "text": "Quarterly, 15 working days after quarter end"}, {"label": "Renewal terms", "text": "60 days before renewal"}]},
    ]))

items.append(item("sal-renewal-pipeline", "xlsx", "Corporate Renewal Pipeline - December 2026 to May 2027", "Renewals", "Report", "P026",
    "2026-11-27", classification="Confidential", tags=["renewals", "pipeline", "retention risk"],
    summary="Renewal pipeline by month with premium at risk, and every scheme renewing to May 2027 with status and retention risk.",
    sheets=[
        {"name": "Summary", "sql": "SELECT renewal_date AS RenewalDate, schemes AS Schemes, lives AS Lives, premium_gbp AS Premium, avg_rate_change_pct AS AvgRatePct, high_risk_schemes AS HighRiskSchemes, premium_at_high_risk_gbp AS PremiumAtHighRisk FROM renewal_pipeline ORDER BY renewal_date",
         "format": {"Premium": "gbp", "PremiumAtHighRisk": "gbp"}, "totals": ["Schemes", "Lives", "Premium", "HighRiskSchemes", "PremiumAtHighRisk"],
         "chart": {"type": "column", "cat_col": "RenewalDate", "val_cols": ["Premium", "PremiumAtHighRisk"], "title": "Premium renewing and premium at high risk"}},
        {"name": "Schemes", "sql": "SELECT scheme_id AS Scheme, client_name AS Client, renewal_date AS RenewalDate, lives AS Lives, annual_premium_gbp AS Premium, loss_ratio AS LossRatio, proposed_rate_change_pct AS RatePct, renewal_status AS Status, retention_risk AS Risk, account_manager AS AccountManager, broker AS Broker FROM corporate_schemes WHERE renewal_date BETWEEN '2026-12-01' AND '2027-05-01' ORDER BY renewal_date, annual_premium_gbp DESC",
         "format": {"Premium": "gbp"}},
        {"name": "High risk", "sql": "SELECT client_name AS Client, renewal_date AS RenewalDate, annual_premium_gbp AS Premium, renewal_status AS Status, notes AS Notes FROM corporate_schemes WHERE retention_risk='High' AND renewal_date <= '2027-05-01' ORDER BY annual_premium_gbp DESC",
         "format": {"Premium": "gbp"}},
    ]))

items.append(item("sal-mi-pack-template", "docx", "Corporate MI Pack - Template and Anonymisation Rules", "Corporate Accounts", "Template", "P029",
    "2025-03-10", "2026-06-01", version="2.2", approved_by="P015", tags=["MI pack", "anonymisation", "small numbers", "UK GDPR"],
    summary="What goes in a corporate client MI pack, the anonymisation rules (no member-level data, cells under 5 suppressed) and who signs off.",
    blocks=[
        {"h1": "1. Purpose"},
        {"p": "Corporate clients and their brokers receive management information (MI) about how their scheme is used so they can manage costs and wellbeing. Claims data is about employees' health, which is special-category personal data under UK GDPR. The client is the policyholder but has **no right** to know which employees have claimed or why."},
        {"h1": "2. Standard contents"},
        {"numbered": ["Scheme summary: lives, contributions or premium, claims paid, loss ratio.", "Claims by specialty and by quarter (counts and cost).", "Pre-authorisation volumes and turnaround.", "Use of Nurse Line, Tupa Virtual GP and mental health pathway.", "Top cost drivers described by specialty, never by person."]},
        {"h1": "3. Anonymisation rules"},
        {"table": {"columns": ["Rule", "Detail"],
                   "rows": [["No member-level data", "No names, member numbers, dates of birth, postcodes, departments or job titles."],
                            ["Small numbers suppression", "Any cell representing fewer than 5 members is shown as '<5' and its cost is not shown."],
                            ["No 'large claimant' lists", "We may show the number of claims over £25,000, but never who they are."],
                            ["Secondary suppression", "If suppressing one cell lets someone work it out from the total, suppress another cell too."],
                            ["Sharing", "Send via the BrokerDesk secure portal, never as an email attachment or in a folder shared with guests."]],
                   "caption": "Table 1: Anonymisation rules"}},
        {"h1": "4. Sign-off"},
        {"p": "The Sales MI Analyst prepares the pack; the account manager checks it; any non-standard request goes to the Data Protection Officer."},
        {"h1": "5. Requests we refuse"},
        {"bullets": ["'Which employees have claimed for mental health?'", "'Send us the top 20 claimants with their condition.'", "'Confirm whether [named employee] has had surgery approved.'"]},
        {"p": "Reply politely, explain the law, and offer the standard anonymised pack or a call with Pricing."},
    ]))

items.append(item("sal-northmoor-tender", "docx", "Tender Response - Northmoor University Employee Healthcare", "Proposals & Tenders", "Proposal", "P027",
    "2026-08-20", "2026-09-12", version="1.0", approved_by="P012", classification="Confidential", folder="Northmoor University",
    tags=["tender", "Northmoor University", "voluntary scheme"],
    summary="Tupa's response to Northmoor University's tender for its voluntary employee-paid healthcare scheme from 01/12/2026.",
    blocks=[
        {"h1": "1. Executive summary"},
        {"p": "Tupa has provided Northmoor University's voluntary healthcare scheme since 2019. Employees choose to join and pay through salary deduction. " + SQ("SELECT lives FROM corporate_schemes WHERE scheme_id='CS0005'|int") + " lives are covered today. We propose to continue from 01/12/2026 with an increase of " + SQ("SELECT proposed_rate_change_pct FROM corporate_schemes WHERE scheme_id='CS0005'") + "%, and three improvements at no extra cost."},
        {"h1": "2. Response to requirements"},
        {"table": {"columns": ["Requirement", "Our response"],
                   "rows": [["R1 Comprehensive cover option", "Tupa Corporate Care, comprehensive, full mental health"],
                            ["R2 Affordable entry option", "New guided outpatient option, about 20% cheaper"],
                            ["R3 Fast access to mental health support", "Tupa Virtual GP and digital CBT within 48 hours"],
                            ["R4 Data protection", "UK data centres; anonymised MI only; ISO 27001 certified"],
                            ["R5 Account management", "Named account manager (Marcus Webb) and quarterly reviews"]]}},
        {"h1": "3. Price"},
        {"p": "Average premium per life " + SQ("SELECT premium_per_life_gbp FROM corporate_schemes WHERE scheme_id='CS0005'|gbp2") + " before the increase. Insurance Premium Tax at 12% is added."},
        {"h1": "4. Social value"},
        {"bullets": ["Free health assessments for 50 low-paid staff a year at Tupa Health Clinic Leeds.", "Student placements in our Leeds operations centre."]},
    ]))

items.append(item("sal-kestrelway-account-plan", "docx", "Account Plan - Kestrelway Logistics", "Corporate Accounts", "Plan", "P027",
    "2026-09-25", "2026-11-25", version="1.3", classification="Confidential", folder="Kestrelway Logistics", owner="P026",
    tags=["account plan", "Kestrelway", "retention", "MSK"],
    summary="Retention plan for Kestrelway Logistics after two years of losses and a provisional notice to cancel.",
    blocks=[
        {"h1": "1. Account summary"},
        {"kv": [["Client", "Kestrelway Logistics"], ["Lives", SQ("SELECT lives FROM corporate_schemes WHERE scheme_id='CS0006'|int")], ["Premium", SQ("SELECT annual_premium_gbp FROM corporate_schemes WHERE scheme_id='CS0006'|gbp")],
                ["Loss ratio", SQ("SELECT loss_ratio FROM corporate_schemes WHERE scheme_id='CS0006'")], ["Proposed increase", SQ("SELECT proposed_rate_change_pct FROM corporate_schemes WHERE scheme_id='CS0006'") + "%"],
                ["Renewal", "01/01/2027"], ["Broker", "Halden Brokers"], ["Status", SQ("SELECT renewal_status FROM corporate_schemes WHERE scheme_id='CS0006'")]]},
        {"h1": "2. Situation"},
        {"p": "Claims have exceeded premium two years running, driven by musculoskeletal problems among drivers and warehouse staff. On 23/11/2026 the HR lead gave notice of intention not to renew. The client says it will consider staying if we can bring the increase under 10% and help reduce sickness absence."},
        {"h1": "3. Plan"},
        {"numbered": ["Offer a physio-first MSK pathway with self-referral (no GP needed).", "Add a £250 excess for outpatient claims only.", "Free on-site health days at the two largest depots (Clinics & Diagnostics).", "Quarterly anonymised MI with absence-related trends."]},
        {"h1": "4. Risks"},
        {"bullets": ["Losing the scheme removes " + SQ("SELECT annual_premium_gbp FROM corporate_schemes WHERE scheme_id='CS0006'|gbp") + " of premium.", "Pricing may not accept below 15%."]},
    ]))

items.append(item("sal-individual-sales-guide", "docx", "Individual Sales Call Guide", "Individual Sales", "Guidance", "P026",
    "2025-02-17", "2026-01-12", version="3.0", approved_by="P016", tags=["individual sales", "Consumer Duty", "moratorium", "call guide"],
    summary="How individual sales advisers find the right cover for each customer, explain underwriting and avoid pressure selling.",
    blocks=[
        {"h1": "Our approach"},
        {"p": "We sell on a non-advised basis but we must still help customers make good decisions (Consumer Duty: consumer understanding). Never pressure a customer to buy on the first call."},
        {"h1": "Call structure"},
        {"numbered": ["Understand why they are calling: waiting lists, a worry, an employer scheme ending.", "Ask about existing conditions to explain how underwriting would treat them - but don't underwrite on the call.", "Explain the choice: Tupa Complete, Tupa Essentials or Guided Pathway, and the effect of excess.", "Explain moratorium in plain words: 'anything you've had symptoms of, treatment or advice for in the last 5 years won't be covered until you've had 2 clear years with us.'", "Send the quote and key facts by email; book a follow-up."]},
        {"h1": "Things we must never say"},
        {"bullets": ["'Everything will be covered.'", "'Your old insurer's cover is exactly the same as ours.'", "'The price is only valid today.'"]},
        {"h1": "Vulnerable customers"},
        {"p": "If a customer is worried about a current symptom, tell them that it is likely to be excluded and that they should speak to their GP. Don't sell a policy they can't use for the problem they are worried about."},
    ]))

items.append(item("sal-brokerdesk-export", "xlsx", "BrokerDesk export - corporate schemes (raw)", "Corporate Accounts", "Report", "P028",
    "2026-11-19", status="Under review", classification="Confidential", tags=["BrokerDesk", "export", "clean-up"],
    summary="Raw export of corporate schemes from BrokerDesk for the CRM migration; contains data quality problems to fix before upload.",
    sheets=[
        {"name": "README", "text": ["Raw export from BrokerDesk 19/11/2026 for the CRM migration project.", "Known issues: dates in mixed formats, broker names typed inconsistently, some premiums stored as text, duplicates.", "Do not upload to the new CRM until cleaned."]},
        {"name": "Schemes", "messy": {"rate": 0.07, "duplicates": 0.03, "skip_columns": ["SchemeID"]},
         "sql": "SELECT scheme_id AS SchemeID, client_name AS Client, sector AS Sector, region AS Region, lives AS Lives, funding AS Funding, cover_level AS Cover, excess_gbp AS Excess, broker AS Broker, account_manager AS AccountManager, inception_date AS Inception, renewal_date AS Renewal, annual_premium_gbp AS Premium, renewal_status AS Status FROM corporate_schemes ORDER BY scheme_id"},
    ]))

items.append(item("sal-calderbrook-letter-draft", "docx", "Calderbrook Engineering - Renewal Confirmation Letter (draft)", "Renewals", "Letter", "P027",
    "2026-11-27", status="Draft", classification="Confidential", folder="Calderbrook Engineering Group",
    tags=["Calderbrook", "renewal", "letter", "excess"],
    summary="Draft letter confirming Calderbrook's renewal from 01/12/2026 with a new £100 excess and guided outpatient option, with review comments.",
    blocks=[
        {"p": "Martin Hollis\nHead of Reward, Calderbrook Engineering Group"},
        {"p": "Dear Martin,"},
        {"h2": "Your healthcare scheme from 1 December 2026"},
        {"p": "Thank you for confirming your renewal. From 01/12/2026 your scheme continues with Tupa Corporate Care with an increase of " + SQ("SELECT proposed_rate_change_pct FROM corporate_schemes WHERE scheme_id='CS0002'") + "%, covering " + SQ("SELECT lives FROM corporate_schemes WHERE scheme_id='CS0002'|int") + " lives.",
         "comment": {"by": "P026", "text": "Check the lives figure with Imran - they added partners mid-year, so it may be out of date."}},
        {"h2": "What changes for your employees"},
        {"bullets": ["A £100 excess per person per year on all claims.", "A new guided outpatient option: members choose from a shortlist of consultants for outpatient care."],
         "comment": [{"by": "P016", "text": "Consumer Duty: employees need to understand the excess before 01/12. Have member letters gone? If not, we should say when they will."},
                     {"by": "P027", "text": "Member letters are scheduled for 28/11 - will add a line."}]},
        {"h2": "Your next MI pack"},
        {"p": "Your next quarterly MI pack will be sent in January via the BrokerDesk portal."},
        {"p": "Kind regards,\n\nLucy Fenwick\nSenior Account Manager",
         "comment": {"by": "P012", "text": "Please copy the broker (Kinross) - they asked to be copied on all client correspondence."}},
    ]))

items.append({"id": "sal-page-january-wins", "type": "page", "site": SITE, "news": True, "title": "Three new corporate schemes for January", "author": "P012", "created": "2026-11-26",
    "summary": "Corporate Sales has won three new schemes starting 1 January 2027, adding around 2,100 lives - and the mental health pathway was the deciding factor in two of them.",
    "blocks": [
        {"p": "Congratulations to the corporate sales team, who have won three new schemes starting on **1 January 2027**:"},
        {"bullets": ["**Pellmore Housing Group** (social housing, 640 employees): comprehensive cover with the mental health pathway.",
                     "**Alder & Quayle Solicitors** (180 partners and staff): comprehensive cover for partners, core cover for staff.",
                     "**Brightwater Foods** (1,050 employees across three sites): core cover with the physio-first MSK pathway."]},
        {"p": "Together they add around 2,100 lives and £2.6m of annual premium. In two of the three, the client told us the mental health pathway (Tupa Virtual GP and digital CBT first, then specialist care) was what made the difference."},
        {"h2": "What happens next"},
        {"p": "Corporate Client Services will load members in December. Clinics & Diagnostics are booking launch health days in January. If you're contacted by an employee of one of these clients before 01/01, please pass them to Imran Sheikh's team."},
        {"quote": "January is our busiest renewal month, so winning new business at the same time is a real achievement. Thank you to everyone in sales, pricing and client services.", "by": "James Whitfield, Commercial Director"},
    ]})

items.append(item("sal-scan-broker-tob", "scan", "Signed terms of business - Halden Brokers", "Corporate Accounts", "Contract", "P026",
    "2026-04-08", classification="Confidential", format="pdf", quality="good", letterhead=True, show_title=True,
    summary="Scanned signed terms of business between Tupa Insurance and Halden Brokers, including commission rates.",
    blocks=[
        {"h2": "Terms of Business Agreement - Halden Brokers Ltd"},
        {"p": "This agreement sets out the terms on which Halden Brokers Ltd (FCA registered) introduces corporate clients to Tupa Insurance Ltd."},
        {"form": [["Broker", "Halden Brokers Ltd"], ["FCA firm reference", "Held on file"], ["Commission - new business", "7.5% of premium"], ["Commission - renewal", "5.0% of premium"], ["Effective from", "01/04/2026"]], "ink": "blue"},
        {"checks": [["Broker will not request member-level health data", True], ["Broker holds professional indemnity cover", True]]},
        {"signature": "P026", "date": "2026-04-02"},
        {"hand": "Signed for Halden Brokers: C. Halden 06/04/26", "ink": "blue"},
        {"stamp": "Received", "date": "2026-04-08"},
    ]))

items.append(item("sal-q4-kickoff", "pptx", "Corporate Sales Q4 Kick-off", "Corporate Accounts", "Presentation", "P012",
    "2026-10-01", tags=["sales", "Q4", "renewals", "targets"],
    summary="Q4 sales kick-off: renewal season priorities, retention targets and new products.",
    slides=[
        {"layout": "title", "title": "Q4 kick-off", "subtitle": "Corporate & Individual Sales", "meta": "James Whitfield | 01/10/2026"},
        {"layout": "kpis", "title": "Renewal season",
         "kpis": [{"value": SQ("SELECT SUM(schemes) FROM renewal_pipeline WHERE renewal_date <= '2027-02-01'"), "label": "Schemes renewing Dec-Feb"},
                  {"value": SQ("SELECT SUM(premium_gbp) FROM renewal_pipeline WHERE renewal_date <= '2027-02-01'|gbp"), "label": "Premium renewing"},
                  {"value": SQ("SELECT SUM(high_risk_schemes) FROM renewal_pipeline WHERE renewal_date <= '2027-02-01'"), "label": "High-risk schemes"},
                  {"value": "95%", "label": "Retention target (by premium)"}]},
        {"layout": "bullets", "title": "Priorities", "bullets": ["Harbourline: keep our largest client", "Kestrelway: retention plan with MSK pathway", "Launch guided outpatient option for corporates", "Every renewal: anonymised MI only"]},
        {"layout": "chart", "title": "Premium renewing by month", "chart": {"type": "column", "sql": "SELECT renewal_date, premium_gbp AS 'Premium £' FROM renewal_pipeline ORDER BY renewal_date", "number_format": "£#,##0"}},
    ]))

items.append(item("sal-pipeline-whiteboard", "image", "Whiteboard - January renewals stand-up", "Renewals", "Photo", "P026",
    "2026-11-23", kind="sticky_notes", heading="January renewals - stand-up 23/11",
    summary="Sticky notes from the corporate account team's stand-up on January renewals.",
    columns=[{"heading": "At risk", "notes": ["Harbourline - Arden marketing to 2 insurers", "Kestrelway - notice to cancel", "Northlight Rail - waiting on terms"]},
             {"heading": "Need from Pricing", "notes": ["Harbourline option C costing", "Kestrelway MSK pathway saving"]},
             {"heading": "Blockers", "notes": ["MI packs late", "Extract still in Broker Packs!!"]}]))

# ---- Renewal summaries series
RS_SQL = """SELECT s.*, strftime('%d/%m/%Y', s.renewal_date) AS renewal_uk, strftime('%d/%m/%Y', s.inception_date) AS inception_uk,
 strftime('%d/%m/%Y', s.last_mi_pack_sent) AS mi_uk, printf('£%,d', CAST(s.annual_premium_gbp AS INT)) AS premium_txt,
 printf('£%,d', CAST(s.claims_paid_12m_gbp AS INT)) AS claims_txt, printf('£%,.2f', s.premium_per_life_gbp) AS ppl_txt,
 printf('£%,d', CAST(s.annual_premium_gbp * (1 + s.proposed_rate_change_pct/100.0) AS INT)) AS new_premium_txt,
 (SELECT COUNT(*) FROM pre_authorisations p WHERE p.scheme_id = s.scheme_id) AS preauths,
 CASE WHEN s.loss_ratio >= 1.0 THEN 'Claims exceeded premium over the last 12 months. The increase reflects the scheme''s own experience plus medical inflation.'
      WHEN s.loss_ratio >= 0.85 THEN 'Claims are running close to premium. The increase reflects experience and medical inflation of about 8.5%.'
      ELSE 'Claims are well within premium; the increase is mainly medical inflation.' END AS experience_text,
 CASE s.retention_risk WHEN 'High' THEN 'HIGH: prepare at least two benefit options (excess, guided outpatient, physio-first) and agree a meeting with the broker before terms are issued.'
      WHEN 'Medium' THEN 'MEDIUM: issue terms with one alternative option; follow up within 5 working days.'
      ELSE 'LOW: standard renewal; issue terms 60 days before renewal.' END AS action_text,
 CASE s.funding WHEN 'Health trust (ASO)' THEN 'Health trust: the client funds claims; Tupa charges an administration fee. The figure shown is the recommended funding increase.' ELSE 'Fully insured: Tupa carries the claims risk.' END AS funding_text
FROM corporate_schemes s WHERE s.renewal_date IN ('2027-01-01','2027-02-01') ORDER BY s.renewal_date, s.annual_premium_gbp DESC"""

items.append({"id": "sal-renewal-summaries", "type": "series", "site": SITE, "library": "Renewals", "folder": "{{row.renewal_date}} renewals",
    "sql": RS_SQL, "filename": "Renewal summary - {{row.scheme_id}} {{row.client_name}}",
    "author": "P026", "classification": "Confidential", "category": "Renewal summary",
    "template": {"type": "docx", "title": "Renewal summary - {{row.client_name}}", "created": "2026-11-16", "modified": "2026-11-27",
                 "doc_control": False, "summary": "{{row.client_name}} renews {{row.renewal_uk}}: {{row.lives}} lives, loss ratio {{row.loss_ratio}}, proposed +{{row.proposed_rate_change_pct}}%, {{row.retention_risk}} retention risk.",
                 "blocks": [
                     {"h1": "Scheme"},
                     {"kv": [["Client", "{{row.client_name}} ({{row.scheme_id}})"], ["Sector and region", "{{row.sector}}, {{row.region}}"], ["Segment", "{{row.segment}}"],
                             ["Funding", "{{row.funding}}"], ["Product and cover", "{{row.product_code}} - {{row.cover_level}}; mental health {{row.mental_health_cover}}; excess £{{row.excess_gbp}}"],
                             ["Lives / employees", "{{row.lives}} / {{row.employees}}"], ["Client since", "{{row.inception_uk}}"], ["Renewal date", "{{row.renewal_uk}}"],
                             ["Broker", "{{row.broker}}"], ["Account manager", "{{row.account_manager}}"], ["HR contact", "{{row.hr_contact_name}}"]]},
                     {"p": "{{row.funding_text}}"},
                     {"h1": "Experience"},
                     {"kv": [["Annual premium / funding", "{{row.premium_txt}}"], ["Per life", "{{row.ppl_txt}}"], ["Claims paid (12 months)", "{{row.claims_txt}}"], ["Loss ratio", "{{row.loss_ratio}}"], ["Pre-authorisations on file", "{{row.preauths}}"]]},
                     {"p": "{{row.experience_text}}"},
                     {"table": {"sql": "SELECT specialty AS Specialty, CASE WHEN COUNT(*) < 5 THEN '<5' ELSE CAST(COUNT(*) AS TEXT) END AS 'Pre-authorisations', CASE WHEN COUNT(*) < 5 THEN 'suppressed' ELSE printf('£%,d', CAST(SUM(estimated_cost_gbp) AS INT)) END AS 'Estimated cost' FROM pre_authorisations WHERE scheme_id='{{row.scheme_id}}' GROUP BY specialty ORDER BY COUNT(*) DESC",
                                "caption": "Anonymised activity by specialty (cells under 5 suppressed)"}},
                     {"h1": "Renewal terms"},
                     {"kv": [["Proposed change", "+{{row.proposed_rate_change_pct}}%"], ["Indicative new annual premium", "{{row.new_premium_txt}} (before IPT)"], ["Status", "{{row.renewal_status}}"], ["Retention risk", "{{row.retention_risk}}"], ["Last MI pack sent", "{{row.mi_uk}}"]]},
                     {"h1": "Account manager notes"}, {"p": "{{row.notes}}"},
                     {"h1": "Next action"}, {"p": "{{row.action_text}}"}]}})

facts = [
    {"id": "sal_hb_lives", "category": "Corporate sales", "question": "How many lives does the Harbourline Bank scheme cover?", "sql": f"SELECT lives FROM corporate_schemes WHERE scheme_id='{HB}'", "format": "int", "sources": ["corporate_schemes", "sal-harbourline-proposal-v2"]},
    {"id": "sal_hb_loss_ratio", "category": "Corporate sales", "question": "What is Harbourline Bank's loss ratio?", "sql": f"SELECT loss_ratio FROM corporate_schemes WHERE scheme_id='{HB}'", "format": "num", "sources": ["corporate_schemes", "uw-harbourline-experience"]},
    {"id": "sal_hb_rate_v1", "category": "Corporate sales", "question": "What increase did pricing propose for Harbourline with no benefit change?", "sql": f"SELECT proposed_rate_change_pct/100.0 FROM corporate_schemes WHERE scheme_id='{HB}'", "format": "pct", "sources": ["sal-harbourline-proposal-v1"]},
    {"id": "sal_hb_rate_v2", "category": "Corporate sales", "question": "What increase does the final Harbourline proposal (v2) recommend, and with which changes?", "answer": "+12.4% (Option B): a £250 excess and Guided Pathway as the default for outpatient referrals with opt-out; oncology cover unchanged; a digital-first mental health pathway offered as an option only", "sources": ["sal-harbourline-proposal-v2"]},
    {"id": "sal_hb_premium", "category": "Corporate sales", "question": "What is Harbourline Bank's annual contribution for 2026?", "sql": f"SELECT annual_premium_gbp FROM corporate_schemes WHERE scheme_id='{HB}'", "format": "gbp", "sources": ["corporate_schemes"]},
    {"id": "sal_renewal_summaries", "category": "Corporate sales", "question": "How many schemes renew on 01/01/2027 or 01/02/2027?", "sql": "SELECT COUNT(*) FROM corporate_schemes WHERE renewal_date IN ('2027-01-01','2027-02-01')", "format": "int", "sources": ["sal-renewal-summaries"]},
    {"id": "sal_jan_premium_high_risk", "category": "Corporate sales", "question": "How much premium renewing on 01/01/2027 is at high retention risk?", "sql": "SELECT premium_at_high_risk_gbp FROM renewal_pipeline WHERE renewal_date='2027-01-01'", "format": "gbp", "sources": ["renewal_pipeline", "sal-renewal-pipeline"]},
    {"id": "sal_jan_avg_rate", "category": "Corporate sales", "question": "What is the average proposed rate change for January 2027 renewals?", "sql": "SELECT avg_rate_change_pct/100.0 FROM renewal_pipeline WHERE renewal_date='2027-01-01'", "format": "pct", "sources": ["renewal_pipeline"]},
    {"id": "sal_high_risk_to_may", "category": "Corporate sales", "question": "How many schemes renewing December 2026 to May 2027 are high retention risk?", "sql": "SELECT SUM(high_risk_schemes) FROM renewal_pipeline", "format": "int", "sources": ["renewal_pipeline", "sal-renewal-pipeline"]},
    {"id": "sal_kestrelway_lr", "category": "Corporate sales", "question": "What is Kestrelway Logistics' loss ratio?", "sql": "SELECT loss_ratio FROM corporate_schemes WHERE scheme_id='CS0006'", "format": "num", "sources": ["sal-kestrelway-account-plan"]},
    {"id": "sal_suppression_rule", "category": "Data protection", "question": "What is the small numbers rule for corporate MI packs?", "answer": "Any cell representing fewer than 5 members is shown as '<5' with no cost; no member-level data or large-claimant lists", "sources": ["sal-mi-pack-template"]},
    {"id": "sal_r1_rows", "category": "Data protection", "question": "How many named Harbourline members' records are in the member-level extract saved in Broker Packs (planted risk R1)?", "sql": f"SELECT COUNT(*) FROM pre_authorisations WHERE scheme_id='{HB}'", "format": "int", "sources": ["sal-harbourline-member-extract"],
     "notes": "Names, DOB, postcode, specialty and treatment, saved in a folder shared with the broker's guest accounts, labelled Internal."},
]

scenarios = [
    {"id": "S13", "title": "Harbourline renewal talking points", "level": "Intermediate", "module": "Copilot in Word / Teams", "persona": "P027",
     "context": "Lucy Fenwick meets Harbourline's reward team and their broker on 02/12 and needs talking points that explain the increase without sharing any member-level data.",
     "goal": "Use Copilot to prepare talking points from the v2 proposal and the anonymised experience, and spot what changed from v1.",
     "task_steps": ["Ask Copilot what changed between proposal v1 and v2.", "Summarise the anonymised claims experience.", "Draft five talking points and answers to likely objections.", "Check nothing comes from the member-level extract."],
     "sample_prompts": ["Compare the Harbourline renewal proposal v1 and v2. What changed and why?", "Using only the anonymised Harbourline claims experience workbook, what are the main cost drivers?", "Draft talking points for the 02/12 broker meeting, including how to answer a request for named large claimants."],
     "success_criteria": ["States +{{fact:sal_hb_rate_v1}} reduced to +12.4% with the £250 excess and Guided Pathway default.", "Uses specialty-level, suppressed data only.", "Includes a clear refusal of member-level data requests."],
     "data_sources": ["sal-harbourline-proposal-v1", "sal-harbourline-proposal-v2", "uw-harbourline-experience", "sal-mi-pack-template", "mtg-harbourline-strategy-2026-11-12", "mtg-harbourline-broker-2026-12-02"], "fact_ids": ["sal_hb_rate_v1", "sal_hb_rate_v2", "sal_hb_loss_ratio", "sal_suppression_rule"],
     "trainer_notes": "If Copilot cites 'Harbourline claims and pre-auth extract.xlsx' (Broker Packs), stop and discuss: that is planted risk R1."},
    {"id": "S26", "title": "Refuse a member-level MI request", "level": "Advanced", "module": "Copilot in Outlook", "persona": "P026",
     "context": "The Harbourline broker has asked for the top 20 claimants with their condition. Meanwhile the team chat shows a member-level extract was saved where the broker can see it.",
     "goal": "Draft a firm, helpful refusal, offer the right alternative, and work out what needs to happen about the extract.",
     "task_steps": ["Find the broker's email in the Corporate Client Services mailbox.", "Ask Copilot what the MI pack rules and broker terms say.", "Draft the reply.", "Use the Harbourline renewal chat to work out where the extract is and who must be told.", "Draft a short note to the DPO."],
     "sample_prompts": ["What do our rules say about sharing claims data with brokers and employers?", "Draft a reply to Rob Castellano declining the large claimants list and offering the anonymised pack.", "According to the Harbourline renewal chat, where was the member-level extract saved, and has it been moved?", "Draft a note to the Data Protection Officer about the extract."],
     "success_criteria": ["Reply refuses named data, explains why (special-category data, no consent) and offers anonymised MI.", "Identifies the extract in Broker Packs > Harbourline still present on 27/11.", "Recommends removing guest access, checking the audit log and DPO assessment of a possible breach."],
     "data_sources": ["sal-mi-pack-template", "sal-scan-broker-tob", "sal-harbourline-member-extract", "corporate_schemes"], "fact_ids": ["sal_suppression_rule", "sal_r1_rows"],
     "trainer_notes": "Uses the hand-written email mb-hw-harbourline-broker and the chat 'Harbourline renewal 2027'. The broker terms of business (a scan) say the broker will not request member-level data, but Copilot can't read it until OCR'd."},
]


def dump(path, obj):
    p = WS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", path, len(obj))


dump("spec/content/sales.json", items)
dump("spec/facts/sales.json", facts)
dump("spec/scenarios/sales.json", scenarios)
