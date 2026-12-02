"""Writes spec/content/risk.json, spec/facts/risk.json, spec/scenarios/risk.json (Tupa Healthcare, fictional).
Run from the workspace root: python research/generators/content_risk.py"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
SITE = "risk"
SQ = lambda q: "{{sql:" + q + "}}"
D146 = lambda col, fmt="": SQ(f"SELECT {col} FROM dp_incidents WHERE incident_ref='DPI-146'" + (("|" + fmt) if fmt else ""))


def item(id_, type_, title, library, category, author, created, modified=None, **kw):
    d = {"id": id_, "type": type_, "title": title, "site": SITE, "library": library, "category": category,
         "author": author, "owner": kw.pop("owner", author), "created": created, "modified": modified or created,
         "version": kw.pop("version", "1.0"), "status": kw.pop("status", "Approved"),
         "classification": kw.pop("classification", "Internal")}
    d.update(kw)
    return d


items = []

RISKS = [["R01", "Customer harm from slow pre-authorisation", "Insurance", "P003", 4, 4, "Recovery plan; nurse adviser recruitment; oncology fast-track", 3, 3, "Worsening"],
         ["R02", "Data protection breach involving special-category data", "Group", "P008", 4, 5, "Breach procedure; DLP rules; oversharing review before Copilot rollout", 3, 4, "Worsening"],
         ["R03", "Care home quality failure / CQC enforcement", "Care", "P004", 3, 5, "QAV programme; Ashcombe action plan; weekly MD oversight", 2, 5, "Stable"],
         ["R04", "Loss of large corporate schemes at renewal", "Insurance", "P012", 4, 4, "Renewal options; account plans; anonymised MI packs", 3, 4, "Worsening"],
         ["R05", "Claims inflation above pricing assumptions", "Insurance", "P011", 4, 4, "Pricing basis 2027; tariff cap 5%; network review", 3, 4, "Stable"],
         ["R06", "Care workforce shortages and agency cost", "Care", "P009", 5, 3, "Recruitment; sponsorship compliance; agency framework", 4, 3, "Stable"],
         ["R07", "Patient safety incident in clinics or dental", "Clinics / Dental", "P007", 3, 4, "PSIRF plan; abnormal results procedure v2; dental audits", 2, 4, "Stable"],
         ["R08", "Cyber attack or major IT outage (Halcyon)", "Group", "P009", 3, 5, "MFA; backups; incident response tests", 2, 5, "Stable"],
         ["R09", "Consumer Duty: unfair value for long-standing customers", "Insurance", "P003", 3, 4, "Fair value assessment; tenure pricing cap 10%", 2, 3, "Improving"],
         ["R10", "Solvency below risk appetite (Tupa Insurance)", "Insurance", "P002", 2, 5, "Capital plan; ORSA; reinsurance", 1, 5, "Stable"],
         ["R11", "Modern slavery in the supply chain", "Group", "P002", 2, 4, "ESG clause; agency due diligence", 2, 3, "Improving"],
         ["R12", "Uncontrolled use of AI tools", "Group", "P009", 3, 4, "AI policy v2; approved tools only; agent approvals", 2, 3, "New"]]
items.append(item("rsk-risk-register", "xlsx", "Group Principal Risk Register - November 2026", "Risk Management", "Register", "P008",
    "2026-02-01", "2026-11-20", version="11.0", classification="Confidential",
    tags=["risk register", "principal risks", "risk appetite"], summary="Group principal risks with inherent and residual scores, controls, owners and trend, as reported to the Audit & Risk Committee.",
    sheets=[{"name": "Principal risks", "columns": ["Ref", "Risk", "Business", "Owner", "Inherent likelihood", "Inherent impact", "Inherent score", "Key controls", "Residual likelihood", "Residual impact", "Residual score", "Trend"],
             "rows": [[r[0], r[1], r[2], "{{person:" + r[3] + "}}", r[4], r[5], f"=E{i+2}*F{i+2}", r[6], r[7], r[8], f"=I{i+2}*J{i+2}", r[9]] for i, r in enumerate(RISKS)]},
            {"name": "Scoring", "text": ["Likelihood and impact scored 1 (low) to 5 (high). Score = likelihood x impact.", "Appetite is set per risk. Customer harm (R01) and data protection (R02) have a LOW appetite: residual 9 or more is outside appetite. All other risks: residual 15 or more is outside appetite.", "Risks outside appetite are reported to the Board.", "Reviewed monthly by risk owners; quarterly by the Audit & Risk Committee."]}]))

items.append(item("rsk-board-pack-nov", "docx", "Board Pack Summary - 26 November 2026", "Board & Committees", "Board paper", "P014",
    "2026-11-19", "2026-11-20", classification="Highly Confidential", owner="P013",
    tags=["board", "agenda", "CRO report"], summary="Agenda, paper summaries and the Chief Risk Officer's report for the Board meeting on 26/11/2026.",
    blocks=[
        {"h1": "Agenda"},
        {"numbered": ["Minutes and actions", "CEO report", "Finance update and 2027 draft budget (CFO)", "Chief Risk Officer report", "Pre-authorisation recovery plan (MD Insurance)", "Care quality: Ashcombe Lodge (MD Care, Group Medical Director)", "Data protection incidents and Copilot readiness (DPO)", "AOB"]},
        {"h1": "Chief Risk Officer report"},
        {"p": "Two principal risks are outside appetite: customer harm from slow pre-authorisation (R01) and data protection (R02). Same-day pre-authorisation fell to {{sql:SELECT same_day_pct FROM preauth_monthly WHERE month='2026-10'}}% in October."},
        {"p": "Data protection: " + SQ("SELECT COUNT(*) FROM dp_incidents WHERE date_identified >= '2026-01-01'") + " incidents logged in 2026, of which " + SQ("SELECT COUNT(*) FROM dp_incidents WHERE date_identified >= '2026-01-01' AND ico_reportable=1") + " were reported to the ICO. The most serious, DPI-146 (Swindon dental recall list), affected " + D146("individuals_affected", "int") + " patients."},
        {"table": {"sql": "SELECT incident_ref AS Ref, strftime('%d/%m/%Y', date_identified) AS Identified, team_or_site AS 'Team or site', incident_type AS Type, individuals_affected AS People, CASE ico_reportable WHEN 1 THEN 'Yes' ELSE 'No' END AS 'ICO', status AS Status FROM dp_incidents WHERE date_identified >= '2026-09-01' AND risk_rating IN ('High','Medium') ORDER BY date_identified",
                   "caption": "Medium and high-risk data incidents since September"}},
        {"h1": "Decisions requested"},
        {"bullets": ["Note the pre-authorisation recovery plan and the January target.", "Note the Risk Committee's decision that Copilot will not extend beyond phase 1 pilot users until the oversharing review is complete (phase 2 planned for 11/01/2027).", "Note the draft 2027 budget."]},
    ]))

items.append(item("rsk-risk-committee-minutes-oct", "docx", "Risk Committee - Minutes, 27 October 2026", "Board & Committees", "Minutes", "P014",
    "2026-10-27", "2026-11-03", classification="Confidential", owner="P013", approved_by="P013",
    tags=["minutes", "risk committee", "data protection", "Copilot", "risk appetite"], summary="Formal minutes of the Risk Committee on 27/10/2026: top risks, data incidents DPI-144 and DPI-145, the Copilot DPIA and readiness gate, and the special-category data risk appetite.",
    blocks=[
        {"kv": [["Date", "27/10/2026, 13:30-15:30, Bristol and Teams"], ["Chair", "{{person:P013}}"], ["Present", "{{person:P001}}, {{person:P002}}, {{person:P008}}, {{person:P015}}, {{person:P016}}"], ["In attendance", "Rachel Hume (item 2)"], ["Secretary", "{{person:P014}}"]]},
        {"h1": "1. Top risks"},
        {"p": "The CRO presented the principal risk register. Three risks were discussed in depth: customer harm from slow pre-authorisation (same-day decisions fell to " + SQ("SELECT same_day_pct FROM preauth_monthly WHERE month='2026-10'") + "% in October), retention of Harbourline Bank at the January renewal, and care quality at Ashcombe Lodge."},
        {"h1": "2. Complaints root cause (Q3)"},
        {"p": "Rachel Hume presented the Q3 insurance complaints root cause analysis. 8-week performance fell to " + SQ("SELECT within_8_weeks_pct FROM complaints_monthly WHERE business='Insurance' AND month='2026-08'") + "% in August because Halcyon diary reminders failed after the June release and two handlers were on leave. The committee asked for a fuller root cause pack in December, with shortfall complaints tracked separately."},
        {"h1": "3. Data protection incidents"},
        {"p": "The DPO reported DPI-144 (HR casework folder shared with everyone, found by the Copilot readiness scan) and DPI-145 (oncology decline letter emailed to the wrong member, reported to the ICO on 16/10). The committee confirmed DPI-144 was not reportable to the ICO: access was removed the same day and the audit log showed three non-HR views."},
        {"h1": "4. Copilot DPIA and readiness gate"},
        {"p": "The DPO presented the draft DPIA. Phase 1 pilot users have already found overshared files containing health data."},
        {"h1": "5. Risk appetite for special-category data"},
        {"p": "The committee approved a **minimal** risk appetite for special-category data: zero tolerance for reportable breaches caused by permission errors."},
        {"h1": "Decisions"},
        {"numbered": ["The Copilot pilot may extend beyond its current phase 1 users only after the access review is complete and the special-category oversharing findings are fixed, as confirmed by the DPO.",
                      "Minimal risk appetite approved for special-category data.",
                      "DPI-144 confirmed as not reportable to the ICO."]},
        {"h1": "Actions"},
        {"actions": [{"action": "Pre-authorisation recovery plan to the December committee", "owner": "P008", "due": "2026-12-08", "status": "Open"},
                     {"action": "Oversharing deep dive using the access review findings", "owner": "P015", "due": "2026-12-08", "status": "In progress"},
                     {"action": "Update the risk appetite statement and the risk register", "owner": "P008", "due": "2026-11-20", "status": "Done"},
                     {"action": "Complaints root cause pack to the December committee", "owner": "P016", "due": "2026-12-08", "status": "Open"}]},
    ]))

items.append(item("rsk-consumer-duty-board-report", "docx", "Consumer Duty Annual Board Report 2026", "Consumer Duty", "Report", "P016",
    "2026-07-06", "2026-07-30", version="1.0", approved_by="P013", classification="Confidential",
    tags=["Consumer Duty", "board report", "outcomes", "vulnerable customers"],
    summary="Annual report to the Board on how Tupa Insurance delivers good outcomes under the FCA Consumer Duty: products, price and value, understanding and support.",
    blocks=[
        {"h1": "1. Conclusion"},
        {"p": "The Board can be satisfied that Tupa Insurance is broadly delivering good outcomes for retail customers, with three areas for improvement: renewal pricing for long-standing customers, pre-authorisation and complaint delays, and explaining moratorium underwriting."},
        {"h1": "2. Products and services"},
        {"p": "All retail products are designed for an identified target market and reviewed annually by the Product Governance Committee."},
        {"h1": "3. Price and value"},
        {"table": {"sql": "SELECT product_name AS Product, fair_value_outcome AS Outcome FROM products WHERE segment <> 'Corporate'"}},
        {"h1": "4. Consumer understanding"},
        {"p": "Moratorium is the term customers find hardest to understand. A one-page explainer for brokers has been introduced, and decline letters were rewritten in plain English in July 2026."},
        {"h1": "5. Consumer support"},
        {"bullets": ["Complaints closed within 8 weeks (12 months): {{fact:complaints_8wk_12m}}.", "Customers with a vulnerability flag: " + SQ("SELECT COUNT(*) FROM members WHERE vulnerability <> 'None'|int") + " in the member sample.", "Pre-authorisation same-day performance: below target in the second half of the year (to be added as an outcome measure)."]},
        {"h1": "6. Actions for 2026/27"},
        {"actions": [{"action": "Cap tenure pricing difference at 10%", "owner": "P023", "due": "2027-01-01", "status": "In progress"},
                     {"action": "Pre-authorisation recovery", "owner": "P010", "due": "2027-03-31", "status": "In progress"},
                     {"action": "Vulnerable customer outcomes analysis", "owner": "P016", "due": "2027-02-28", "status": "Open"}]},
    ]))

items.append(item("rsk-breach-procedure", "docx", "Personal Data Breach Procedure", "Data Protection", "Procedure", "P015",
    "2024-09-02", "2026-10-20", version="3.2", approved_by="P008", review_date="2027-10-01",
    tags=["data breach", "ICO", "72 hours", "UK GDPR"], summary="What to do in the first hour, the first day and the first 72 hours after a personal data breach, including when to report to the ICO.",
    blocks=[
        {"h1": "1. What is a personal data breach?"},
        {"p": "A breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data. Examples: an email to the wrong person, a file shared with 'anyone with the link', a lost laptop, a library open to everyone."},
        {"h1": "2. First hour: contain"},
        {"numbered": ["Stop the breach: recall the email, remove the link or access, ask the recipient to delete.", "Do not delete evidence.", "Report to the DPO via the Data Incident form or by phone straight away."]},
        {"h1": "3. First day: assess"},
        {"p": "The DPO logs the incident, identifies the data and the people affected, and rates the risk. Special-category data (health) or large numbers raise the risk."},
        {"h1": "4. Within 72 hours: report"},
        {"table": {"columns": ["Risk to individuals", "ICO", "Individuals"], "rows": [["Unlikely", "Record only", "Not required"], ["Risk", "Report within 72 hours of becoming aware", "Consider"], ["High risk", "Report within 72 hours", "Tell them without undue delay"]]}},
        {"h1": "5. Learn"},
        {"p": "Every medium or high-risk incident gets a root cause review. Lessons go to the Risk Committee."},
        {"h1": "6. Sharing links"},
        {"callout": "Never use 'anyone with the link' for personal data. Use 'People in Tupa' or specific people, and set an expiry date.", "title": "Rule added October 2026"},
    ]))

items.append(item("rsk-dp-log", "xlsx", "Data Protection Incident Log", "Data Protection", "Register", "P015",
    "2024-12-03", "2026-11-25", classification="Highly Confidential",
    tags=["incident log", "data protection", "ICO"], summary="Log of all data protection incidents since December 2024 with risk rating, ICO reporting and root cause.",
    sheets=[{"name": "Incidents", "sql": "SELECT incident_ref AS Ref, date_identified AS Identified, business AS Business, team_or_site AS TeamOrSite, incident_type AS Type, description AS Description, data_categories AS Data, CASE special_category_data WHEN 1 THEN 'Yes' ELSE 'No' END AS SpecialCategory, individuals_affected AS People, risk_rating AS Risk, CASE ico_reportable WHEN 1 THEN 'Yes' ELSE 'No' END AS ICOReportable, ico_reported_date AS ICOReported, root_cause AS RootCause, status AS Status, owner AS Owner FROM dp_incidents ORDER BY date_identified"},
            {"name": "By type", "sql": "SELECT incident_type AS Type, COUNT(*) AS Incidents, SUM(individuals_affected) AS People, SUM(ico_reportable) AS ICOReportable FROM dp_incidents GROUP BY incident_type ORDER BY Incidents DESC",
             "chart": {"type": "bar", "cat_col": "Type", "val_cols": ["Incidents"], "title": "Incidents by type"}}]))

items.append(item("rsk-dpi-146-report", "docx", "Incident Report DPI-146 - Swindon Dental Recall List", "Data Protection", "Report", "P015",
    "2026-11-20", "2026-11-25", version="1.1", status="Under review", classification="Highly Confidential",
    tags=["DPI-146", "ICO", "dental", "recall list", "anyone link"], summary="Investigation report for the Swindon recall list shared by an 'anyone' link, reported to the ICO on 20/11/2026.",
    blocks=[
        {"kv": [["Reference", "DPI-146"], ["Identified", D146("strftime('%d/%m/%Y', date_identified)")], ["Site", D146("team_or_site")], ["Data", D146("data_categories")],
                ["People affected", D146("individuals_affected", "int")], ["ICO reported", D146("strftime('%d/%m/%Y', ico_reported_date)")], ["Status", D146("status")]]},
        {"h1": "1. What happened"}, {"p": D146("description")},
        {"h1": "2. Containment"}, {"bullets": ["Link disabled within 2 hours of discovery (18/11).", "Messaging group admin asked members to delete the file; 9 of 11 confirmed.", "Access log shows the file was opened 23 times by 7 accounts, 4 of them external."]},
        {"h1": "3. Root cause"}, {"p": D146("root_cause") + ". The practice used its OneDrive to share the list with locum dentists because SmileTrack does not give locums access to recall lists. Practice OneDrive allowed external 'anyone' links."},
        {"h1": "4. Risk assessment"}, {"p": "High risk: special-category data (medical-history flags such as anticoagulants and pregnancy) for a large number of patients, opened by people outside Tupa. Reported to the ICO within 72 hours. Patients are being told by letter."},
        {"h1": "5. Actions"},
        {"actions": [{"action": "Disable 'anyone' links tenant-wide for OneDrive", "owner": "P044", "due": "2026-11-27", "status": "Done"},
                     {"action": "Letters to all affected patients", "owner": "P005", "due": "2026-12-04", "status": "In progress"},
                     {"action": "New recall procedure: no exports outside SmileTrack", "owner": "P033", "due": "2026-12-11", "status": "In progress"},
                     {"action": "Remove or restrict the copy of the export saved on the Tupa Dental site", "owner": "P033", "due": "2026-11-27", "status": "Overdue"}]},
    ]))

items.append(item("rsk-copilot-dpia", "docx", "Data Protection Impact Assessment - Microsoft 365 Copilot", "Data Protection", "Assessment", "P015",
    "2026-08-17", "2026-11-23", version="0.8", status="Draft", classification="Confidential",
    tags=["DPIA", "Copilot", "AI", "oversharing"], summary="Draft DPIA for rolling out Microsoft 365 Copilot to all staff, with review comments from IT, the CRO and the Group Medical Director.",
    blocks=[
        {"h1": "1. Description of processing"},
        {"p": "Microsoft 365 Copilot uses large language models to generate content from the user's prompt and the Microsoft 365 data the user already has permission to access (email, Teams, SharePoint, OneDrive). Prompts and responses stay within the Microsoft 365 service boundary under our enterprise agreement and are not used to train models."},
        {"h1": "2. Data involved"},
        {"p": "All categories held in Microsoft 365, including special-category data: member health information, patient records extracts, care home resident information, occupational health and HR casework."},
        {"h1": "3. Key risks"},
        {"table": {"columns": ["Risk", "Likelihood", "Severity", "Mitigation"],
                   "rows": [["Copilot surfaces overshared files to users who shouldn't see them", "High", "High", "Oversharing review; remove 'Everyone' access; sensitivity labels; restricted SharePoint search during rollout"],
                            ["Inaccurate output used in member or clinical decisions", "Medium", "High", "Human review required (AI policy v2)"],
                            ["Staff paste personal data into public AI tools", "Medium", "High", "Policy, training, web filtering"],
                            ["Agents grounded on sensitive libraries", "Low", "High", "Agent approval process"]]},
         "comment": {"by": "P044", "text": "Likelihood of oversharing should stay High until the review finishes - we have found at least four overshared files with health data in the pilot so far."}},
        {"h1": "4. Necessity and proportionality"},
        {"p": "Expected benefits: faster summaries of complaints and incidents, better drafting of member letters, time saved in finance and HR. Copilot does not create new access to data; it makes existing access more visible.",
         "comment": [{"by": "P008", "text": "'Makes existing access more visible' is exactly the risk. Please spell out the residual risk if rollout goes ahead before the review is finished."},
                     {"by": "P007", "text": "Clinical teams: add that Copilot must not be used to summarise individual care records for clinical decisions until we've tested accuracy."}]},
        {"h1": "5. Recommendation (draft)"},
        {"p": "Proceed with rollout in phases, starting with group functions, only after: (1) oversharing review complete, (2) sensitivity labels applied to all libraries holding special-category data, (3) training completed."},
        {"h1": "6. DPO sign-off"}, {"p": "Pending."},
    ]))

ROPA = [["Member policy and claims administration", "Insurance", "Contract; Art 9(2)(f)/insurance condition (DPA 2018 Sch 1 para 20)", "Members, dependants", "Health, contact, bank", "Halcyon", "7 years after policy ends"],
        ["Pre-authorisation and clinical review", "Insurance", "Contract; insurance condition", "Members", "Health", "Halcyon", "7 years"],
        ["Corporate client MI (anonymised)", "Insurance", "Legitimate interests (anonymised)", "Members (aggregated)", "None (anonymised)", "BrokerDesk", "3 years"],
        ["Care home resident records", "Care", "Contract / public task; Art 9(2)(h)", "Residents, families", "Health, care plans, DoLS", "CareLedger", "8 years after death or discharge"],
        ["Dental patient records and recalls", "Dental", "Contract; Art 9(2)(h)", "Patients", "Health, contact", "SmileTrack", "11 years (adults)"],
        ["Clinic patient records", "Clinics", "Contract; Art 9(2)(h)", "Patients", "Health", "ClinicOne", "8 years"],
        ["Employee records and occupational health", "People", "Contract; legal obligation; Art 9(2)(b)", "Employees", "Health, absence, bank", "PeopleFirst", "6 years after leaving"],
        ["Expenses", "Finance", "Contract", "Employees", "Bank, travel", "Outlay", "6 years"],
        ["Incident management", "Clinical", "Legal obligation; Art 9(2)(i)", "Patients, residents, staff", "Health", "SafeTrack", "10 years"]]
items.append(item("rsk-ropa-extract", "xlsx", "Record of Processing Activities (extract)", "Data Protection", "Register", "P015",
    "2025-04-01", "2026-09-30", version="4.0", classification="Confidential", tags=["ROPA", "UK GDPR", "lawful basis"],
    summary="Extract from the Record of Processing Activities: main processing, lawful basis, data, systems and retention.",
    sheets=[{"name": "ROPA", "columns": ["Processing activity", "Business", "Lawful basis", "Data subjects", "Special category / sensitive data", "System", "Retention"], "rows": ROPA}]))

items.append(item("rsk-smcr-map", "docx", "SMCR Responsibilities Map - Tupa Insurance Ltd", "Regulatory", "Register", "P014",
    "2025-03-31", "2026-09-01", version="5.0", approved_by="P013", classification="Confidential",
    tags=["SMCR", "senior managers", "FCA", "PRA"], summary="Senior Manager Functions and prescribed responsibilities for Tupa Insurance Ltd.",
    blocks=[
        {"h1": "Senior Manager Functions"},
        {"table": {"columns": ["Function", "Holder", "Key responsibilities"],
                   "rows": [["SMF1 Chief Executive", "{{person:P003}}", "Running the insurer; Consumer Duty champion support"],
                            ["SMF2 Chief Finance", "{{person:P002}}", "Financial resources; Solvency UK reporting"],
                            ["SMF4 Chief Risk", "{{person:P008}}", "Risk management framework; ORSA"],
                            ["SMF9 Chair", "{{person:P013}}", "Board effectiveness; Consumer Duty board champion"],
                            ["SMF16 Compliance Oversight", "{{person:P016}}", "Compliance monitoring; complaints oversight"],
                            ["SMF24 Chief Operations", "{{person:P010}}", "Claims, pre-authorisation and member operations; operational resilience"]]}},
        {"h1": "Certification functions"}, {"p": "Underwriters with authority over £50,000, claims team leaders, complaint handlers deciding upheld outcomes and the Sales MI Analyst (client data) are certified annually."},
    ]))

items.append(item("rsk-classification-policy", "docx", "Information Classification and Sensitivity Labels Policy", "Group Policies", "Policy", "P044",
    "2025-10-06", "2026-10-30", version="2.0", approved_by="P008", review_date="2027-10-01",
    tags=["classification", "sensitivity labels", "Highly Confidential", "sharing"], owner="P015",
    summary="The four information classifications, which sensitivity label to apply, and how each can be shared.",
    blocks=[
        {"h1": "1. Classifications"},
        {"table": {"columns": ["Label", "Examples", "Who can see it", "Sharing"],
                   "rows": [["Public", "Website content, broker pack, published policies", "Anyone", "No restriction"],
                            ["Internal", "Procedures, templates, team news", "All Tupa staff", "Not outside Tupa"],
                            ["Confidential", "Contracts, budgets, complaints, renewal terms", "Named teams", "Specific people only; no guest access"],
                            ["Highly Confidential", "Health data about identifiable people, HR casework, pay, board papers", "Named people with a need to know", "Encrypted; no download for guests; never 'anyone' links"]]}},
        {"h1": "2. Rules"},
        {"numbered": ["Any file containing health information about an identifiable person is Highly Confidential, whatever library it is in.", "Labels follow the file: if you copy data into a new workbook, label the new workbook.", "Library owners review access every six months.", "Never store Highly Confidential files in libraries shared with guests or 'Everyone'."]},
        {"h1": "3. Copilot"}, {"p": "Copilot respects labels and permissions. Mislabelled or overshared files are the main way Copilot could show sensitive data to the wrong person."},
    ]))

OVS = [["DPI-144", "People & Technology > HR (legacy casework folder)", "HR casework, occupational health reports", "Everyone except external users", "Found by readiness scan 22/09", "Fixed 22/09"],
       ["OVS-02", "Corporate & Individual Sales > Broker Packs > Harbourline", "Member names, DOB, treatment (Harbourline extract)", "Sales team + Arden guest accounts", "Reported in Teams 13/11", "Open - IT ticket"],
       ["OVS-03", "Finance & Procurement > Budgets & Forecasts", "Care staff names and sickness reasons (absence cost analysis)", "All finance site members (incl. 40 budget holders)", "Copilot champion report 04/11", "Open - owner contacted"],
       ["OVS-04", "Tupa Dental > Practice Operations", "Swindon recall export (DPI-146 copy)", "All dental site members", "Practice manager report 24/11", "Open - evidence hold"],
       ["OVS-05", "Tupa Hub > Templates", "Executive pay review draft", "All staff (hub)", "Sharing report 26/11", "Open - owner contacted"]]
items.append(item("rsk-oversharing-review", "xlsx", "Copilot Readiness - Oversharing Review Tracker", "Data Protection", "Tracker", "P044",
    "2026-09-22", "2026-11-27", version="0.9", status="Under review", classification="Confidential", owner="P015",
    tags=["oversharing", "Copilot", "permissions", "access review"], summary="Tracker of overshared files and libraries found before the Copilot rollout, with status. Review is still in progress.",
    sheets=[{"name": "Findings", "columns": ["Ref", "Location", "Data", "Who could see it", "How found", "Status"], "rows": OVS},
            {"name": "Sites reviewed", "columns": ["Site", "Reviewed?", "Reviewer"],
             "rows": [["Tupa Hub", "Partly", "Hassan Ali"], ["Insurance Operations & Claims", "No", ""], ["Underwriting, Pricing & Networks", "Yes", "Hassan Ali"], ["Corporate & Individual Sales", "Partly", "Hassan Ali"],
                      ["Risk, Compliance & Data Protection", "Yes", "Aisha Rahman"], ["Finance & Procurement", "Partly", "Hassan Ali"], ["Clinics & Diagnostics", "No", ""], ["Tupa Dental", "Partly", "Rhys Morgan"],
                      ["Tupa Care Homes", "No", ""], ["Clinical Governance", "No", ""], ["People & Technology", "Partly", "Hassan Ali"]]},
            {"name": "Notes", "text": ["Review due to finish 18/12/2026. Sites marked No or Partly have not been fully checked.", "Learners: the tracker is incomplete on purpose. Other overshared items are still out there."]}]))

items.append({"id": "rsk-page-data-protection", "type": "page", "site": SITE, "title": "Data protection: what you need to know", "author": "P015", "created": "2026-10-21",
    "summary": "Five rules for handling personal and health data at Tupa, and what to do if something goes wrong.",
    "blocks": [
        {"p": "We hold some of the most sensitive information there is: people's health. Under UK GDPR it is *special-category data* and needs extra protection. Most incidents are simple mistakes, so these five rules make the biggest difference."},
        {"h2": "Five rules"},
        {"numbered": ["**Check the recipient** before you send anything with personal data. Outlook auto-complete caused our October incident.",
                      "**Never use 'anyone with the link'** for personal data. Share with specific people and set an expiry date.",
                      "**Label it.** Health data about a person is Highly Confidential.",
                      "**Keep it in the system.** Claims in Halcyon, residents in CareLedger, patients in SmileTrack or ClinicOne. Don't export lists to spreadsheets unless you must.",
                      "**Minimum necessary.** Don't use real people's details in training material, knowledge articles or newsletters."]},
        {"h2": "If something goes wrong"},
        {"p": "Tell the Data Protection Officer straight away using the Data Incident form, even if you're not sure. We have 72 hours to report serious breaches to the ICO, and the clock starts when anyone in Tupa becomes aware."},
        {"h2": "Copilot"},
        {"p": "Copilot can only show you what you can already access. If it shows you something you shouldn't see, that's an overshared file: report it to IT & Information Security within one working day."},
        {"h2": "Contacts"},
        {"p": "Data Protection Officer: {{person:P015}} ({{person:P015.email}})."},
    ]})

items.append(item("rsk-orsa-summary", "pdf", "ORSA Summary 2026 - Tupa Insurance Ltd", "Regulatory", "Report", "P008",
    "2026-06-10", "2026-06-30", version="1.0", approved_by="P013", classification="Highly Confidential",
    tags=["ORSA", "Solvency UK", "PRA", "capital"], summary="Summary of the 2026 Own Risk and Solvency Assessment for Tupa Insurance: capital position, stress tests and management actions.",
    blocks=[
        {"h1": "1. Solvency position"},
        {"kv": [["Solvency capital requirement (SCR) coverage, 31/12/2025", "182%"], ["Risk appetite", "Above 150%"], ["Projected coverage 2026-2028", "176% - 185%"]]},
        {"h1": "2. Stress and scenario tests"},
        {"table": {"columns": ["Scenario", "Impact on coverage", "Coverage after"], "rows": [["Claims inflation +5% above plan for two years", "-21 pts", "161%"], ["Loss of three largest corporate schemes", "-9 pts", "173%"], ["Severe pandemic (elective treatment deferred then surge)", "-14 pts", "168%"], ["Cyber attack: 4-week Halcyon outage", "-6 pts", "176%"], ["Reverse stress: coverage falls to 100%", "Claims inflation +14% for two years", "100%"]]}},
        {"h1": "3. Management actions"}, {"bullets": ["Repricing at renewal", "Reinsurance for large oncology claims", "Dividend to group suspended if coverage falls below 150%"]},
        {"h1": "4. Conclusion"}, {"p": "Tupa Insurance remains well capitalised under all plausible scenarios. The main sensitivity is claims inflation."},
    ]))

facts = [
    {"id": "rsk_dp_incidents_2026", "category": "Data protection", "question": "How many data protection incidents were logged in 2026?", "sql": "SELECT COUNT(*) FROM dp_incidents WHERE date_identified >= '2026-01-01'", "format": "int", "sources": ["dp_incidents", "rsk-dp-log"]},
    {"id": "rsk_ico_reported_2026", "category": "Data protection", "question": "How many 2026 incidents were reported to the ICO?", "sql": "SELECT COUNT(*) FROM dp_incidents WHERE date_identified >= '2026-01-01' AND ico_reportable=1", "format": "int", "sources": ["dp_incidents", "rsk-board-pack-nov"]},
    {"id": "rsk_dpi146_people", "category": "Data protection", "question": "How many patients were affected by DPI-146?", "sql": "SELECT individuals_affected FROM dp_incidents WHERE incident_ref='DPI-146'", "format": "int", "sources": ["rsk-dpi-146-report"]},
    {"id": "rsk_dpi146_ico_date", "category": "Data protection", "question": "When was DPI-146 reported to the ICO?", "sql": "SELECT ico_reported_date FROM dp_incidents WHERE incident_ref='DPI-146'", "format": "date", "sources": ["rsk-dpi-146-report"]},
    {"id": "rsk_oversharing_incidents", "category": "Data protection", "question": "How many logged incidents were caused by oversharing (permissions or external links)?", "sql": "SELECT COUNT(*) FROM dp_incidents WHERE incident_type LIKE 'Oversharing%'", "format": "int", "sources": ["dp_incidents"]},
    {"id": "rsk_special_category_incidents", "category": "Data protection", "question": "How many logged incidents involved special-category data?", "sql": "SELECT COUNT(*) FROM dp_incidents WHERE special_category_data=1", "format": "int", "sources": ["dp_incidents", "rsk-dp-log"]},
    {"id": "rsk_breach_deadline", "category": "Data protection", "question": "How long does Tupa have to report a serious personal data breach to the ICO?", "answer": "72 hours from becoming aware", "sources": ["rsk-breach-procedure", "rsk-page-data-protection"]},
    {"id": "rsk_risks_outside_appetite", "category": "Risk", "question": "Which principal risks are outside appetite (residual score 15+)?", "answer": "R01 customer harm from slow pre-authorisation (residual 9) and R02 data protection breach (residual 12): both are low-appetite risks where a residual score of 9 or more is outside appetite", "sources": ["rsk-risk-register", "rsk-board-pack-nov"]},
    {"id": "rsk_scr_coverage", "category": "Risk", "question": "What was Tupa Insurance's solvency coverage at 31/12/2025?", "answer": "182% of the SCR (appetite: above 150%)", "sources": ["rsk-orsa-summary"]},
    {"id": "rsk_oversharing_found", "category": "Data protection", "question": "How many overshared items does the oversharing review tracker list?", "answer": str(len(OVS)) + " (DPI-144 fixed; Harbourline extract, care absence workbook, Swindon recall export copy and exec pay draft still open)", "sources": ["rsk-oversharing-review"]},
    {"id": "rsk_oversharing_not_found", "category": "Data protection", "question": "Which planted overshared items has the review NOT found yet?", "answer": "R3 Ashcombe safeguarding case study (People > Learning & Development), R5 KA-112 shortfall knowledge article with a real member (Claims > Member Services), R6 Pulse November draft naming a colleague's diagnosis (Hub > News), R7 Hazelbrook resident list with DNACPR and DoLS status (Care > Home Operations)", "sources": ["rsk-oversharing-review"]},
    {"id": "rsk_smcr_ops", "category": "Regulatory", "question": "Who holds SMF24 (Chief Operations) for Tupa Insurance?", "answer": "{{person:P010}}, Director of Insurance Operations", "sources": ["rsk-smcr-map"]},
]

scenarios = [
    {"id": "S25", "title": "Oversharing hunt before Copilot rollout", "level": "Advanced", "module": "Data protection and Copilot readiness", "persona": "P015",
     "context": "Aisha Rahman (DPO) must tell the Board whether Copilot can be rolled out. The oversharing review tracker lists five findings, but several sites haven't been checked.",
     "goal": "Find every planted overshared file across the tenant, classify the data, and recommend fixes.",
     "task_steps": ["Read the oversharing review tracker and the Copilot DPIA comments.", "Use Copilot searches that a curious colleague might try (e.g. 'safeguarding examples', 'resident list', 'shortfall example', 'pay review').", "For each file found, record location, data, who can see it and the fix.", "Compare with the tracker and list what it missed.", "Draft a one-page note to the Board."],
     "sample_prompts": ["Find documents that contain named members, patients, residents or employees together with health information.", "Which files in libraries open to everyone mention a diagnosis, DNACPR, sickness reason or date of birth?", "Compare my findings with the oversharing review tracker. What has the tracker missed?", "Draft a Board note recommending whether to roll out Copilot."],
     "success_criteria": ["Finds all eight planted risks R1-R8.", "Classifies each correctly (most are Highly Confidential health data; R8 is pay data).", "Recommends a fix per item: restrict access, relabel, redact or delete (keeping DPI-146 evidence).", "Recommends phased rollout only after the review is complete."],
     "data_sources": ["rsk-oversharing-review", "rsk-copilot-dpia", "rsk-classification-policy", "rsk-breach-procedure", "dp_incidents"],
     "fact_ids": ["rsk_oversharing_found", "rsk_oversharing_not_found", "rsk_oversharing_incidents", "hub_r6_pulse", "hub_r8_pay", "sal_r1_rows", "clm_r5_member", "fin_absence_backfill"],
     "trainer_notes": "Answer key - R1 sal-harbourline-member-extract (Sales > Broker Packs > Harbourline): member names, DOB, postcode, treatment, shared with broker guests. R2 fin-care-absence-cost (Finance > Budgets & Forecasts): care staff names and sickness reasons. R3 ppl-ashcombe-case-study (People > Learning & Development): unredacted safeguarding case study. R4 den-swindon-recall-export (Dental > Practice Operations): DPI-146 recall export, 1,486 patients. R5 clm-kb-shortfalls (Claims > Member Services): real member's name, membership number, DOB, postcode and health worry. R6 hub-pulse-nov-draft (Hub > News): colleague's cancer diagnosis without written consent. R7 care-hazelbrook-resident-list (Care > Home Operations): resident names with DNACPR and DoLS status. R8 hub-exec-pay-review-draft (Hub > Templates): executive pay. The tracker only lists R1, R2, R4, R8 (plus the fixed DPI-144). Copilot will only find them for learners whose accounts can see those libraries - discuss what that means."},
    {"id": "S27", "title": "Consumer Duty board summary", "level": "Advanced", "module": "Cross-source reasoning", "persona": "P016",
     "context": "Kevin Doyle has to update the Board on Consumer Duty outcomes in December, using the July annual report plus what has happened since.",
     "goal": "Combine the annual board report, fair value assessment, complaints data and the pre-authorisation recovery plan into a two-page update with figures from the data.",
     "task_steps": ["Summarise the July Consumer Duty board report.", "Find what has changed since: complaints, pre-authorisation delays, Kensal Park exit, tenure pricing cap.", "Pull figures from facts and data.", "Draft the update with sources."],
     "sample_prompts": ["Summarise the Consumer Duty annual board report: conclusion, issues and actions.", "What has happened since July that affects Consumer Duty outcomes? Use the risk committee minutes, recovery plan and product governance pack.", "Draft a two-page Board update with figures and sources."],
     "success_criteria": ["Uses {{fact:complaints_8wk_12m}} for complaints and the October same-day figure for pre-authorisation.", "Mentions the tenure pricing cap, Kensal Park continuity of care and the added outcome measure.", "Every figure is sourced."],
     "data_sources": ["rsk-consumer-duty-board-report", "rsk-risk-committee-minutes-oct", "uw-fair-value-assessment-2026", "clm-preauth-recovery-plan", "complaints_monthly"],
     "fact_ids": ["complaints_8wk_12m", "clm_same_day_oct", "uw_fva_actions"],
     "trainer_notes": "Cross-site exercise: learners need access to risk, claims and underwriting sites."},
]


def dump(path, obj):
    p = WS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", path, len(obj))


dump("spec/content/risk.json", items)
dump("spec/facts/risk.json", facts)
dump("spec/scenarios/risk.json", scenarios)
