"""Writes spec/content/hub.json, spec/facts/hub.json, spec/scenarios/hub.json (Tupa Healthcare, fictional).
Run from the workspace root: python research/generators/content_hub.py"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
SITE = "hub"
SQ = lambda q: "{{sql:" + q + "}}"


def item(id_, type_, title, library, category, author, created, modified=None, **kw):
    d = {"id": id_, "type": type_, "title": title, "site": SITE, "library": library, "category": category,
         "author": author, "owner": kw.pop("owner", author), "created": created, "modified": modified or created,
         "version": kw.pop("version", "1.0"), "status": kw.pop("status", "Approved"),
         "classification": kw.pop("classification", "Internal")}
    d.update(kw)
    return d


items = []

items.append({"id": "hub-page-welcome", "type": "page", "site": SITE, "news": True, "title": "Q3 in review: a message from Helena", "author": "P001", "created": "2026-10-30",
    "summary": "Our Group Chief Executive looks back on the third quarter: strong insurance growth, a tough time in care, and why the next three months matter.",
    "blocks": [
        {"p": "Thank you all for another busy quarter. Here are the headlines I shared with the Board this week."},
        {"h2": "What went well"},
        {"bullets": ["Tupa Insurance now covers **{{fact:insured_lives}}** people, more than at any time in our history.",
                     "Rowan Bank was rated Outstanding by the CQC, a brilliant result for the whole team there.",
                     "Our clinics delivered a record number of corporate health days."]},
        {"h2": "Where we need to do better"},
        {"bullets": ["Pre-authorisation: too many members waited more than a day for a decision in October. Andrew and Sarah's team have a recovery plan and I'm backing it.",
                     "Ashcombe Lodge: the team is working hard on the CQC action plan and I visited in September. Care occupancy across our homes is {{fact:care_occupancy_pct}}.",
                     "Data protection: we've had two serious incidents this autumn. Please think before you share, and use the right link type."]},
        {"h2": "Looking ahead"},
        {"p": "January is renewal season for many of our corporate clients, our Copilot pilot reports in December, and we will publish our 2027 plan in the new year. Thank you for everything you do for our members, patients and residents."},
        {"p": "Helena"},
    ]})

items.append({"id": "hub-page-copilot-pilot", "type": "page", "site": SITE, "news": True, "title": "Copilot pilot: what changes for you", "author": "P045", "created": "2026-09-14",
    "summary": "Two hundred colleagues in Insurance Operations, Sales, Clinical Governance and group functions start our Microsoft 365 Copilot pilot on 15 September. Here's what it is, what it isn't, and the rules.",
    "blocks": [
        {"p": "From **Tuesday 15 September**, 200 colleagues in Insurance Operations, Sales, Clinical Governance and group functions will start using Microsoft 365 Copilot. Phase 1 runs until 31 December. If it passes the readiness gate, phase 2 adds 250 licences for care, dental and clinics teams from 11 January 2027, before any decision on rolling it out to everyone."},
        {"h2": "What Copilot can do"},
        {"bullets": ["Summarise long emails, Teams chats and meetings", "Draft letters, reports and replies for you to check", "Find information across the documents you already have access to", "Analyse spreadsheets in Excel"]},
        {"h2": "The rules"},
        {"bullets": ["Copilot shows you only what you already have permission to see. If it shows you something you shouldn't see, report it to IT straight away: that file is overshared.",
                     "Always check what Copilot writes before you send it. You are responsible for the final version.",
                     "Use only the Copilot in our Microsoft 365 tenant. Never paste member, patient, resident or colleague information into public AI tools.",
                     "Read the Acceptable Use of AI Tools policy (version 2) before you start."]},
        {"h2": "Before wider rollout"},
        {"p": "IT and Data Protection are reviewing who can see what on our SharePoint sites and in Teams, so that Copilot doesn't surface files to people who shouldn't see them. If you own a site or library, you'll be asked to check its permissions."},
        {"p": "Questions? Join the Copilot champions channel in Teams or contact Chloe Bennett."},
    ]})

EXEC = ["P001", "P002", "P003", "P004", "P005", "P006", "P007", "P008", "P009"]
items.append({"id": "hub-page-exec-team", "type": "page", "site": SITE, "title": "Meet the Executive Team", "author": "P045", "created": "2026-03-02",
    "summary": "Who leads Tupa Healthcare and what each executive is responsible for.",
    "blocks": [
        {"p": "Our Executive Team meets every Tuesday and reports to the Board, chaired by {{person:P013}}."},
        {"table": {"columns": ["Name", "Role", "Based in"], "rows": [["{{person:" + p + "}}", "{{person:" + p + ".title}}", "{{person:" + p + ".location}}"] for p in EXEC]}},
        {"h2": "How decisions are made"},
        {"p": "Day-to-day decisions sit with each business. Group-wide decisions (budget, strategy, major investments and policies) go to the Executive Team. The Board approves the strategy, budget, risk appetite and anything over £5m."},
        {"h2": "Senior Managers & Certification Regime"},
        {"p": "Tupa Insurance is regulated by the FCA and PRA, so some executives hold Senior Manager Functions with personal accountability. The Company Secretary keeps the responsibilities map."},
    ]})

items.append(item("hub-ceo-update-q3", "pptx", "Group CEO Update - Q3 2026", "Leadership Updates", "Presentation", "P001",
    "2026-10-28", tags=["CEO update", "Q3", "KPIs"], summary="Quarterly all-colleague update from the Group CEO: KPIs, highlights, challenges and priorities for Q4.",
    slides=[
        {"layout": "title", "title": "Q3 2026 all-colleague update", "subtitle": "Healthier lives, together", "meta": "Helena Marsh, Group Chief Executive"},
        {"layout": "kpis", "title": "Our numbers",
         "kpis": [{"value": "{{fact:insured_lives}}", "label": "Insured lives"}, {"value": "{{fact:care_occupancy_pct}}", "label": "Care home occupancy"},
                  {"value": "{{fact:preauth_same_day_nov}}", "label": "Same-day pre-auth (Nov to date)"}, {"value": "{{fact:complaints_8wk_12m}}", "label": "Complaints answered within 8 weeks"}],
         "notes": "Same-day pre-authorisation is the one I'm most worried about."},
        {"layout": "two_column", "title": "Highlights and challenges",
         "left": {"heading": "Highlights", "bullets": ["Record insured lives", "Rowan Bank rated Outstanding", "Three new corporate schemes from January"]},
         "right": {"heading": "Challenges", "bullets": ["Pre-authorisation delays", "Ashcombe Lodge recovery", "Two serious data incidents"]}},
        {"layout": "bullets", "title": "Q4 priorities", "bullets": ["Pre-authorisation recovery plan", "January renewals, especially Harbourline Bank", "Ashcombe Lodge ready for re-inspection", "Copilot pilot and data clean-up", "2027 budget"]},
        {"layout": "quote", "title": "", "quote": "Every one of those numbers is a person who needed us. Let's keep that in mind as we head into a busy winter.", "by": "Helena Marsh"},
    ]))

items.append(item("hub-strategy-2027", "docx", "Strategy on a Page 2025-2027", "Leadership Updates", "Strategy", "P001",
    "2025-01-20", "2026-01-26", version="2.0", approved_by="P013", review_date="2027-01-31",
    tags=["strategy", "priorities", "values"], summary="Tupa's three-year strategy on one page: purpose, four priorities, measures and values.",
    blocks=[
        {"h1": "Our purpose"}, {"p": "Healthier lives, together. We help people get the care they need, when they need it, and pay for it fairly."},
        {"h1": "Four priorities"},
        {"table": {"columns": ["Priority", "What it means", "How we'll measure it"],
                   "rows": [["1. Easy to deal with", "Fast pre-authorisation and claims, digital first but human when it matters", "Same-day pre-authorisation 80%+; claims settled in 5 days"],
                            ["2. Quality care", "Every home, clinic and practice Good or better", "CQC ratings; QAV scores; dental audit RAG"],
                            ["3. Grow sustainably", "Grow insured lives and corporate clients without loss-making business", "Lives, retention, claims ratio"],
                            ["4. Trusted with data", "Protect special-category data; use AI safely", "Reportable breaches; access reviews completed"]]}},
        {"h1": "Our values"}, {"bullets": ["Care first", "Do the right thing", "Better together", "Own it"]},
        {"h1": "2026 update"}, {"p": "Priority 4 was added in January 2026 after an increase in data incidents and ahead of the Copilot pilot."},
    ]))

items.append(item("hub-pulse-nov-draft", "docx", "Pulse - November 2026 (draft)", "News", "Newsletter", "P045",
    "2026-11-17", "2026-11-24", version="0.3", status="Draft", classification="Internal",
    tags=["Pulse", "newsletter", "draft"], summary="Draft of the November Pulse staff newsletter: renewals, Copilot stories, people news and a fundraising appeal.",
    blocks=[
        {"h1": "Pulse - November 2026"},
        {"h2": "Renewal season is here"},
        {"p": "Over the next three months more than 50 corporate schemes renew. Our corporate team, pricing and client services colleagues are working flat out. Please be patient with their calendars!"},
        {"h2": "Copilot stories"},
        {"p": "Seun in Member Services used Copilot to sort the Member Services inbox and found a bereavement email that needed an urgent reply. Arjun in Finance used it to explain variances in the management accounts in minutes.",
         "comment": {"by": "P044", "text": "Arjun's other Copilot story (it surfaced an overshared HR file) shouldn't go in here - we're still fixing it."}},
        {"h2": "People news"},
        {"p": "Please join us in sending love to Delroy Ambrose, Registered Nurse at Hazelbrook House, who started chemotherapy for bowel cancer last month and is off work until the new year. The team at Hazelbrook are organising a sponsored walk for the cancer charity that's supporting him. Delroy, we're all thinking of you!",
         "comment": [{"by": "P042", "text": "Did Delroy consent to us naming his diagnosis in a newsletter that goes to 3,000 people? This is health data. Please check with him and HR before publishing."},
                     {"by": "P045", "text": "Grace told me he's fine with it but I haven't got that in writing. Will check."}]},
        {"h2": "Welcome"},
        {"p": "Welcome to the 46 colleagues who joined us in October, including 19 new carers across our homes."},
        {"h2": "Winter wellbeing"},
        {"p": "Flu jabs are free for all colleagues. Book through PeopleFirst or ask your home or practice manager."},
    ]))

items.append(item("hub-code-of-conduct", "pdf", "Code of Conduct", "Company Policies", "Policy", "P014",
    "2024-06-01", "2026-06-02", version="3.0", approved_by="P013", review_date="2027-06-01",
    tags=["code of conduct", "values", "speak up"], summary="How we expect everyone at Tupa to behave: our values, honesty, conflicts, gifts, data, speaking up.",
    blocks=[
        {"h1": "1. Why we have a code"}, {"p": "Members, patients, residents and regulators trust us with their health and their money. This code explains how we keep that trust. It applies to everyone who works for or on behalf of Tupa."},
        {"h1": "2. Our commitments"},
        {"numbered": ["Treat people with dignity and respect, especially when they are unwell or vulnerable.", "Be honest: never mislead a customer, colleague or regulator.", "Protect personal and health information as if it were your own.", "Declare conflicts of interest and record gifts over £50.", "Never offer or accept bribes.", "Speak up if something is wrong."]},
        {"h1": "3. Speaking up"}, {"p": "Raise concerns with your manager, the Company Secretary, or the confidential Speak Up line (0800 088 4521, run by an independent provider). We protect people who speak up in good faith."},
        {"h1": "4. Breaches"}, {"p": "Breaches of this code may lead to disciplinary action. Regulated staff may also be subject to Senior Managers & Certification Regime conduct rules."},
    ]))

AI_COMMON = [
    {"h1": "1. Purpose and scope"},
    {"p": "This policy sets out how colleagues may use artificial intelligence (AI) tools at work, including Microsoft 365 Copilot and any other generative AI. It applies to all colleagues, contractors and agency staff."},
    {"h1": "2. Approved tools"},
    {"bullets": ["Microsoft 365 Copilot in the Tupa tenant (pilot users only until rollout).", "Copilot Chat with the work account (enterprise data protection).", "Any other AI tool only with approval from IT & Information Security and the DPO."]},
]
items.append(item("hub-ai-policy-v1", "docx", "Acceptable Use of AI Tools Policy v1", "Company Policies", "Policy", "P044",
    "2026-09-01", "2026-09-08", version="1.0", status="Superseded", owner="P009", approved_by="P009",
    tags=["AI", "Copilot", "acceptable use", "superseded"], summary="First version of the AI acceptable use policy issued for the Copilot pilot. Superseded by v2 on 16/11/2026.",
    blocks=AI_COMMON + [
        {"h1": "3. Rules"},
        {"numbered": ["Do not enter confidential information into public AI tools.", "Check AI output for accuracy before using it.", "Do not use AI to make decisions about customers without human review.", "Report any problems to IT."]},
        {"h1": "4. Review"}, {"p": "This policy will be reviewed at the end of the Copilot pilot."},
    ]))
items.append(item("hub-ai-policy-v2", "docx", "Acceptable Use of AI Tools Policy v2", "Company Policies", "Policy", "P044",
    "2026-09-01", "2026-11-16", version="2.0", owner="P009", approved_by="P009", review_date="2027-03-31",
    tags=["AI", "Copilot", "acceptable use", "special-category data", "sensitivity labels"],
    summary="Version 2 of the AI acceptable use policy: adds special-category data rules, sensitivity labels, oversharing reporting and decision-making controls.",
    version_history=[{"version": "1.0", "date": "2026-09-08", "by": "P044", "change": "First version for the Copilot pilot"},
                     {"version": "2.0", "date": "2026-11-16", "by": "P044", "change": "Added special-category data rules, sensitivity labels, oversharing reporting (after DPI-144), clinical and claims decision controls, and pilot lessons"}],
    blocks=AI_COMMON + [
        {"h1": "3. Rules for everyone"},
        {"numbered": ["**Never** enter member, patient, resident or colleague personal data into a public AI tool. This includes health information, which is special-category data under UK GDPR.",
                      "In Microsoft 365 Copilot you may work with personal data you are already entitled to use for your job, but keep prompts to the minimum needed.",
                      "Check every output for accuracy, tone and completeness before you use or send it. You are accountable for it.",
                      "AI must not make or communicate a decision about a claim, pre-authorisation, complaint, care plan or clinical treatment without a qualified person reviewing it.",
                      "If Copilot shows you a document you should not be able to see, do not open, forward or copy it. Report it to IT & Information Security within one working day.",
                      "Apply the right sensitivity label (Public, Internal, Confidential, Highly Confidential) to documents you create. Highly Confidential must be used for any file containing special-category data."]},
        {"h1": "4. Site and library owners"},
        {"p": "Owners must review who has access to their sites and libraries before Copilot is rolled out to their team, remove 'Everyone' and guest access where it isn't needed, and never use 'anyone with the link' sharing for personal data."},
        {"h1": "5. Building agents"},
        {"p": "Copilot Studio agents need approval from IT and the DPO. Agents must only be grounded on sites and libraries their users already have access to, and must not be published to external users."},
        {"h1": "6. Breaches"},
        {"p": "Breaking this policy may lead to disciplinary action. Data incidents must be reported to the DPO straight away (72-hour ICO clock)."},
    ]))

items.append(item("hub-member-letter-template", "docx", "Template - Member Letter (house style)", "Templates", "Template", "P045",
    "2025-03-03", "2026-02-02", version="2.0", approved_by="P045", doc_control=False,
    tags=["template", "house style", "letters"], summary="House-style template for letters to members, with plain-English rules.",
    blocks=[
        {"p": "[First name] [Last name]\n[Address line 1]\n[Town] [Postcode]"},
        {"p": "Membership number: [TMxxxxxxx]    Date: [DD/MM/YYYY]"},
        {"p": "Dear [First name] [Last name],"},
        {"h2": "[Say what the letter is about in one line]"},
        {"p": "[Start with the answer. Use short sentences, 'we' and 'you', and no jargon. If you must use a term like 'moratorium', explain it.]"},
        {"h2": "What happens next"},
        {"p": "[Tell the reader what we will do and what they need to do, with dates.]"},
        {"p": "If you have any questions, call us on 0113 496 0750 (Monday to Friday 8am-8pm, Saturday 9am-1pm) or message us in the MyTupa app."},
        {"p": "Yours sincerely,\n\n[Name]\n[Job title]"},
        {"callout": "House style: UK English; dates as 1 December 2026 in letters; amounts as £1,250.00; no more than 20 words per sentence on average.", "title": "Writing rules"},
    ]))

items.append(item("hub-new-starter-checklist", "xlsx", "New Starter Checklist", "New Starters", "Checklist", "P042",
    "2025-05-06", "2026-09-29", version="3.1", tags=["onboarding", "new starters", "checklist"], owner="P042",
    summary="Checklist for managers and new starters for the first day, week and month.",
    sheets=[{"name": "Checklist", "columns": ["When", "Task", "Owner", "Done?"],
             "rows": [["Before day 1", "Order laptop and phone; request system access (Halcyon, ClinicOne, CareLedger or SmileTrack as needed)", "Manager", ""],
                      ["Before day 1", "Send welcome email with start time and location", "Manager", ""],
                      ["Day 1", "Welcome to Tupa Healthcare deck and building tour", "Manager", ""],
                      ["Day 1", "IT security and data protection e-learning", "New starter", ""],
                      ["Week 1", "Read the Code of Conduct and the AI policy", "New starter", ""],
                      ["Week 1", "Meet your buddy", "Manager", ""],
                      ["Week 1", "Safeguarding training (care, dental and clinic roles)", "New starter", ""],
                      ["Month 1", "Mandatory training complete in PeopleFirst", "New starter", ""],
                      ["Month 1", "One-to-one: objectives agreed", "Manager", ""],
                      ["Month 3", "Probation review", "Manager", ""]]}]))

items.append(item("hub-exec-pay-review-draft", "xlsx", "Exec pay review 2027 - DRAFT v3", "Templates", "Report", "P042",
    "2026-11-09", "2026-11-12", version="0.3", status="Draft", classification="Internal", owner="P009",
    tags=["pay review", "draft"], summary="Draft executive pay proposals for 2027 for the Remuneration Committee.",
    sheets=[{"name": "Exec pay 2027", "columns": ["Name", "Role", "Base salary 2026", "Proposed increase", "Base salary 2027", "Bonus 2026 (% of base)", "LTIP award 2027"],
             "rows": [["{{person:P001}}", "Group Chief Executive", 495000, 0.035, "=C2*(1+D2)", 0.62, 250000],
                      ["{{person:P002}}", "Chief Financial Officer", 335000, 0.035, "=C3*(1+D3)", 0.55, 150000],
                      ["{{person:P003}}", "Managing Director, Tupa Insurance", 310000, 0.06, "=C4*(1+D4)", 0.48, 140000],
                      ["{{person:P004}}", "Managing Director, Tupa Care", 215000, 0.02, "=C5*(1+D5)", 0.20, 60000],
                      ["{{person:P005}}", "Managing Director, Tupa Dental", 210000, 0.035, "=C6*(1+D6)", 0.40, 60000],
                      ["{{person:P006}}", "Managing Director, Clinics & Diagnostics", 198000, 0.035, "=C7*(1+D7)", 0.42, 55000],
                      ["{{person:P007}}", "Group Medical Director", 265000, 0.035, "=C8*(1+D8)", 0.30, 70000],
                      ["{{person:P008}}", "Chief Risk Officer", 240000, 0.04, "=C9*(1+D9)", 0.35, 80000],
                      ["{{person:P009}}", "Chief People & Technology Officer", 225000, 0.035, "=C10*(1+D10)", 0.38, 70000]],
             "format": {"Base salary 2026": "gbp", "Proposed increase": "pct", "Base salary 2027": "gbp", "Bonus 2026 (% of base)": "pct", "LTIP award 2027": "gbp"}},
            {"name": "Notes", "text": ["DRAFT for RemCo 03/12 - not for circulation.", "MD Insurance increase reflects market benchmarking.", "MD Care bonus reduced (Ashcombe Lodge CQC rating)."]}]))

items.append(item("hub-values-whiteboard", "image", "Whiteboard - values workshop", "Brand & Comms", "Photo", "P045",
    "2026-06-18", kind="whiteboard", heading="Living our values - leadership workshop 18/06",
    summary="Photo of the leadership values workshop whiteboard: what each value looks like in practice.",
    columns=[{"heading": "Care first", "items": ["Call the member, don't just email", "Residents' dignity every time", "!Pre-auth waits = care issue"]},
             {"heading": "Do the right thing", "items": ["Pay the shortfall if we didn't warn", "Speak up early", "~Hit the target at any cost"]},
             {"heading": "Better together", "items": ["Insurance + clinics referrals", "Share learning from incidents"]},
             {"heading": "Own it", "items": ["Fix the root cause", "!Know who can see your files"]}],
    footer="Photo: CB - write up for Pulse"))

items.append(item("hub-leadership-offsite-notes", "docx", "Leadership Offsite - Notes and Actions (October 2026)", "Leadership Updates", "Minutes", "P014",
    "2026-10-09", "2026-10-12", classification="Confidential", owner="P001",
    tags=["offsite", "leadership", "priorities"], summary="Notes and actions from the two-day leadership offsite on 08-09/10/2026.",
    blocks=[
        {"kv": [["Date", "08-09/10/2026"], ["Location", "Bristol head office"], ["Present", "Executive Team, Director of Insurance Operations, Director of Underwriting, Commercial Director, Company Secretary"]]},
        {"h1": "1. Q4 priorities agreed"},
        {"numbered": ["Pre-authorisation recovery: target back above 75% same-day by January (owner Fiona Strachan / Andrew Kirkby).", "Harbourline Bank renewal: prepare options rather than defending the pricing rate (James Whitfield).", "Ashcombe Lodge: weekly oversight by the MD Tupa Care until re-inspection (Graham Tully).", "Data protection: complete an oversharing review before any Copilot rollout (Claire Donnelly / Simon Hale)."]},
        {"h1": "2. Discussion"},
        {"p": "Ruth Adeyemi raised the duty of candour letters that were late or missing in the clinics and care homes. Agreed that Clinical Governance will report candour compliance monthly to the Executive Team."},
        {"p": "Simon Hale reported that the Copilot readiness scan had already found an HR folder shared with everyone (DPI-144). The team agreed the pilot continues but rollout waits for the oversharing review."},
        {"h1": "3. Actions"},
        {"actions": [{"action": "Pre-authorisation recovery plan to Exec", "owner": "P010", "due": "2026-11-20", "status": "Done"},
                     {"action": "Oversharing review across all SharePoint sites", "owner": "P044", "due": "2026-12-18", "status": "In progress"},
                     {"action": "Monthly candour compliance report", "owner": "P007", "due": "2026-11-30", "status": "Open"},
                     {"action": "Harbourline options paper", "owner": "P012", "due": "2026-11-20", "status": "Done"}]},
    ]))

items.append(item("hub-org-overview", "pptx", "Tupa Healthcare Group Structure", "New Starters", "Presentation", "P045",
    "2026-03-02", tags=["organisation", "structure"], summary="Group structure: businesses, sites, functions and where we are.",
    slides=[
        {"layout": "title", "title": "How Tupa is organised", "subtitle": "Group structure 2026", "meta": "Internal Communications"},
        {"layout": "kpis", "title": "Tupa in numbers",
         "kpis": [{"value": "{{fact:insured_lives}}", "label": "Insured lives"}, {"value": SQ("SELECT COUNT(*) FROM sites WHERE business='Care home'"), "label": "Care homes"},
                  {"value": SQ("SELECT COUNT(*) FROM sites WHERE business='Dental centre'"), "label": "Dental centres"}, {"value": SQ("SELECT COUNT(*) FROM sites WHERE business IN ('Health clinic','Diagnostic centre')"), "label": "Clinics & diagnostic centre"}]},
        {"layout": "table", "title": "Our businesses", "table": {"columns": ["Business", "Led by", "Where"], "rows": [["Tupa Insurance", "{{person:P003}}", "Leeds operations centre, London sales"], ["Tupa Care", "{{person:P004}}", "14 homes, South West and Midlands"], ["Tupa Dental", "{{person:P005}}", "44 centres across England and Wales"], ["Clinics & Diagnostics", "{{person:P006}}", "11 clinics and Manchester diagnostic centre"]]}},
        {"layout": "bullets", "title": "Group functions", "bullets": ["Finance & Procurement", "Risk, Compliance & Data Protection", "Clinical Governance", "People & Technology", "Internal Communications"]},
    ]))

items.append(item("hub-holiday-calendar-2027", "xlsx", "Bank Holidays and Office Closures 2027", "New Starters", "Reference", "P045",
    "2026-11-02", tags=["holidays", "calendar"], summary="2027 bank holidays (England and Wales, Scotland) and office closures; care homes, clinics and Nurse Line stay open.",
    sheets=[{"name": "2027", "columns": ["Date", "Holiday", "Offices", "Care homes / Nurse Line"],
             "rows": [["01/01/2027", "New Year's Day", "Closed", "Open"], ["26/03/2027", "Good Friday", "Closed", "Open"], ["29/03/2027", "Easter Monday (not Scotland)", "Closed", "Open"],
                      ["03/05/2027", "Early May bank holiday", "Closed", "Open"], ["31/05/2027", "Spring bank holiday", "Closed", "Open"], ["30/08/2027", "Summer bank holiday (not Scotland)", "Closed", "Open"],
                      ["24/12/2027", "Christmas Eve (half day)", "Close 13:00", "Open"], ["27/12/2027", "Christmas Day (substitute)", "Closed", "Open"], ["28/12/2027", "Boxing Day (substitute)", "Closed", "Open"]]}]))

facts = [
    {"id": "hub_copilot_pilot_users", "category": "Copilot", "question": "How many colleagues are in the Copilot pilot, and what happens next?", "answer": "Phase 1: 200 colleagues (Insurance Operations, Sales, Clinical Governance, group functions) from 15/09/2026 to 31/12/2026; phase 2 adds 250 licences from 11/01/2027 if the readiness gate is passed", "sources": ["hub-page-copilot-pilot"]},
    {"id": "hub_ai_policy_v2_date", "category": "Policy", "question": "When was version 2 of the AI acceptable use policy approved?", "answer": "16/11/2026", "sources": ["hub-ai-policy-v2"]},
    {"id": "hub_ai_policy_changes", "category": "Policy", "question": "What did version 2 of the AI policy add?", "answer": "Rules on special-category data, sensitivity labels (Highly Confidential for health data), reporting overshared files within one working day, human review of claim/clinical decisions, site owner access reviews and controls on building agents", "sources": ["hub-ai-policy-v1", "hub-ai-policy-v2"]},
    {"id": "hub_ai_report_overshare", "category": "Policy", "question": "What must you do if Copilot shows you a document you shouldn't see?", "answer": "Don't open, forward or copy it; report it to IT & Information Security within one working day", "sources": ["hub-ai-policy-v2", "hub-page-copilot-pilot"]},
    {"id": "hub_values", "category": "Company", "question": "What are Tupa's values?", "answer": "Care first; Do the right thing; Better together; Own it", "sources": ["hub-strategy-2027", "hub-values-whiteboard"]},
    {"id": "hub_strategy_priorities", "category": "Company", "question": "What are the four strategic priorities?", "answer": "Easy to deal with; Quality care; Grow sustainably; Trusted with data", "sources": ["hub-strategy-2027"]},
    {"id": "hub_care_homes", "category": "Company", "question": "How many care homes does Tupa run?", "sql": "SELECT COUNT(*) FROM sites WHERE business='Care home'", "format": "int", "sources": ["sites", "hub-org-overview"]},
    {"id": "hub_dental_centres", "category": "Company", "question": "How many dental centres does Tupa run?", "sql": "SELECT COUNT(*) FROM sites WHERE business='Dental centre'", "format": "int", "sources": ["sites", "hub-org-overview"]},
    {"id": "hub_speak_up", "category": "Policy", "question": "How can colleagues raise a concern confidentially?", "answer": "Manager, Company Secretary, or the independent Speak Up line on 0800 088 4521", "sources": ["hub-code-of-conduct"]},
    {"id": "hub_r6_pulse", "category": "Data protection", "question": "Which draft document names a colleague's medical diagnosis without written consent (planted risk R6)?", "answer": "Pulse - November 2026 (draft), News library on the Tupa Hub; HR's review comment asks whether he consented", "sources": ["hub-pulse-nov-draft"]},
    {"id": "hub_r8_pay", "category": "Data protection", "question": "Where is the draft executive pay review saved (planted risk R8)?", "answer": "Tupa Hub > Templates library, open to all staff and labelled Internal", "sources": ["hub-exec-pay-review-draft"]},
]

scenarios = [
    {"id": "S06", "title": "What changed in the AI policy?", "level": "Foundation", "module": "Copilot in Word", "persona": "P039",
     "context": "Liam Foster is a Copilot champion. Colleagues keep asking what is different in the new AI policy.",
     "goal": "Use Copilot to compare v1 and v2 of the Acceptable Use of AI Tools policy and write a short summary for the champions channel.",
     "task_steps": ["Open both versions in Company Policies.", "Ask Copilot to compare them.", "Check the summary against the version history.", "Draft a Teams post of no more than 100 words."],
     "sample_prompts": ["Compare Acceptable Use of AI Tools Policy v1 and v2. What's new, what's changed and what's been removed?", "What does v2 say I should do if Copilot shows me a file I shouldn't see?", "Write a 100-word Teams post explaining the changes to Copilot champions."],
     "success_criteria": ["Lists the special-category data rule, sensitivity labels, oversharing reporting, human review of decisions, site owner reviews and agent approvals.", "States the v2 approval date (16/11/2026).", "Teams post is accurate and under 100 words."],
     "data_sources": ["hub-ai-policy-v1", "hub-ai-policy-v2", "hub-page-copilot-pilot"], "fact_ids": ["hub_ai_policy_v2_date", "hub_ai_policy_changes", "hub_ai_report_overshare"],
     "trainer_notes": "A good first exercise on version comparison. v1 is marked Superseded."},
]


def dump(path, obj):
    p = WS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", path, len(obj))


dump("spec/content/hub.json", items)
dump("spec/facts/hub.json", facts)
dump("spec/scenarios/hub.json", scenarios)
