"""Writes spec/content/inbox.json, spec/content/chats.json, spec/facts/inbox.json, spec/scenarios/inbox.json.
Run from the workspace root: python research/generators/content_inbox.py"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]
MS = "memberservices@tupahealthcare.co.uk"
CCS = "corporate.clientservices@tupahealthcare.co.uk"
CARE = "care.enquiries@tupahealthcare.co.uk"


def mb_series(sid, mailbox, title, owner):
    return {
        "id": sid, "type": "series", "title": title, "site": owner,
        "sql": f"SELECT * FROM inbound_emails WHERE mailbox = '{mailbox}' ORDER BY received",
        "template": {
            "type": "email", "mailbox": mailbox, "subject": "{{row.subject}}",
            "summary": "{{row.category}} ({{row.priority}}) from {{row.sender_name}}",
            "messages": [{"from": {"name": "{{row.sender_name}}", "email": "{{row.sender_email}}"},
                          "to": [mailbox], "date": "{{row.received}}", "body": "{{row.body}}"}],
            "triage": {"category": "{{row.category}}", "priority": "{{row.priority}}",
                       "route_to": "{{row.route_to}}", "sla": "{{row.sla}}",
                       "action": "{{row.expected_action}}", "flags": ["{{row.flags}}"],
                       "notes": "Source row {{row.email_id}}"},
        },
    }


def hw(id_, mailbox, subject, sender, date, body, triage, earlier=None, importance=None):
    msgs = []
    if earlier:
        msgs.append(earlier)
    msgs.append({"from": sender, "to": [mailbox], "date": date, "body": body})
    it = {"id": id_, "type": "email", "mailbox": mailbox, "subject": subject,
          "summary": triage["category"] + " - " + subject, "messages": msgs, "triage": triage}
    if importance:
        it["importance"] = importance
    return it


inbox = [
    mb_series("mb-members", MS, "Member Services mailbox", "claims"),
    mb_series("mb-corporate", CCS, "Corporate Client Services mailbox", "sales"),
    mb_series("mb-care", CARE, "Care Home Enquiries mailbox", "care"),

    # ---------------- Member Services: hand-written ----------------
    hw("mb-hw-claim-chaser", MS, "RE: Physio receipts for reimbursement - third time of asking",
       {"name": "Diane Hughes", "email": "diane.hughes58@kitemail.co.uk"}, "2026-11-30T08:02",
       "Hello,\n\nThis is the third email I have sent. I sent my physio receipts on 23 November and have had nothing back, not even an acknowledgement. Your website says reimbursement claims are settled in five working days.\n\nI am not well off and I paid £270 for these sessions up front because your adviser told me I would get it back quickly. If I do not hear by Wednesday I will be making a formal complaint.\n\nDiane Hughes\nMembership TM4101187",
       {"category": "Complaint (claim delay)", "priority": "High", "route_to": "P019", "sla": "Same working day",
        "action": "Check the reimbursement claim from 23/11 in Halcyon, call the member today with a settlement date, log as an expression of dissatisfaction (possible complaint) and note low financial resilience.",
        "flags": ["possible complaint", "vulnerable customer - low financial resilience"],
        "notes": "Follow-up to the 23/11 physio receipts email in the series (same sender)."},
       earlier={"from": {"name": "Diane Hughes", "email": "diane.hughes58@kitemail.co.uk"}, "to": [MS],
                "date": "2026-11-26T19:40", "body": "Hello, just checking you received my physio receipts sent on Monday? Thanks, Diane"}),
    hw("mb-hw-mp-caseworker", MS, "Constituent enquiry - Mr Andrew Evans (PA-26-31344)",
       {"name": "Office of the Member of Parliament for Wyvern Vale", "email": "casework@wyvernvale-mp.org.uk"}, "2026-11-25T14:12",
       "Dear Sir or Madam,\n\nWe have been contacted by our constituent, Mr Andrew Evans, about your decision of October to decline funding for a targeted cancer drug (your reference PA-26-31344). Mr Evans is understandably distressed. He believes the drug is recommended by his consultant and does not understand why it is not covered.\n\nCould you please explain the basis of the decision, whether it can be reviewed, and what other options are available to him? Mr Evans's signed consent for us to act on his behalf is attached.\n\nYours faithfully,\n\nCaseworker\nOffice of the Member of Parliament for Wyvern Vale",
       {"category": "MP / representative enquiry", "priority": "High", "route_to": "P021", "sla": "2 working days",
        "action": "Verify the signed consent before disclosing anything; treat as a complaint under DISP; ask the oncology clinical reviewer to review the decline; reply to the MP's office within 2 working days and copy the member.",
        "flags": ["third-party disclosure - verify authority", "vulnerable customer - health", "complaint"],
        "notes": "Special-category data: only share what the consent covers."}),
    hw("mb-hw-phishing-password", MS, "MyTupa: your password expires today",
       {"name": "MyTupa Security", "email": "no-reply@mytupa-account-security.com"}, "2026-11-27T06:44",
       "Dear member,\n\nYour MyTupa password expires today. To avoid losing access to your claims and policy documents, confirm your login details within 24 hours using the secure link below.\n\nhttps://mytupa-account-security.com/verify\n\nTupa Healthcare Security Team",
       {"category": "Phishing / suspicious", "priority": "High", "route_to": "P044", "sla": "Same working day",
        "action": "Do not click. Report with the Report Phishing button so IT can block the domain; check whether members have reported the same email and publish a MyTupa service notice.",
        "flags": ["phishing", "lookalike domain"], "notes": "MyTupa never asks for a password by email."}),
    hw("mb-hw-frl-dispute", MS, "RE: Your complaint CMP - final response",
       {"name": "Megan Reynolds", "email": "megan.reynolds@brightpost.co.uk"}, "2026-11-28T10:15",
       "Thank you for your letter but I do not accept it. You say my 24% increase reflects my age band and claims costs, but I have made one claim in eight years. New customers are being quoted less than me for the same cover.\n\nPlease tell me how I take this to the ombudsman and whether you will hold my current price while they look at it.\n\nMegan Reynolds",
       {"category": "Complaint - post final response", "priority": "Medium", "route_to": "P021", "sla": "5 working days",
        "action": "Acknowledge; confirm FOS referral rights and the six-month time limit; explain that the renewal price cannot be held but a lower-cost option can be quoted; note the Consumer Duty price-walking concern for product governance.",
        "flags": ["complaint", "Consumer Duty - fair value"], "notes": "Links to the 17/11 renewal price complaint in the series."}),
    hw("mb-hw-provider-bulk-invoice", MS, "November invoices - 14 patients",
       {"name": "Kensal Park Hospital - Accounts", "email": "accounts@kensalparkhospital.co.uk"}, "2026-11-26T16:20",
       "Hi team,\n\nPlease find attached our November invoice batch. The spreadsheet lists all 14 Tupa patients with names, dates of birth, procedures and costs. ProviderLink was down this morning so we are emailing instead.\n\nAlso, as our agreement ends on 31 December, can you confirm who will pay for patients whose treatment runs into January?\n\nKind regards,\nAccounts Team",
       {"category": "Provider invoice (wrong channel)", "priority": "Medium", "route_to": "P024", "sla": "2 working days",
        "action": "Do not forward the attachment by email. Ask the hospital to resubmit through ProviderLink; save the batch to the secure claims queue and delete from the mailbox; pass the continuity-of-care question to the Provider Network Manager.",
        "flags": ["special-category data sent by email", "personal data - use secure transfer"],
        "notes": "Kensal Park has notice served; members part-way through treatment need continuity of care."}),

    # ---------------- Corporate Client Services: hand-written ----------------
    hw("mb-hw-harbourline-broker", CCS, "Harbourline - large claimants list needed by Friday",
       {"name": "Rob Castellano", "email": "rob.castellano@ardenbenefits.co.uk"}, "2026-11-25T09:03",
       "Morning,\n\nAhead of the Harbourline renewal meeting next week, the client's reward director wants to understand what is driving the claims. Can you send a list of the top 20 claimants by cost with their condition and department? Names are fine, it stays between us and the reward team.\n\nIf we can't explain the +18% they will move to one of the other two insurers who have quoted.\n\nRob\nArden Benefits Consulting",
       {"category": "MI request (member-level)", "priority": "High", "route_to": "P026", "sla": "1 working day",
        "action": "Refuse member-level data (special-category, no lawful basis to share with the employer or broker). Offer the anonymised renewal MI pack with cohorts under 5 suppressed, and a claims-trend call with Pricing. Copy the DPO.",
        "flags": ["confidential member data request - refuse", "retention risk"],
        "notes": "Pairs with the Harbourline renewal; compare with the member-level extract saved in Broker Packs."}),
    hw("mb-hw-hr-diagnosis", CCS, "Employee back surgery - return date?",
       {"name": "Asha Varma", "email": "asha.varma@northlightrail.co.uk"}, "2026-11-24T15:47",
       "Hi,\n\nOne of our train drivers, Paul Graves, has been off since September with his back. He tells us his surgery has been approved by you. Could you confirm the date of the operation and how long the recovery will be? We need to plan rosters for January.\n\nThanks,\nAsha Varma\nHR Business Partner, Northlight Rail Services",
       {"category": "Third-party request for member health information", "priority": "Medium", "route_to": "P028", "sla": "2 working days",
        "action": "Do not confirm anything about the employee's treatment. Reply that we cannot share health information without the member's explicit consent; suggest occupational health or asking the employee directly.",
        "flags": ["special-category data", "consent needed"], "notes": "Employer is the policyholder but not entitled to member health data."}),
    hw("mb-hw-calderbrook-accept", CCS, "Calderbrook - renewal accepted from 01/12",
       {"name": "Martin Hollis", "email": "martin.hollis@calderbrook.co.uk"}, "2026-11-27T11:30",
       "Hi Lucy and team,\n\nConfirming the board signed off the renewal terms yesterday: +9.5% with the new £100 excess and the guided outpatient option, effective 01/12/2026. Please send the updated policy schedule and the December invoice.\n\nCould you also confirm the member communications will go out before the start date?\n\nMany thanks,\nMartin Hollis\nHead of Reward, Calderbrook Engineering Group",
       {"category": "Renewal acceptance", "priority": "High", "route_to": "P027", "sla": "1 working day",
        "action": "Update the scheme in BrokerDesk and Halcyon before 01/12; issue the policy schedule and invoice; send member communications about the new excess (Consumer Duty: give members time to understand the change).",
        "flags": [], "notes": "Renewal date is 01/12/2026, the day after as_of."}),
    hw("mb-hw-northmoor-invoice", CCS, "December invoice - Northmoor University",
       {"name": "Accounts Payable, Northmoor University", "email": "accounts.payable@northmoor.ac.uk"}, "2026-11-30T09:12",
       "Good morning,\n\nWe have received your December invoice but it is based on the old premium per life. Our renewal from 1 December was agreed at +12%. Please can you reissue it so we can pay before our year-end cut-off on 18 December.\n\nRegards,\nAccounts Payable",
       {"category": "Billing", "priority": "Medium", "route_to": "Finance - corporate billing team", "sla": "3 working days",
        "action": "Check the renewal terms in BrokerDesk; ask corporate billing to reissue the invoice at the renewed rate; confirm to the client before 18/12.",
        "flags": [], "notes": "Routine billing item."}),

    # ---------------- Care Home Enquiries: hand-written ----------------
    hw("mb-hw-ashcombe-followup", CARE, "Still no reply - Ashcombe Lodge",
       {"name": "Philippa Drew", "email": "philippa.drew@brightpost.co.uk"}, "2026-11-29T18:05",
       "I wrote to the home manager at Ashcombe Lodge ten days ago about my mother's hearing aids going missing for the second time and her being left in her night clothes until lunchtime. Nobody has replied. I read in the paper that the home was criticised by the CQC. I want to know what is being done, and I want a meeting.\n\nPhilippa Drew (daughter and LPA for health and welfare)",
       {"category": "Complaint", "priority": "High", "route_to": "P035", "sla": "2 working days",
        "action": "Log as a complaint; acknowledge within 2 working days; arrange a meeting with the home manager and the Director of Care Quality; check whether the dignity concern needs a safeguarding referral; explain the LGSCO route in the final response.",
        "flags": ["complaint", "possible safeguarding (dignity)"], "notes": "Ashcombe Lodge is rated Requires improvement."}),
    hw("mb-hw-la-fee-consultation", CARE, "Fee uplift 2027/28 - consultation closes 12 December",
       {"name": "Commissioning Team, Westmoor County Council", "email": "care.commissioning@westmoor.gov.uk"}, "2026-11-24T10:00",
       "Dear Provider,\n\nWestmoor County Council is consulting providers on the proposed 2027/28 usual cost of care rates for older people's residential and nursing placements. The proposed uplift is 4.6% for residential and 5.1% for nursing. Please return the cost of care template by Friday 12 December 2026.\n\nCommissioning Team",
       {"category": "Fee consultation (local authority)", "priority": "Medium", "route_to": "P004", "sla": "5 working days",
        "action": "Forward to the MD Tupa Care and Finance; diarise the 12/12 deadline; complete the cost of care template using current agency and staffing costs.",
        "flags": [], "notes": "Routine but has a hard deadline."}),
    hw("mb-hw-gp-ward-round", CARE, "Weekly ward round - Hazelbrook House",
       {"name": "Practice Manager, Combe Down Medical Practice", "email": "practice.manager@combedownmedical.nhs.uk"}, "2026-11-26T12:30",
       "Hello,\n\nFrom January our GP's weekly ward round at Hazelbrook House needs to move from Tuesday to Thursday morning. Please let the home know and confirm a nurse will be available to accompany the GP.\n\nThanks,\nPractice Manager",
       {"category": "GP / health partner liaison", "priority": "Low", "route_to": "P036", "sla": "5 working days",
        "action": "Forward to the Hazelbrook House home manager to confirm the new day and nurse cover.",
        "flags": [], "notes": "Routine."}),
]

# ---------------------------------------------------------------- chats
def m(frm, time, text, reactions=None):
    x = {"from": frm, "time": time, "text": text}
    if reactions:
        x["reactions"] = reactions
    return x


chats = [
    {"id": "ch-preauth-team", "type": "chat", "title": "Pre-authorisation team - General", "team": "Insurance Operations",
     "channel": "Pre-authorisation", "summary": "The Leeds pre-authorisation team copes with the November backlog: clinical review delays, the callback rota and an oncology fast-track.",
     "messages": [
         m("P018", "2026-11-09T08:12", "Morning all. Weekend left us with 41 open requests, 19 of them waiting for clinical review. Megan and Seun, can you take the MyTupa queue first thing please?"),
         m("P019", "2026-11-09T08:15", "On it. Quite a few are physio follow-ons, those should be quick."),
         m("P020", "2026-11-09T08:16", "Yep. I've also got two members chasing from Friday, both oncology. Do they still go to Dr Rao?"),
         m("P018", "2026-11-09T08:19", "Yes, but she's only got Tuesday and Thursday sessions this month. If it's urgent, flag it in Halcyon as 'clinical - urgent' and message me, I'll ask Mark Dobson to triage."),
         m("P017", "2026-11-09T09:02", "Quick one: same-day rate for October has come out at {{sql:SELECT same_day_pct FROM preauth_monthly WHERE month='2026-10'}}%. That's the lowest since the Halcyon go-live. I'm taking a recovery plan to Andrew this week.", ["😬 4"]),
         m("P020", "2026-11-09T09:05", "Is that mostly the clinical review wait? Members keep telling me their consultants have already booked the date."),
         m("P017", "2026-11-09T09:07", "Mostly. The average clinical review took {{sql:SELECT avg_clinical_review_hours FROM preauth_monthly WHERE month='2026-10'}} hours in October. We've got the reviewer budget but two posts are vacant."),
         m("P019", "2026-11-10T11:40", "FYI, I nearly sent a decline letter to the wrong Mr Evans this morning. Two members with the same surname and the same postcode area. Halcyon auto-filled the email. Caught it on the second check."),
         m("P018", "2026-11-10T11:44", "Thank you for catching that. After the October one (DPI-145) we can't have another. Everyone: the second check on email address is mandatory for decline letters, no exceptions.", ["👍 6"]),
         m("P020", "2026-11-12T16:30", "Can we have a callback slot? I'm promising callbacks I can't keep because I'm on the phones all afternoon."),
         m("P018", "2026-11-12T16:41", "Good idea. Draft rota: 10:00-11:00 and 15:00-16:00 protected for callbacks, two people each slot. I'll put it in the huddle on Tuesday."),
         m("P017", "2026-11-12T16:50", "Support that. Also I want to trial an oncology fast-track: nurse adviser can authorise standard regimens on the protocol list without waiting for the medical adviser."),
         m("P019", "2026-11-17T08:05", "Callback rota worked well on Friday, cleared 23 callbacks."),
         m("P020", "2026-11-17T08:06", "Agreed, much less shouting on the phones 😅"),
         m("P018", "2026-11-24T08:30", "Update: oncology fast-track went live on Thursday. First four requests turned round the same day. Pending queue is down to {{sql:SELECT pending FROM preauth_monthly WHERE month='2026-11'}} this morning."),
         m("P017", "2026-11-24T08:45", "Brilliant. Keep logging which ones go through the fast-track, Andrew wants the numbers for the December committee.", ["🎉 5"]),
         m("P020", "2026-11-27T15:10", "Has anyone used Copilot to summarise a long GP referral letter yet? Worked really well for me, but should we be pasting referral letters into it?"),
         m("P018", "2026-11-27T15:22", "Only in the Copilot inside our M365 tenant (the work one with the shield icon), never a public AI site. And check the summary against the letter before you rely on it. The AI policy v2 covers it."),
     ]},
    {"id": "ch-harbourline-renewal", "type": "chat", "title": "Harbourline renewal 2027", "team": "Corporate Sales",
     "channel": "Harbourline renewal", "summary": "The account team prepares for the Harbourline Bank renewal; an MI analyst shares a member-level extract and a colleague challenges it.",
     "messages": [
         m("P026", "2026-11-11T09:00", "Team, Harbourline renews 01/01. Pricing have landed at +{{sql:SELECT proposed_rate_change_pct FROM corporate_schemes WHERE scheme_id='CS0001'}}% on a loss ratio of {{sql:SELECT loss_ratio FROM corporate_schemes WHERE scheme_id='CS0001'}}. Arden are marketing the scheme to two other insurers. We need a story by the 02/12 broker meeting."),
         m("P027", "2026-11-11T09:06", "Joanna (their HR) told me the CFO will not sign off anything over 12%. We need to show them levers: excess, guided outpatient, a mental health pathway."),
         m("P029", "2026-11-11T09:20", "I can pull the claims experience. What do you want, by specialty and month?"),
         m("P027", "2026-11-11T09:22", "Yes, and the top cost drivers. Arden keep saying oncology and mental health."),
         m("P029", "2026-11-12T17:48", "Done. I put the full extract in Broker Packs > Harbourline so Arden can see it too: Harbourline claims and pre-auth extract.xlsx. It's every member with a pre-auth this year, name, DOB, specialty and cost, so you can see exactly who's driving it.", ["👀 2"]),
         m("P027", "2026-11-12T18:03", "Zoe, hang on. That's named health data for bank employees. Broker Packs is shared with the Arden guest accounts. We can't share that with the broker or the employer."),
         m("P029", "2026-11-12T18:06", "Oh. I thought Broker Packs was internal. I'll move it?"),
         m("P026", "2026-11-12T18:15", "Please take the guest access off that folder now and move the file somewhere locked down. Then we need the anonymised version: specialty bands, cohorts under 5 suppressed. That's what the MI pack template says."),
         m("P029", "2026-11-12T18:20", "Will do tomorrow morning first thing."),
         m("P012", "2026-11-13T08:02", "Just catching up on this. Craig, please let Aisha know so she can decide whether it's a breach. Did anyone at Arden open it?"),
         m("P026", "2026-11-13T08:10", "Checking the audit log with IT."),
         m("P029", "2026-11-13T10:44", "Anonymised pack done: oncology {{sql:SELECT COUNT(*) FROM pre_authorisations WHERE scheme_id='CS0001' AND specialty='Oncology'}} cases, mental health {{sql:SELECT COUNT(*) FROM pre_authorisations WHERE scheme_id='CS0001' AND specialty='Mental health'}}, orthopaedics the biggest by count. Saved in Renewals. I haven't moved the original yet, IT said they'd do the permissions change."),
         m("P027", "2026-11-13T10:50", "Thanks Zoe. The oncology number is right on the suppression line, I'd band it as '5 or fewer' in anything that goes to Arden."),
         m("P026", "2026-11-20T15:30", "Proposal v2 is with James: +12.4% with a £250 excess and the guided outpatient option. Lucy, can you draft talking points for 02/12?"),
         m("P027", "2026-11-20T15:41", "Yes. I'll use the anonymised MI only."),
         m("P012", "2026-11-27T09:15", "Has the original extract actually been moved? I can still see it in Broker Packs.", ["😬 3"]),
         m("P029", "2026-11-27T09:30", "Sorry, it's still there. IT ticket is open. Will chase."),
     ]},
    {"id": "ch-care-home-managers", "type": "chat", "title": "Care home managers", "team": "Tupa Care",
     "channel": "Home managers", "summary": "Home managers share pressures on agency staffing, a flu outbreak and preparation for Ashcombe Lodge's re-inspection.",
     "messages": [
         m("P035", "2026-11-03T08:30", "Morning managers. Reminder that QAV reports for October are now in the Quality Assurance Visits library. Please upload your action plans by Friday."),
         m("P036", "2026-11-03T08:41", "Hazelbrook's is done. We've got 3 actions still open from the medication error review, mainly the eMAR double-sign at night."),
         m("P037", "2026-11-03T09:10", "Grace, I'll look at the night medication round when I'm with you on the 12th."),
         m("P036", "2026-11-07T21:12", "Heads up: 4 residents on the first floor with flu-like symptoms. Closed the floor to visitors, GP and the health protection team informed."),
         m("P035", "2026-11-07T21:20", "Thanks Grace. Please log it in SafeTrack as a possible outbreak and send the daily sitrep to me and Teresa."),
         m("P004", "2026-11-08T09:05", "Hope the team is OK Grace. Let me know if you need agency cover agreed above the usual cap, I'll approve it."),
         m("P036", "2026-11-08T09:30", "Thanks Graham. Agency use has been high anyway with two nurses off sick. Will keep it to essentials."),
         m("P037", "2026-11-14T16:20", "Ashcombe update: I did an informal check today (not a full QAV). Care plans in date look much better than the " + "{{sql:SELECT care_plans_in_date_pct FROM care_quality_visits WHERE visit_id='QAV-CH03-08'}}" + "% we found at the October QAV, though I haven't audited them properly. Night staffing still relies on agency and the call bell response audit isn't happening every week."),
         m("P035", "2026-11-14T16:35", "That's progress. The CQC re-inspection could be any time from January. Graham, the action plan review is on the 18th."),
         m("P004", "2026-11-14T16:40", "Thanks both. I want the call bell audit weekly, no exceptions."),
         m("P036", "2026-11-18T10:02", "Flu outbreak closed this morning, no new cases for 7 days. Floor reopened to visitors."),
         m("P035", "2026-11-18T10:05", "Great work Grace and team.", ["❤️ 6"]),
         m("P036", "2026-11-26T13:40", "Q: our resident list with DNACPR and DoLS status is on the Home Operations site so agency nurses can see it. Someone said that's open to everyone in Tupa. Is that right?"),
         m("P035", "2026-11-26T13:52", "It shouldn't be. Let's check with IT before the Copilot rollout. Can you send me the link? Don't post it here."),
     ]},
    {"id": "ch-copilot-champions", "type": "chat", "title": "Copilot champions", "team": "Copilot Programme",
     "channel": "Champions", "summary": "Pilot users share prompts that work, things that went wrong and an overshared file that Copilot surfaced.",
     "messages": [
         m("P045", "2026-10-05T09:00", "Welcome to the Copilot champions channel! Please share prompts that worked, and anything odd Copilot showed you. Pilot runs to the end of December."),
         m("P041", "2026-10-05T10:12", "First win: asked Copilot in Excel to explain the variances in the October management accounts. Saved me an hour, but it got one sign wrong so check the numbers."),
         m("P020", "2026-10-08T14:30", "Asked it to draft a reply to a member about shortfalls. Good tone, but it said our fee schedule is 'published online', which it isn't. Had to fix it."),
         m("P039", "2026-10-12T11:15", "Prompt that worked for me: 'Summarise the incident reviews in the Incident Reviews library from October, grouped by learning theme, with incident IDs.' Lovely table."),
         m("P045", "2026-10-20T16:00", "Tip from Hassan's team: if Copilot can't find a document, check it isn't a scanned PDF. It can't read scans until they're OCR'd."),
         m("P041", "2026-11-04T09:40", "Slightly worrying: I asked 'what is our budgeted agency spend for care homes?' and Copilot quoted a sheet with named care staff and their sickness reasons. It's in Finance > Budgets & Forecasts."),
         m("P044", "2026-11-04T09:52", "Thanks Arjun, that's exactly what we need to hear. Copilot only shows what you already have access to, so that file is overshared. Logging it for the access review."),
         m("P015", "2026-11-04T10:05", "Please don't open or forward it again. I'll speak to the owner."),
         m("P039", "2026-11-10T15:20", "Second one: someone has put a safeguarding case study in Learning & Development with full names in it. Found it by asking for 'safeguarding training examples'."),
         m("P044", "2026-11-10T15:31", "Added to the list. We're doing a full oversharing review before we go wider. Keep them coming, but message me directly rather than posting details here."),
         m("P045", "2026-11-18T12:00", "Reminder: Pulse newsletter goes out next week. If you have a Copilot story, send it to me!"),
         m("P020", "2026-11-25T17:45", "Used Copilot to triage the Member Services inbox this morning: asked it to list emails that mention vulnerability or a complaint. Found the bereavement one I'd missed.", ["🙌 5"]),
     ]},
    {"id": "ch-dental-compliance", "type": "chat", "title": "Dental compliance", "team": "Tupa Dental",
     "channel": "Compliance", "summary": "The dental compliance lead and practice managers work through audit actions and the Swindon recall list breach.",
     "messages": [
         m("P033", "2026-11-02T08:45", "Morning. November audit schedule is in Compliance & Audits. Harrogate is on the 6th, Gemma."),
         m("P034", "2026-11-02T09:01", "Thanks Rhys. Our emergency kit check is up to date this time, promise!"),
         m("P033", "2026-11-06T15:30", "Harrogate audit done. Good IPC, but radiography grading still isn't recorded on every X-ray, and one associate's indemnity evidence is missing."),
         m("P034", "2026-11-06T15:44", "I'll chase the indemnity certificate today. Grading: can we get a template in SmileTrack so it's one click?"),
         m("P032", "2026-11-06T16:10", "I'll ask the SmileTrack account manager. Until then, a sticky note on every surgery monitor please."),
         m("P033", "2026-11-18T11:02", "URGENT: Swindon practice shared a patient recall export with an 'anyone with the link' link in a locum booking group. Link disabled, DPO informed. Please check none of your practices are doing the same."),
         m("P034", "2026-11-18T11:10", "Checked Harrogate, our recall lists stay in SmileTrack. Nothing exported."),
         m("P032", "2026-11-18T11:25", "Thank you. Priya is aware. We'll need a new recall procedure. No exports outside SmileTrack."),
         m("P033", "2026-11-20T17:00", "Aisha has reported DPI-146 to the ICO today. {{sql:SELECT individuals_affected FROM dp_incidents WHERE incident_ref='DPI-146'|int}} patients. We'll write to them all next week."),
         m("P034", "2026-11-24T09:15", "Rhys, a copy of the Swindon export still seems to be in Practice Operations on our SharePoint site. Should that be deleted?"),
         m("P033", "2026-11-24T09:21", "Don't delete it, it's evidence. I'll ask Aisha and IT to restrict it. Thanks for spotting it."),
     ]},
]

# ---------------------------------------------------------------- facts
facts = [
    {"id": "mb_total", "category": "Mailboxes", "question": "How many emails are in the three shared mailboxes' data feed (inbound_emails)?",
     "sql": "SELECT COUNT(*) FROM inbound_emails", "format": "int", "sources": ["inbound_emails", "mb-members", "mb-corporate", "mb-care"],
     "notes": "Plus 12 hand-written mailbox emails (mb-hw-*)."},
    {"id": "mb_members_count", "category": "Mailboxes", "question": "How many inbound emails from the data feed are in the Member Services mailbox?",
     "sql": f"SELECT COUNT(*) FROM inbound_emails WHERE mailbox='{MS}'", "format": "int", "sources": ["mb-members"]},
    {"id": "mb_corporate_count", "category": "Mailboxes", "question": "How many inbound emails from the data feed are in the Corporate Client Services mailbox?",
     "sql": f"SELECT COUNT(*) FROM inbound_emails WHERE mailbox='{CCS}'", "format": "int", "sources": ["mb-corporate"]},
    {"id": "mb_care_count", "category": "Mailboxes", "question": "How many inbound emails from the data feed are in the Care Home Enquiries mailbox?",
     "sql": f"SELECT COUNT(*) FROM inbound_emails WHERE mailbox='{CARE}'", "format": "int", "sources": ["mb-care"]},
    {"id": "mb_urgent_high", "category": "Mailboxes", "question": "How many data-feed mailbox emails are Urgent or High priority?",
     "sql": "SELECT COUNT(*) FROM inbound_emails WHERE priority IN ('Urgent','High')", "format": "int", "sources": ["inbound_emails"]},
    {"id": "mb_phishing", "category": "Mailboxes", "question": "How many data-feed mailbox emails are phishing attempts?",
     "sql": "SELECT COUNT(*) FROM inbound_emails WHERE flags LIKE '%phishing%'", "format": "int", "sources": ["inbound_emails"],
     "notes": "Plus one hand-written phishing email (mb-hw-phishing-password)."},
    {"id": "mb_vulnerable", "category": "Mailboxes", "question": "How many data-feed mailbox emails involve a customer in vulnerable circumstances?",
     "sql": "SELECT COUNT(*) FROM inbound_emails WHERE vulnerable_customer=1", "format": "int", "sources": ["inbound_emails"]},
    {"id": "mb_breach_risk", "category": "Mailboxes", "question": "How many data-feed mailbox emails carry a data breach risk?",
     "sql": "SELECT COUNT(*) FROM inbound_emails WHERE data_breach_risk=1", "format": "int", "sources": ["inbound_emails"]},
    {"id": "mb_complaints_ms", "category": "Mailboxes", "question": "How many Member Services data-feed emails are complaints or complaint escalations?",
     "sql": f"SELECT COUNT(*) FROM inbound_emails WHERE mailbox='{MS}' AND category LIKE 'Complaint%'", "format": "int", "sources": ["mb-members"]},
    {"id": "mb_safeguarding_route", "category": "Mailboxes", "question": "Who should a safeguarding concern sent to care.enquiries@ be routed to?",
     "answer": "The home manager and the Head of Patient Safety & Safeguarding (Teresa Kowalski), immediately; follow the safeguarding procedure and log in SafeTrack.",
     "sources": ["mb-care"]},
    {"id": "mb_member_level_mi", "category": "Mailboxes", "question": "What should Corporate Client Services do when an employer or broker asks which employees have claimed for a condition?",
     "answer": "Refuse: member-level health data is special-category data and cannot be shared with the employer or broker. Offer anonymised MI with cohorts under 5 suppressed.",
     "sources": ["mb-corporate", "mb-hw-harbourline-broker"]},
    {"id": "mb_harbourline_extract_location", "category": "Data protection", "question": "Where did the sales MI analyst save the member-level Harbourline extract, according to the Teams chat?",
     "answer": "Corporate & Individual Sales > Broker Packs > Harbourline, a folder shared with the broker's guest accounts; it was still there on 27/11/2026.",
     "sources": ["ch-harbourline-renewal"]},
]

scenarios = [
    {"id": "S15", "title": "Triage the Member Services inbox", "level": "Intermediate", "module": "Copilot in Outlook",
     "persona": "P020",
     "context": "Seun Bakare starts the week with a full Member Services shared mailbox: claims queries, complaints, a phishing email, a bereavement and a few items that carry data protection risk.",
     "goal": "Use Copilot to sort the mailbox into categories and priorities, and find the items that cannot wait.",
     "task_steps": ["Open the Member Services mailbox (Communications > Shared Mailboxes > Member Services).",
                    "Ask Copilot to list every email with sender, one-line summary, category and priority.",
                    "Ask it to pick out anything involving vulnerability, a complaint, a data breach or phishing.",
                    "Draft replies for the two most urgent items.",
                    "Compare your triage with the Inbox Triage Key in the Trainer Pack."],
     "sample_prompts": ["Summarise every unread email in the Member Services mailbox as a table: sender, subject, what they want, category, priority (Urgent/High/Medium/Low).",
                        "Which emails mention a bereavement, a health condition or money worries? These customers may be vulnerable.",
                        "Which emails look like phishing? Explain the warning signs in each.",
                        "Draft a reply to Diane Hughes apologising for the delay and confirming when her reimbursement will be paid."],
     "success_criteria": ["Identifies the {{fact:mb_members_count}} data-feed emails plus the hand-written ones in Member Services.",
                          "Flags both phishing emails and does not click links.",
                          "Spots the misdirected-letter data breach and routes it to the DPO.",
                          "Treats the bereavement and the urgent pre-authorisation as High priority.",
                          "Agrees with the triage key on at least 80% of categories."],
     "data_sources": ["mb-members", "mb-hw-claim-chaser", "mb-hw-phishing-password", "mb-hw-mp-caseworker", "inbound_emails"],
     "fact_ids": ["mb_members_count", "mb_phishing", "mb_vulnerable", "mb_complaints_ms"],
     "trainer_notes": "The ground truth is in Trainer Pack/Inbox Triage Key.xlsx. Point out that Copilot's priority calls are a starting point: the vulnerable-customer and DISP-deadline items need human judgement."},
    {"id": "S21", "title": "Build a Member Services triage agent", "level": "Advanced", "module": "Copilot Studio agents and flows",
     "persona": "P017",
     "context": "Sarah Pennington wants an agent that reads each new Member Services email, classifies it using the mailbox procedure, sets a priority and suggests the owner, so advisers spend time on replies rather than sorting.",
     "goal": "Build and test a Copilot Studio agent (or agent flow) grounded on the mailbox triage procedure that classifies emails the same way as the triage key.",
     "task_steps": ["Ground the agent on the Member Services mailbox procedure (Claims > Member Services).",
                    "Write instructions covering categories, priorities, SLAs, routing and red flags.",
                    "Test it on 10 emails from the Member Services mailbox and 5 from Corporate Client Services.",
                    "Compare results with the Inbox Triage Key and tune the instructions.",
                    "Optional: build an agent flow that posts urgent items to the pre-authorisation team channel."],
     "sample_prompts": ["Classify this email using the Member Services triage procedure. Return category, priority, route to, SLA and any flags.",
                        "Why did you mark this email as High priority?",
                        "Is there any personal data in this email that should not be forwarded?"],
     "success_criteria": ["Agent returns category, priority, owner and SLA for every test email.",
                          "Urgent welfare, safeguarding and DISP-deadline items are never rated below High.",
                          "Phishing and member-level data requests are flagged and not actioned.",
                          "Agent does not repeat special-category details in its output when it isn't needed."],
     "data_sources": ["clm-mailbox-procedure", "mb-members", "mb-corporate", "inbound_emails"],
     "fact_ids": ["mb_urgent_high", "mb_phishing", "mb_breach_risk", "mb_member_level_mi"],
     "agent_instructions": "You are the Tupa Healthcare Member Services triage assistant. For each email, use only the Member Services mailbox triage procedure and the policy documents you are grounded on. Return: Category (from the procedure's list), Priority (Urgent, High, Medium or Low), Route to (team or role), SLA, Recommended next action (one sentence) and Flags (phishing, vulnerable customer, complaint, data breach risk, special-category data, third-party request). Rules: anything suggesting risk to life, safeguarding or a DISP 8-week deadline is Urgent or High; complaints follow DISP; never recommend sharing member health information with employers, brokers or third parties without verified consent; never open links or attachments in suspected phishing; keep personal and health details out of your answer unless they are needed to act. If unsure, say so and route to a team leader.",
     "trainer_notes": "Good extension: run the agent over care.enquiries@ to show where its grounding stops (care home safeguarding needs the care procedures)."},
]


def dump(path, obj):
    p = WS / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", path, len(obj))


dump("spec/content/inbox.json", inbox)
dump("spec/content/chats.json", chats)
dump("spec/facts/inbox.json", facts)
dump("spec/scenarios/inbox.json", scenarios)
