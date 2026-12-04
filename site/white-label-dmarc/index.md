---
title: "White-label DMARC to p=reject for MSPs | Jeiperd"
description: "Staged DMARC migration to p=reject under your brand: sender inventory, SPF and DKIM fixes, close-out report. US$250 per domain. Book a 15-min call."
url: "https://n03-tecnico-marca-blanca-msp.vercel.app/white-label-dmarc/"
lang: "en"
updated: "2026-12-04"
---

## What's included

- Publishing p=none with aggregate reports (rua) sent to your reporting mailbox, or to mine if you authorize it.
- Two to three weeks of reports to list every service that sends mail as the domain.
- SPF fixed to stay within 10 DNS lookups, and DKIM set up for each sender.
- A staged policy: quarantine pct=25, then quarantine, then reject. Each step waits until at least 98% of legitimate mail passes DMARC.
- A close-out report with your logo: stages with dates, authorized senders and maintenance notes.

## How the migration runs

- You confirm in writing that you manage the domain and what I am allowed to do.
- I warn you before every DNS change. The change is made by whoever holds DNS access under our agreement.
- Every hour is logged against a ticket in your PSA.
- You send the close-out report to your client. My name does not appear on it.

## Sample deliverable

DMARC close-out made for a fictitious MSP, “Caribe IT Partners (demo)”, and an invented client:

[DMARC migration close-out (PDF)](https://n03-tecnico-marca-blanca-msp.vercel.app/muestras/cierre-dmarc-en.pdf)

Public case with the method: [P2](https://pp02-dmarc-lab.vercel.app/)

## Price and how to order

US$250 per domain, one-time, up to 8 senders. Wholesale price: you set the price for your client.

- Mutual NDA and subcontractor agreement first. Your client relationship, your contract and your insurance stay with you.
- You give me a named account with MFA in your tools. Credentials only through your password manager, never by chat or email.
- I log every hour against a ticket. You get the timesheet with the invoice.
- Deliverables are written in English or Spanish, with your logo, colors and contact details. My name does not appear.

I work Monday to Friday, 08:00 to 18:00 in Santo Domingo (UTC-4). No 24/7.

First project with me? There is a 10-hour pilot for US$400, and you can estimate a whole month on the main page: [Estimate a month](https://n03-tecnico-marca-blanca-msp.vercel.app/msp-partners/#calculadora)

### Not included

- Talking to your client unless you ask me to
- Active scans or tests without written authorization
- Promising compliance with any law or standard

## Other white-label services

- [White-label Microsoft 365 security review for MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/white-label-microsoft-365-review/)
- [White-label monthly attack surface report for MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/white-label-attack-surface-report/)
- [White-label technician for MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/msp-partners/)

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com)

## Frequently asked questions

### What exactly do I get when I order a white-label DMARC project for one client domain?

A sender inventory built from aggregate reports, SPF and DKIM fixes for each sender, a staged move from p=none to p=reject, and a close-out report with your MSP's logo. The price is US$250 per domain, up to 8 senders.

### Is the US$250 white-label DMARC price per domain or per client?

Per domain. A client with several domains that send mail needs one project per domain.

### Can my MSP resell the DMARC migration to clients at our own price?

Yes. US$250 is a wholesale price: you bill your client whatever you decide, under your brand, and your client never sees my price or my name.

### How do I pay for a white-label DMARC project and who sends the invoice?

You pay with the Creem checkout link on the page. Creem is the merchant of record, so it handles the tax and the invoice for the purchase.

### Do we have to sign anything before you work on a client domain's DMARC?

Yes. A mutual NDA and the white-label subcontractor agreement come first, and your MSP confirms in writing that it manages the domain and what I am allowed to do.

### What counts as a sender in the 'up to 8 senders' limit of the DMARC price?

Each service that sends mail using the domain in the From address: the main mailbox provider, a newsletter tool, a CRM or invoicing system, a web form and so on.

### Which sending services usually turn up when you inventory a small business domain?

Usually the mailbox provider plus a few platforms the client forgot about. The demo close-out lists Microsoft 365, Mailchimp, a CRM invoicing tool and a web form, for a fictitious client.

### Why start a DMARC project at p=none instead of going straight to p=reject?

p=none changes nothing in delivery; it only asks receivers to send reports. That lets me see every service sending as the domain before any policy can block mail.

### What is the rua tag in a DMARC record and whose mailbox should receive the reports?

rua tells receivers where to send daily aggregate reports. In this project they go to your MSP's reporting mailbox, or to mine only if you authorize it.

### Do I need an extra DNS record when DMARC reports go to a domain different from the client's?

Generally yes. When the rua address is on another domain, that receiving domain has to publish a TXT record authorizing it, or many receivers will not send the reports there.

### What does pct=25 mean in a DMARC quarantine policy?

It asks receivers to apply quarantine to roughly a quarter of the messages that fail DMARC. It is a gentle first step before full quarantine and then reject.

### How do you decide when a domain is ready for the next DMARC stage?

The reports have to show that at least 98% of legitimate mail passes DMARC. Until then the domain stays where it is and I keep fixing senders.

### What is DMARC alignment and why can SPF pass while DMARC still fails?

DMARC needs SPF or DKIM to pass for the same domain shown in the From address. A platform can pass SPF for its own bounce domain and still fail DMARC because that domain is not the client's.

### Why is DKIM more reliable than SPF when email gets forwarded?

Forwarding sends the message from a new server, so SPF usually fails. A DKIM signature travels with the message and normally survives if the content is not changed.

### What happens to SPF when a domain has too many include statements?

SPF allows at most 10 DNS lookups. Past that, receivers return a permanent error and SPF stops helping DMARC, so the project leaves the record within 10 lookups.

### How do you cut SPF lookups without dropping a legitimate sender?

Usual options are removing includes for services that no longer send and relying on aligned DKIM for platforms that support it. The choice depends on what the inventory shows.

### Who publishes the DNS records during a white-label DMARC project?

Whoever holds DNS access under our agreement: your team or me. Either way I tell you about every change before it is made.

### What if the client's DNS is managed by someone outside my MSP?

The record still has to be published by whoever holds that access. I prepare each change and warn you first; your MSP decides how to coordinate with that third party.

### What happens if a new sending service appears halfway through the migration?

It goes into the inventory and gets SPF or DKIM set up before the domain moves on. The stage waits until legitimate mail passes again.

### What is in the DMARC close-out report you deliver to my MSP?

The stages with their dates, each authorized sender with how it authenticates (SPF, DKIM or both), and maintenance notes, all with your logo, colors and contact details.

### Can I see a sample DMARC close-out report before ordering?

Yes. The page links a PDF made for a fictitious MSP, Caribe IT Partners (demo), and an invented client, in English and in Spanish.

### Will my client see your name anywhere in the DMARC deliverables?

No. Reports carry your MSP's logo, colors and contact details, and my name does not appear on them.

### Can the DMARC close-out be written in Spanish for a client in Spain or Latin America?

Yes. Deliverables are written in English or Spanish; I am a native Spanish speaker.

### What information does my MSP need to give you to start a DMARC project?

The domain, who hosts its DNS, the Microsoft 365 or Workspace tenant if there is one, the services you know send mail, and your contact for approving changes.

### Will you contact my client's staff to find out which tools send email?

Not without your permission. Questions about unknown senders go to your team, and you decide whether to ask the client.

### How is the work on a fixed-price DMARC project recorded in our PSA?

Each work session is logged against a ticket in your PSA, so you can see what was done even though the price per domain is fixed.

### How long does a domain stay at p=none collecting DMARC reports?

Two to three weeks of reports before the first enforcement step, so that monthly or occasional senders have time to show up.

### What maintenance does a domain need after it reaches DMARC p=reject?

Any new service that sends mail as the domain must be set up with SPF or DKIM before it starts sending, and the DMARC reports should keep being reviewed. The close-out spells this out.

### Does DMARC p=reject stop every phishing email that uses my client's name?

No. It protects the exact domain. Lookalike domains and emails that only fake the display name are not blocked by the client's DMARC record.

### Does a DMARC policy on the main domain also cover its subdomains?

By default subdomains without their own DMARC record follow the main policy, and the sp tag can set a different one for them. The inventory shows whether any subdomain sends mail.

### Should a client's parked domains that never send email get DMARC too?

It is common practice: a domain that never sends can publish p=reject with an SPF record that allows no senders, so nobody can use it for spoofing.

### What is the difference between DMARC aggregate and forensic reports?

Aggregate reports (rua) are daily summaries of who sent mail as the domain and whether it passed. Forensic reports (ruf) are per-message copies that many providers do not send. The project works from aggregate reports.

### Does a white-label DMARC project need access to my client's Microsoft 365 tenant?

Only if Microsoft 365 sends mail for the domain and DKIM has to be turned on there. Access is a named account with MFA, shared through your password manager.

### Is BIMI part of the white-label DMARC project?

No, it is not in the listed scope. BIMI shows a brand logo in some inboxes and needs the domain at an enforcing DMARC policy first, so the project is a prerequisite for it.

### What does a DMARC record actually look like?

It is a TXT record at _dmarc.yourdomain that starts with v=DMARC1 and sets the policy (p=none, quarantine or reject), where reports go (rua) and optional tags such as pct and sp.

### How can my MSP explain to a client why their domain needs p=reject?

Without an enforcing policy, anyone can send mail showing the client's domain as the sender. p=reject asks receiving servers to refuse messages that fail the check.

### What is the first step after the NDA is signed on a DMARC project?

Publishing p=none with the rua address pointing to your reporting mailbox, so the reports start arriving while I gather the inventory with your team.

### Will changing DMARC affect the email my client receives?

No. The client's DMARC record tells other servers how to treat mail that claims to come from the client. Incoming mail is handled by the client's own mail filtering.

### What if a legitimate platform cannot sign DKIM with the client's domain?

Then it needs to pass aligned SPF instead. If it can do neither, I flag it in the inventory before any enforcement step so your MSP can decide what to do with that sender.

### What do you do if the DMARC reports show someone actively spoofing the domain?

I stop and warn your MSP through its urgent channel within one hour during my working hours, keep the evidence untouched and follow your incident plan.

### How do you store my client's DMARC data and when is it deleted?

In an encrypted client folder outside any repository, and it is deleted 30 days after the task is closed.

### Can you send the DMARC close-out straight to my client?

No. The report goes to your MSP and you send it to your client. I don't talk to your clients unless you ask me to.

### Can a DMARC migration be the first project of the 10-hour pilot?

Yes. The pilot (US$400) is meant for a first real project, and a DMARC migration is one of the services it can cover. The NDA is signed before any access.

### What time zone do you work in for coordinating DNS changes?

Santo Domingo, UTC-4 all year, Monday to Friday from 08:00 to 18:00. Changes are planned inside those hours with your team.

### What is the difference between DMARC p=none and having no DMARC record at all?

With p=none you still get reports showing who sends as the domain. With no record there is no policy and no reports, so you cannot see spoofing or misconfigured senders.

### Do MX records change during a DMARC migration?

No. DMARC, SPF and DKIM live in TXT or CNAME records. The MX records that route incoming mail are not part of the project.

### Does a white-label DMARC project include active scans of my client's network?

No. The work uses DNS records and DMARC reports. Active scans or tests are never done without written authorization.

### Does reaching p=reject mean my client's email is compliant with a law?

No. p=reject is a technical control on the domain. I don't promise compliance with any law or standard, and this is not legal advice.

### Where can I see a public case of the DMARC method you use?

The page links P2, a public DMARC lab project that shows the method used for sender inventory and staged policies.

### Can I order DMARC together with a Microsoft 365 review for the same client?

Yes. They are separate products: US$250 per domain for DMARC and US$200 per tenant for the Microsoft 365 review, each with its own page and checkout.
