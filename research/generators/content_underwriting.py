"""Writes spec/content/underwriting.json, spec/facts/underwriting.json, spec/scenarios/underwriting.json (Tupa Healthcare, fictional).
Run from the workspace root: python research/generators/content_underwriting.py"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
SITE = "underwriting"
SQ = lambda q: "{{sql:" + q + "}}"


def item(id_, type_, title, library, category, author, created, modified=None, **kw):
    d = {"id": id_, "type": type_, "title": title, "site": SITE, "library": library, "category": category,
         "author": author, "owner": kw.pop("owner", author), "created": created, "modified": modified or created,
         "version": kw.pop("version", "1.0"), "status": kw.pop("status", "Approved"),
         "classification": kw.pop("classification", "Internal")}
    d.update(kw)
    return d


KP = "PRV010"
items = []

items.append(item("uw-underwriting-guidelines", "docx", "Underwriting Guidelines - Individual and SME Medical Insurance", "Underwriting Guidelines", "Policy", "P025",
    "2024-01-15", "2026-05-11", version="6.0", approved_by="P011", review_date="2027-05-01",
    tags=["underwriting", "moratorium", "FMU", "CPME", "MHD", "switching"],
    summary="Rules for moratorium, full medical underwriting, continued personal medical exclusions and medical history disregarded, with worked examples and switching rules.",
    version_history=[{"version": "5.0", "date": "2024-01-15", "by": "P025", "change": "Annual review"},
                     {"version": "6.0", "date": "2026-05-11", "by": "P025", "change": "Clearer broker explanation of moratorium after the SME fair value review; switching section rewritten"}],
    blocks=[
        {"h1": "1. Purpose"},
        {"p": "These guidelines tell underwriters, Member Services and intermediaries how Tupa Insurance decides which medical conditions are covered when a person joins. They apply to Tupa Complete, Tupa Essentials, Tupa Guided Pathway and Tupa Business Health. Corporate schemes over 20 employees are covered by the corporate underwriting guide."},
        {"h1": "2. The four underwriting methods"},
        {"table": {"columns": ["Method", "How it works", "Best for", "Watch out for"],
                   "rows": [["Moratorium", "No medical questions. Conditions with symptoms, treatment or advice in the 5 years before joining are excluded until the member has 2 continuous years free of them after joining.", "Healthy applicants who want a quick start", "Members often don't realise a condition is excluded until they claim. Explain it clearly."],
                            ["Full medical underwriting (FMU)", "Full health questionnaire. Named exclusions are listed on the certificate.", "Applicants who want certainty", "Takes longer; exclusions may be permanent."],
                            ["Continued personal medical exclusions (CPME)", "Carries over the exclusions from a previous insurer.", "Switchers with known exclusions", "Need the previous insurer's certificate."],
                            ["Medical history disregarded (MHD)", "All pre-existing conditions covered.", "Corporate schemes of 20+ employees; SME schemes of 15+ on request", "Priced higher; not available for individuals."]],
                   "caption": "Table 1: Underwriting methods"}},
        {"h1": "3. Moratorium in practice"},
        {"p": "When a member asks for pre-authorisation, we ask about symptoms, treatment and advice in the 5 years before joining. If the GP referral or the member confirms symptoms before joining, we check whether there has been a clear 2-year period since joining. If not, the condition is excluded **for now**, and we must say when it may become eligible."},
        {"h2": "Worked examples"},
        {"bullets": ["Knee pain treated by physio 3 years before joining; no symptoms for 2 years after joining: **covered**.",
                     "Migraines managed with medication throughout: **excluded** while medication continues.",
                     "Gallstones diagnosed 6 years before joining with no symptoms since: **covered** (outside the 5-year look-back)."]},
        {"h1": "4. Chronic and acute conditions"},
        {"p": "We cover acute conditions: diseases, illnesses or injuries likely to respond quickly to treatment. Chronic conditions (needing long-term monitoring or management) are covered for diagnosis and acute flare-ups only. Cancer is always treated as eligible once diagnosed under cover, including drugs not yet approved by NICE if supported by evidence and within the cancer drug fund limit in the policy."},
        {"h1": "5. Switching from another insurer"},
        {"numbered": ["Ask for the previous certificate and claims history for the last 2 years.",
                      "Offer CPME where the previous insurer used FMU; offer 'switch moratorium' (continuing the existing moratorium clock) where they used moratorium.",
                      "Never imply cover is identical; give a written comparison of differences (a FOS complaint theme)."]},
        {"h1": "6. Referral limits"},
        {"kv": [["Underwriter", "Standard cases, exclusions per the guide"], ["Underwriting Manager", "Non-standard terms, loadings above 50%"], ["Director of Underwriting", "Declines to offer cover, schemes over 500 lives with history"]]},
    ]))

items.append(item("uw-fair-value-assessment-2026", "docx", "Fair Value Assessment 2026 - Retail Products", "Product Governance", "Report", "P023",
    "2026-03-02", "2026-07-31", version="1.2", approved_by="P003", review_date="2027-03-31",
    tags=["Consumer Duty", "fair value", "price and value", "product governance"],
    summary="Annual Consumer Duty price and value assessment for Tupa's retail health insurance, dental and cash plan products, with outcomes and actions.",
    blocks=[
        {"h1": "1. Summary"},
        {"p": "We assessed every retail product against the FCA's price and value outcome: whether the price customers pay is reasonable compared with the overall benefits. All products provide fair value, with three actions: monitor renewal pricing for older Tupa Complete customers, explain moratorium more clearly through brokers for Tupa Business Health, and review the low claims ratio on Cash Plan Level 1."},
        {"h1": "2. Products in scope"},
        {"table": {"sql": "SELECT product_name AS Product, segment AS Segment, lives_in_force AS 'Lives', policies AS Policies, printf('£%,d', avg_annual_premium_gbp) AS 'Average premium', fair_value_outcome AS Outcome, strftime('%d/%m/%Y', last_fva_date) AS 'Assessed' FROM products ORDER BY lives_in_force DESC",
                   "caption": "Table 1: Products and outcomes"}},
        {"h1": "3. Evidence considered"},
        {"bullets": ["Claims ratios by product and age band (12 months to February 2026).",
                     "Complaints and FOS outcomes, especially renewal price and moratorium complaints.",
                     "Cancellation and lapse rates in the first year (a sign customers did not understand the product).",
                     "Distribution costs: broker commission for SME and corporate business.",
                     "Customer research: 1,200 members surveyed in January 2026."]},
        {"h1": "4. Findings"},
        {"h2": "Tupa Complete: renewal pricing for older customers"},
        {"p": "Premiums rise with age, and longer-standing customers aged over 65 pay on average 22% more than a new customer of the same age would. Claims costs explain most of the gap, but not all. We will cap the 'tenure' difference at 10% from the January 2027 renewals and monitor complaints."},
        {"h2": "Tupa Business Health: moratorium explanation"},
        {"p": "Early-claim declines for pre-existing conditions are higher through two brokers. Brokers will use a new one-page moratorium explainer from June 2026."},
        {"h2": "Cash Plan Level 1"},
        {"p": "Only 54% of premiums are paid back as benefits. We will add a digital GP benefit at no extra cost from April 2027."},
        {"h1": "5. Approval"},
        {"p": "Approved by the Product Governance Committee on 21/07/2026 and reported to the Board as part of the annual Consumer Duty board report."},
    ]))

items.append(item("uw-product-governance-pack", "pptx", "Product Governance Committee - October 2026", "Product Governance", "Minutes", "P011",
    "2026-10-21", tags=["product governance", "Consumer Duty", "Guided Pathway"],
    summary="Committee pack: product performance, fair value actions, Guided Pathway take-up and network changes from 01/01/2027.",
    slides=[
        {"layout": "title", "title": "Product Governance Committee", "subtitle": "21 October 2026 | Leeds and Teams", "meta": "Chair: Fiona Strachan"},
        {"layout": "table", "title": "Products in force", "table": {"sql": "SELECT product_name AS Product, lives_in_force AS Lives, avg_annual_premium_gbp AS 'Avg premium £', fair_value_outcome AS 'FVA outcome' FROM products ORDER BY lives_in_force DESC"},
         "notes": "Lives total {{fact:insured_lives}}. Corporate products are out of scope for retail fair value but we monitor employee outcomes."},
        {"layout": "bullets", "title": "Fair value actions: progress", "bullets": ["Tenure pricing cap at 10%: approved for January 2027 renewals", "Moratorium explainer for brokers: live since June; early declines down", "Cash Plan Level 1 digital GP: on track for April 2027"]},
        {"layout": "two_column", "title": "Network changes from 01/01/2027",
         "left": {"heading": "Leaving the network", "bullets": ["Kensal Park Hospital (London Premium): notice served", "Members mid-treatment keep cover there until treatment ends"]},
         "right": {"heading": "Consumer Duty check", "bullets": ["Letters to members with open pre-authorisations by 01/12", "Nearest alternatives within 5 miles", "Complaints monitored weekly from January"]},
         "notes": "The committee asked for a vulnerable-member check before the letters go."},
        {"layout": "bullets", "title": "Decisions", "bullets": ["Approve tenure pricing cap", "Approve Kensal Park exit communications subject to the vulnerability check", "Pre-authorisation delays added to the Consumer Duty outcomes dashboard (foreseeable harm)"]},
    ]))

items.append(item("uw-pricing-basis-2027", "xlsx", "Corporate Pricing Basis 2027", "Pricing & Actuarial", "Report", "P023",
    "2026-09-14", "2026-11-18", version="2.0", classification="Confidential", tags=["pricing", "renewals", "loss ratio", "medical inflation"],
    summary="Pricing assumptions for 2027 corporate renewals and the proposed rate change for every scheme renewing December 2026 to May 2027.",
    sheets=[
        {"name": "Assumptions", "columns": ["Assumption", "Value", "Notes"],
         "rows": [["Medical inflation (claims cost per life)", 0.085, "Hospital tariff uplifts plus more oncology drug spend"],
                  ["Utilisation trend", 0.02, "More mental health and diagnostics"],
                  ["Expense loading", 0.12, ""], ["Target loss ratio", 0.78, "Fully insured schemes"],
                  ["Credibility: full", "1,000+ lives", "Scheme's own experience"], ["Credibility: nil", "Under 100 lives", "Book rate"],
                  ["Insurance Premium Tax", 0.12, "Applied on top of premium"]],
         "format": {"Value": "pct"}},
        {"name": "Renewals Dec-May", "sql": "SELECT scheme_id AS Scheme, client_name AS Client, renewal_date AS Renewal, lives AS Lives, funding AS Funding, annual_premium_gbp AS Premium, loss_ratio AS LossRatio, proposed_rate_change_pct AS ProposedRatePct, retention_risk AS RetentionRisk, broker AS Broker FROM corporate_schemes WHERE renewal_date BETWEEN '2026-12-01' AND '2027-05-01' ORDER BY renewal_date, annual_premium_gbp DESC",
         "format": {"Premium": "gbp"}},
        {"name": "Pipeline", "sql": "SELECT renewal_date AS Renewal, schemes AS Schemes, lives AS Lives, premium_gbp AS Premium, avg_rate_change_pct AS AvgRatePct, high_risk_schemes AS HighRisk, premium_at_high_risk_gbp AS PremiumAtRisk FROM renewal_pipeline ORDER BY renewal_date",
         "format": {"Premium": "gbp", "PremiumAtRisk": "gbp"}, "chart": {"type": "column", "cat_col": "Renewal", "val_cols": ["AvgRatePct"], "title": "Average proposed rate change %"}},
    ]))

items.append(item("uw-harbourline-experience", "xlsx", "Harbourline Bank - Claims Experience (anonymised)", "Pricing & Actuarial", "Report", "P023",
    "2026-11-06", classification="Confidential", tags=["Harbourline", "experience", "anonymised MI"],
    summary="Aggregated 2026 claims and pre-authorisation experience for Harbourline Bank, with small numbers suppressed, for the renewal.",
    sheets=[
        {"name": "README", "text": ["Anonymised experience for scheme CS0001 (Harbourline Bank plc). No member-level data.",
                                    "Cells with fewer than 5 members are shown as '<5' (small numbers suppression).",
                                    "This is the version that can be shared with the client and broker."]},
        {"name": "Summary", "sql": "SELECT client_name AS Client, lives AS Lives, funding AS Funding, annual_premium_gbp AS Premium, claims_paid_12m_gbp AS ClaimsPaid12m, loss_ratio AS LossRatio, proposed_rate_change_pct AS ProposedRatePct FROM corporate_schemes WHERE scheme_id='CS0001'",
         "format": {"Premium": "gbp", "ClaimsPaid12m": "gbp"}},
        {"name": "By specialty", "sql": "SELECT specialty AS Specialty, CASE WHEN COUNT(*) < 5 THEN '<5' ELSE CAST(COUNT(*) AS TEXT) END AS PreAuths, CASE WHEN COUNT(*) < 5 THEN 'suppressed' ELSE printf('£%,d', CAST(SUM(estimated_cost_gbp) AS INT)) END AS EstimatedCost FROM pre_authorisations WHERE scheme_id='CS0001' GROUP BY specialty ORDER BY COUNT(*) DESC"},
        {"name": "By quarter", "sql": "SELECT CASE WHEN request_date < '2026-07-01' THEN '2026 Q2' WHEN request_date < '2026-10-01' THEN '2026 Q3' ELSE '2026 Q4 to date' END AS Quarter, COUNT(*) AS PreAuths, SUM(clinical_review) AS ClinicalReviews FROM pre_authorisations WHERE scheme_id='CS0001' GROUP BY 1 ORDER BY 1"},
    ]))

items.append(item("uw-network-strategy", "docx", "Hospital Network Strategy 2026-2028", "Provider Network", "Strategy", "P011",
    "2026-02-09", "2026-04-27", version="1.0", approved_by="P003", review_date="2027-04-30",
    tags=["network", "tariffs", "quality", "ESG clause"],
    summary="How Tupa will shape its hospital and diagnostics network to 2028: tiers, quality thresholds, tariff discipline and the ESG clause.",
    blocks=[
        {"h1": "1. Where we are"},
        {"p": "We contract with " + SQ("SELECT COUNT(*) FROM providers") + " hospitals, diagnostic centres, cancer centres and therapy networks, with annual spend of " + SQ("SELECT SUM(annual_spend_gbp) FROM providers|gbp") + ". London Premium hospitals take " + SQ("SELECT ROUND(100.0*SUM(CASE WHEN network_tier='London Premium' THEN annual_spend_gbp END)/SUM(annual_spend_gbp),1) FROM providers") + "% of spend but treat a much smaller share of members."},
        {"table": {"sql": "SELECT network_tier AS Tier, COUNT(*) AS Providers, printf('£%,d', CAST(SUM(annual_spend_gbp) AS INT)) AS 'Annual spend', ROUND(AVG(quality_score),1) AS 'Avg quality score' FROM providers GROUP BY network_tier ORDER BY SUM(annual_spend_gbp) DESC",
                   "caption": "Table 1: Network by tier"}},
        {"h1": "2. Principles"},
        {"numbered": ["Quality first: providers must hold a CQC (or devolved equivalent) rating of Good or better, or have an agreed improvement plan, and a Tupa quality score of 75+.",
                      "Tariff discipline: uplifts linked to evidence of cost growth, capped at 5% a year for 2027.",
                      "Guided Pathway: shortlists of 3-5 consultants and facilities per specialty, chosen on quality and value.",
                      "ESG clause: every agreement renewed from 2026 includes the ESG and modern slavery clause.",
                      "Continuity of care: members mid-treatment are never moved without clinical agreement."]},
        {"h1": "3. Actions to 2028"},
        {"bullets": ["Review London Premium tier; exit providers that do not meet quality or price standards.",
                     "Grow diagnostics capacity with ScanPoint and ClearView partners and the Tupa Diagnostic Centre Manchester.",
                     "Move oncology drug pricing to a fixed tariff with the main cancer centres.",
                     "Annual review of every agreement 6 months before expiry."]},
    ]))

items.append(item("uw-kensal-park-exit", "docx", "Kensal Park Hospital - Network Exit Plan", "Provider Network", "Plan", "P024",
    "2026-06-24", "2026-11-19", version="0.6", status="Draft", classification="Confidential",
    tags=["Kensal Park", "network exit", "continuity of care", "member communications"],
    summary="Plan for Kensal Park Hospital leaving the network on 31/12/2026: reasons, members affected, continuity of care and communications.",
    blocks=[
        {"h1": "1. Decision"},
        {"p": "On 30/06/2026 Tupa served six months' notice under clause 18.2 of agreement " + SQ(f"SELECT agreement_ref FROM providers WHERE provider_id='{KP}'") + ". Kensal Park Hospital leaves the network at the end of 31/12/2026."},
        {"h1": "2. Reasons"},
        {"bullets": ["Kensal Park asked for a tariff uplift of " + SQ(f"SELECT tariff_uplift_requested_pct FROM providers WHERE provider_id='{KP}'") + "%; our final offer was " + SQ(f"SELECT tariff_uplift_offered_pct FROM providers WHERE provider_id='{KP}'") + "%.",
                     "CQC rating: " + SQ(f"SELECT cqc_rating FROM providers WHERE provider_id='{KP}'") + ".",
                     "The hospital has not signed the ESG and modern slavery clause.",
                     "Annual spend of " + SQ(f"SELECT annual_spend_gbp FROM providers WHERE provider_id='{KP}'|gbp") + " can move to three London Premium hospitals with better value."],
         "comment": {"by": "P003", "text": "Please don't lead with the CQC rating in anything external - the quality score is actually good. Lead with value and the ESG clause."}},
        {"h1": "3. Members affected"},
        {"p": "In 2026 so far, " + SQ(f"SELECT COUNT(DISTINCT member_id) FROM pre_authorisations WHERE provider_id='{KP}' AND request_date >= '2026-01-01'") + " members have had pre-authorisations at Kensal Park, with estimated costs of " + SQ(f"SELECT SUM(estimated_cost_gbp) FROM pre_authorisations WHERE provider_id='{KP}' AND request_date >= '2026-01-01'|gbp") + "."},
        {"table": {"sql": f"SELECT specialty AS Specialty, COUNT(*) AS 'Pre-authorisations 2026', SUM(CASE WHEN request_date >= '2026-10-01' THEN 1 ELSE 0 END) AS 'Since October' FROM pre_authorisations WHERE provider_id='{KP}' AND request_date >= '2026-01-01' GROUP BY specialty ORDER BY 2 DESC",
                   "caption": "Table 1: Kensal Park pre-authorisations by specialty"}},
        {"h1": "4. Continuity of care"},
        {"p": "Members part-way through a course of treatment on 31/12/2026 (for example cancer treatment or a mental health programme) can finish it at Kensal Park at the current tariff. Members with a pre-authorisation for treatment after 01/01/2027 will be offered an alternative hospital within 5 miles.",
         "comment": [{"by": "P021", "text": "We need a named contact for members in vulnerable circumstances - otherwise this will become a complaints spike in January."},
                     {"by": "P024", "text": "Agreed - will add Rachel's team as the contact point in the letter."}]},
        {"h1": "5. Communications"},
        {"actions": [{"action": "Letters to members with open pre-authorisations", "owner": "P024", "due": "2026-12-01", "status": "In progress"},
                     {"action": "Broker and corporate client notice", "owner": "P026", "due": "2026-11-20", "status": "Done"},
                     {"action": "Consultant finder updated in MyTupa", "owner": "P024", "due": "2026-12-31", "status": "Open"},
                     {"action": "Pre-authorisation script and FAQ update", "owner": "P018", "due": "2026-12-15", "status": "Open"}]},
    ]))

items.append(item("uw-provider-agreement-template", "docx", "Template - Provider Network Agreement (key terms)", "Provider Agreements", "Template", "P024",
    "2025-11-03", "2026-03-30", version="3.0", approved_by="P011", classification="Confidential", tags=["template", "provider agreement", "ESG clause"],
    summary="Standard key terms for hospital and diagnostic network agreements, including tariff review, quality reporting, ESG clause and termination.",
    blocks=[
        {"h1": "1. Parties and term"},
        {"p": "Tupa Insurance Ltd and [Provider legal name]. Initial term 3 years from [start date], renewable by agreement. Either party may terminate on 6 months' written notice (clause 18.2) or immediately for material breach."},
        {"h1": "2. Services and network tier"},
        {"p": "The provider will treat Tupa members for the services in Schedule 1 at the tier stated in Schedule 2 (Core, Extended, London Premium or National network)."},
        {"h1": "3. Tariffs"},
        {"bullets": ["Package prices for the top 50 procedures; per diem rates for other inpatient care.", "Annual tariff review on the anniversary; uplifts need evidence of cost increases.", "No charges to members except agreed excesses or shortfalls they were told about in advance."]},
        {"h1": "4. Quality and data"},
        {"bullets": ["Monthly quality data: infection rates, readmissions, patient experience.", "Notify Tupa within 2 working days of any CQC enforcement action or never event involving a Tupa member.", "Data processing schedule under UK GDPR Article 28; invoices only via ProviderLink."]},
        {"h1": "5. ESG and modern slavery"},
        {"p": "The provider will meet Tupa's Supplier Code of Conduct, carry out due diligence on its own supply chain and staffing agencies, and complete the annual ESG questionnaire."},
        {"h1": "6. Continuity of care on exit"},
        {"p": "On termination, members mid-treatment continue to be treated at current tariffs until their course of treatment ends."},
    ]))

FEE_ROWS = [["W3712", "Hip replacement (primary)", "Orthopaedics", 1450, 520], ["W4210", "Knee replacement (primary)", "Orthopaedics", 1450, 520],
            ["W8200", "Knee arthroscopy", "Orthopaedics", 640, 260], ["C7122", "Cataract surgery (one eye)", "Ophthalmology", 690, 210],
            ["H2002", "Colonoscopy", "Gastroenterology", 420, 180], ["J1830", "Laparoscopic cholecystectomy", "General surgery", 980, 380],
            ["Q0700", "Hysteroscopy", "Gynaecology", 450, 190], ["K6340", "Cardiac catheterisation", "Cardiology", 760, 290],
            ["S0610", "Excision of skin lesion", "Dermatology", 260, 0], ["OUT01", "Initial outpatient consultation", "All", 200, 0],
            ["OUT02", "Follow-up consultation", "All", 140, 0]]
items.append(item("uw-fee-schedule-2026", "xlsx", "Consultant Fee Schedule 2026", "Provider Network", "Reference", "P024",
    "2026-01-02", tags=["fee schedule", "consultants", "shortfall"],
    summary="Maximum consultant and anaesthetist fees Tupa pays for common procedures in 2026.",
    sheets=[{"name": "Fee schedule", "columns": ["Code", "Procedure", "Specialty", "Surgeon fee", "Anaesthetist fee"], "rows": FEE_ROWS,
             "format": {"Surgeon fee": "gbp", "Anaesthetist fee": "gbp"}},
            {"name": "Notes", "text": ["Fees apply from 01/01/2026 to 31/12/2026.", "Consultants charging above these fees create a shortfall for the member.", "London Premium tier: +10% on surgeon fees."]}]))

items.append(item("uw-network-review-h2", "pptx", "Network Review - H2 2026", "Provider Network", "Report", "P024",
    "2026-11-10", tags=["network", "tariff negotiations", "renewals"],
    summary="Half-year network review: agreements renewing, tariff negotiations, quality scores and the ESG clause.",
    slides=[
        {"layout": "title", "title": "Network review H2 2026", "subtitle": "Underwriting, Pricing & Networks", "meta": "Owen Jenkins, Provider Network Manager"},
        {"layout": "kpis", "title": "Network at a glance",
         "kpis": [{"value": "{{fact:uw_providers}}", "label": "Providers"}, {"value": "{{fact:uw_network_spend}}", "label": "Annual spend"},
                  {"value": "{{fact:uw_in_negotiation}}", "label": "In negotiation"}, {"value": "{{fact:uw_esg_not_signed}}", "label": "ESG clause not signed"}]},
        {"layout": "table", "title": "Agreements in negotiation or renewal due",
         "table": {"sql": "SELECT provider_name AS Provider, network_tier AS Tier, strftime('%d/%m/%Y', agreement_end) AS Ends, tariff_uplift_requested_pct AS 'Asked %', tariff_uplift_offered_pct AS 'Offered %', status AS Status FROM providers WHERE status IN ('In negotiation','Renewal due','Notice served') ORDER BY agreement_end"},
         "notes": "Average request is far above our 5% cap. Mersey Vale is the hardest: their agreement ends 31/12."},
        {"layout": "chart", "title": "Quality score by provider type", "chart": {"type": "bar", "sql": "SELECT provider_type, ROUND(AVG(quality_score),1) AS 'Avg quality score' FROM providers GROUP BY provider_type ORDER BY 2 DESC"}},
        {"layout": "bullets", "title": "Next steps", "bullets": ["Close Mersey Vale and Northgate Oncology before 31/12", "Kensal Park exit letters by 01/12", "ESG clause: chase the remaining providers", "Start 2027 renewals for Avonside and Solent View"]},
    ]))

items.append({"id": "uw-page-network-changes", "type": "page", "site": SITE, "news": True, "title": "Hospital network changes from 01/01/2027", "author": "P024", "created": "2026-11-20",
    "summary": "Kensal Park Hospital leaves the Tupa network at the end of 2026. Here is what it means for members and what to tell them.",
    "blocks": [
        {"p": "From **1 January 2027**, Kensal Park Hospital in London will no longer be part of the Tupa network. We served notice in June after we could not agree tariffs that give our members good value, and the hospital had not signed our ESG and modern slavery clause."},
        {"h2": "What it means for members"},
        {"bullets": ["Members in the middle of treatment at Kensal Park can finish it there. Their cover does not change.",
                     "Members with treatment booked from January will be offered another London hospital, usually within 5 miles.",
                     "We are writing to every member with an open pre-authorisation by 1 December."]},
        {"h2": "What to tell members who call"},
        {"p": "Reassure them first: nobody will have treatment stopped part-way through. Check Halcyon for open pre-authorisations at Kensal Park and offer alternatives from the consultant finder. If the member is in vulnerable circumstances, transfer them to Customer Relations, who are the named contact for this change."},
        {"h2": "Questions"},
        {"p": "Contact Owen Jenkins in Provider Network, or see the Pre-authorisation FAQs on the Insurance Operations site."},
    ]})

items.append(item("uw-scan-provider-variation", "scan", "Signed variation letter - Irwell Park Hospital tariff 2027", "Provider Agreements", "Contract", "P024",
    "2026-11-18", classification="Confidential", format="pdf", quality="poor", letterhead=False, show_title=True,
    summary="Scanned, signed variation agreeing the 2027 tariff uplift with Irwell Park Hospital.",
    blocks=[
        {"h2": "Variation No. 3 to Agreement TPA-2024-015"},
        {"p": "Between Tupa Insurance Ltd and Irwell Park Hospital (Aldmoor Healthcare). With effect from 01/02/2027 the parties agree:"},
        {"numbered": ["Tariff uplift of 5.0% on all package prices and per diem rates.", "Agreement extended to 31/01/2030.", "Provider signs the ESG and modern slavery clause (Schedule 7)."]},
        {"signature": "P011", "date": "2026-11-14"},
        {"hand": "Signed for Irwell Park: M. Okafor, Hospital Director 17/11/26", "ink": "blue"},
        {"stamp": "Received", "date": "2026-11-18"},
    ]))

items.append(item("uw-medical-inflation-chart", "image", "Chart - claims cost per life by quarter", "Pricing & Actuarial", "Chart", "P023",
    "2026-10-30", kind="chart", format="png", summary="Chart of average claims paid per month (2026) used in the pricing basis paper.",
    chart={"type": "column", "title": "Claims paid by month 2026 (£)", "sql": "SELECT month, paid_gbp AS 'Paid £' FROM claims_monthly WHERE month >= '2026-07' ORDER BY month"}))

items.append(item("uw-guided-pathway-faq", "docx", "Tupa Guided Pathway - FAQs for Advisers and Brokers", "Product Governance", "Guidance", "P025",
    "2025-04-07", "2026-06-15", version="2.0", approved_by="P011", tags=["Guided Pathway", "product", "FAQ"],
    summary="How Tupa Guided Pathway works, who it suits, and how to explain the shortlist of consultants and hospitals.",
    blocks=[
        {"h1": "What is Guided Pathway?"},
        {"p": "A lower-cost option where, after a GP referral, we give the member a shortlist of 3-5 consultants and hospitals chosen on quality and value. The member picks from the shortlist. In return, premiums are around 20-25% lower than an open referral product."},
        {"h1": "Who is it for?"},
        {"p": "Members who value price and are happy for us to guide the choice. It is not suitable for members who already have a consultant they want to keep seeing."},
        {"h1": "Common questions"},
        {"kv": [["Can I see my own consultant?", "Only if they are on the shortlist. Otherwise, we can switch your policy at renewal."],
                ["What if the shortlist hospitals are far away?", "We always include at least one option within 20 miles where one exists."],
                ["Is cancer cover different?", "No. Cancer cover is the same as on Tupa Complete."],
                ["Does it work for corporate schemes?", "Yes, as a guided outpatient option. It is one of the levers in the Harbourline and Calderbrook renewals."]]},
        {"h1": "Fair value"},
        {"p": "The 2026 fair value assessment found Guided Pathway gives fair value. Complaints about the shortlist are low."},
    ]))

# ---------------------------------------------------------------- series
PRV_SQL = """SELECT p.*, strftime('%d/%m/%Y', p.agreement_start) AS start_uk, strftime('%d/%m/%Y', p.agreement_end) AS end_uk,
 strftime('%d/%m/%Y', p.last_review_date) AS review_uk, printf('£%,d', CAST(p.annual_spend_gbp AS INT)) AS spend_txt,
 COALESCE(p.cqc_rating, 'Not rated (therapy network)') AS cqc_txt,
 COALESCE(printf('%.1f%%', p.tariff_uplift_requested_pct), 'None requested') AS asked_txt, COALESCE(printf('%.1f%%', p.tariff_uplift_offered_pct), 'No offer yet') AS offered_txt,
 (SELECT COUNT(*) FROM pre_authorisations a WHERE a.provider_id = p.provider_id AND a.request_date >= '2026-01-01') AS preauths_2026,
 CASE p.status WHEN 'In negotiation' THEN 'Negotiation open: the provider has asked for more than our 5% cap. Agree before the agreement ends or prepare a continuity plan for members.'
   WHEN 'Renewal due' THEN 'Renewal due within 6 months. Start the annual review now, request quality data and confirm the ESG clause.'
   ELSE 'Agreement active. Next review 6 months before expiry.' END AS recommendation,
 CASE WHEN p.esg_clause_signed = 'Yes' THEN 'Signed.' ELSE 'NOT signed - required at renewal.' END AS esg_txt,
 CASE WHEN p.quality_score >= 85 THEN 'Above our quality threshold.' WHEN p.quality_score >= 75 THEN 'Meets our quality threshold.' ELSE 'Below our threshold of 75 - improvement plan needed.' END AS quality_txt
FROM providers p WHERE p.agreement_end <= '2028-06-30' ORDER BY p.agreement_end, p.provider_id"""

items.append({"id": "uw-provider-agreements", "type": "series", "site": SITE, "library": "Provider Agreements", "folder": "Agreement summaries",
    "sql": PRV_SQL, "filename": "Agreement summary - {{row.agreement_ref}} {{row.provider_name}}",
    "author": "P024", "classification": "Confidential", "category": "Contract summary",
    "template": {"type": "docx", "title": "Agreement summary - {{row.provider_name}}", "created": "{{row.last_review_date}}", "modified": "{{row.last_review_date}}",
                 "summary": "Key terms, spend, quality and renewal position for {{row.provider_name}} ({{row.agreement_ref}}), ending {{row.end_uk}}.",
                 "doc_control": False,
                 "blocks": [
                     {"h1": "Agreement at a glance"},
                     {"kv": [["Provider", "{{row.provider_name}} ({{row.provider_group}})"], ["Type and location", "{{row.provider_type}}, {{row.town}} ({{row.region}})"],
                             ["Agreement reference", "{{row.agreement_ref}}"], ["Term", "{{row.start_uk}} to {{row.end_uk}}"], ["Network tier", "{{row.network_tier}}"],
                             ["Annual spend", "{{row.spend_txt}}"], ["Status", "{{row.status}}"], ["Contract manager", "{{row.contract_manager}}"], ["Last review", "{{row.review_uk}}"]]},
                     {"h1": "Tariff position"},
                     {"p": "Uplift requested by the provider: **{{row.asked_txt}}**. Tupa offer: **{{row.offered_txt}}**. Our 2027 cap is 5% unless the provider shows evidence of higher cost growth."},
                     {"h1": "Quality and compliance"},
                     {"kv": [["CQC rating", "{{row.cqc_txt}}"], ["Tupa quality score", "{{row.quality_score}} - {{row.quality_txt}}"], ["ESG and modern slavery clause", "{{row.esg_txt}}"]]},
                     {"h1": "Activity in 2026"},
                     {"p": "{{row.preauths_2026}} pre-authorisations in 2026 to date."},
                     {"table": {"sql": "SELECT specialty AS Specialty, COUNT(*) AS 'Pre-authorisations', printf('£%,d', CAST(SUM(estimated_cost_gbp) AS INT)) AS 'Estimated cost', SUM(consultant_on_fee_schedule=0) AS 'Consultant off schedule' FROM pre_authorisations WHERE provider_id='{{row.provider_id}}' AND request_date >= '2026-01-01' GROUP BY specialty ORDER BY COUNT(*) DESC",
                                "caption": "Pre-authorisations by specialty, 2026"}},
                     {"h1": "Recommendation"},
                     {"p": "{{row.recommendation}}"},
                     {"h1": "Key terms (standard)"},
                     {"bullets": ["Termination on 6 months' notice (clause 18.2).", "Invoices via ProviderLink only.", "Continuity of care for members mid-treatment on exit.", "Notify Tupa within 2 working days of CQC enforcement action."]}]}})

facts = [
    {"id": "uw_providers", "category": "Provider network", "question": "How many providers are in the Tupa network?", "sql": "SELECT COUNT(*) FROM providers", "format": "int", "sources": ["providers", "uw-network-strategy"]},
    {"id": "uw_network_spend", "category": "Provider network", "question": "What is Tupa's annual spend with network providers?", "sql": "SELECT SUM(annual_spend_gbp) FROM providers", "format": "gbp", "sources": ["providers", "uw-network-strategy"]},
    {"id": "uw_in_negotiation", "category": "Provider network", "question": "How many provider agreements are in negotiation?", "sql": "SELECT COUNT(*) FROM providers WHERE status='In negotiation'", "format": "int", "sources": ["providers", "uw-network-review-h2"]},
    {"id": "uw_esg_not_signed", "category": "Provider network", "question": "How many providers have not signed the ESG and modern slavery clause?", "sql": "SELECT COUNT(*) FROM providers WHERE esg_clause_signed='No'", "format": "int", "sources": ["providers"]},
    {"id": "uw_agreements_to_jun28", "category": "Provider network", "question": "How many provider agreements end on or before 30/06/2028 (agreement summaries)?", "sql": "SELECT COUNT(*) FROM providers WHERE agreement_end <= '2028-06-30'", "format": "int", "sources": ["uw-provider-agreements"]},
    {"id": "uw_kensal_uplift_asked", "category": "Provider network", "question": "What tariff uplift did Kensal Park Hospital ask for?", "sql": f"SELECT tariff_uplift_requested_pct/100.0 FROM providers WHERE provider_id='{KP}'", "format": "pct", "sources": ["uw-kensal-park-exit"]},
    {"id": "uw_kensal_members", "category": "Provider network", "question": "How many members had a pre-authorisation at Kensal Park Hospital in 2026?", "sql": f"SELECT COUNT(DISTINCT member_id) FROM pre_authorisations WHERE provider_id='{KP}' AND request_date >= '2026-01-01'", "format": "int", "sources": ["uw-kensal-park-exit", "pre_authorisations"]},
    {"id": "uw_kensal_exit_date", "category": "Provider network", "question": "When does Kensal Park Hospital leave the network?", "answer": "End of 31/12/2026 (six months' notice served 30/06/2026 under clause 18.2)", "sources": ["uw-kensal-park-exit", "uw-page-network-changes"]},
    {"id": "uw_tariff_cap", "category": "Provider network", "question": "What is the 2027 cap on provider tariff uplifts?", "answer": "5% a year unless the provider shows evidence of higher cost growth", "sources": ["uw-network-strategy"]},
    {"id": "uw_comp_lives", "category": "Products", "question": "How many lives are covered by Tupa Complete?", "sql": "SELECT lives_in_force FROM products WHERE product_code='TC-COMP'", "format": "int", "sources": ["products", "uw-fair-value-assessment-2026"]},
    {"id": "uw_corporate_lives", "category": "Products", "question": "How many lives are covered by corporate products (Corporate Care and Health Trust)?", "sql": "SELECT SUM(lives_in_force) FROM products WHERE product_code IN ('TC-CORP','TC-TRUST')", "format": "int", "sources": ["products", "corporate_schemes"]},
    {"id": "uw_fva_actions", "category": "Products", "question": "How many products have a fair value outcome with an action?", "sql": "SELECT COUNT(*) FROM products WHERE fair_value_outcome LIKE '%action%' OR fair_value_outcome LIKE '%monitor%'", "format": "int", "sources": ["uw-fair-value-assessment-2026"]},
    {"id": "uw_moratorium_rule", "category": "Underwriting", "question": "Under moratorium underwriting, when does a pre-existing condition become eligible?", "answer": "After 2 continuous years after joining without symptoms, treatment or advice for it (look-back of 5 years before joining)", "sources": ["uw-underwriting-guidelines"]},
]

scenarios = [
    {"id": "S17", "title": "Compare two provider agreements", "level": "Intermediate", "module": "Copilot in Word", "persona": "P024",
     "context": "Owen Jenkins needs to brief Nadia Farooq on two agreements that end soon and decide which negotiation to prioritise.",
     "goal": "Use Copilot to compare two agreement summaries and recommend next steps, checking against the network strategy.",
     "task_steps": ["Open the agreement summaries for Mersey Vale Hospital and Northgate Oncology Centre.", "Ask Copilot to compare term, spend, tariff position, quality and ESG status.", "Check the recommendation against the network strategy's 5% cap.", "Draft a short email to Nadia."],
     "sample_prompts": ["Compare the Mersey Vale Hospital and Northgate Oncology Centre agreement summaries in a table.", "Which of these is the bigger risk to members if we can't agree terms by 31/12, and why?", "Draft an email to Nadia recommending our negotiation priorities."],
     "success_criteria": ["Table covers term end, spend, asked vs offered uplift, quality score, ESG clause.", "Notes both end on 31/12/2026.", "Uses the 5% cap from the strategy.", "Mentions continuity of care for members mid-treatment."],
     "data_sources": ["uw-provider-agreements", "uw-network-strategy", "providers"], "fact_ids": ["uw_in_negotiation", "uw_tariff_cap"],
     "trainer_notes": "Agreement summaries are in Underwriting > Provider Agreements > Agreement summaries."},
]


def dump(path, obj):
    p = WS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", path, len(obj))


dump("spec/content/underwriting.json", items)
dump("spec/facts/underwriting.json", facts)
dump("spec/scenarios/underwriting.json", scenarios)
