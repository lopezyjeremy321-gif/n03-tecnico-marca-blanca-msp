---
title: "White-label attack surface report for MSPs | Jeiperd"
description: "Passive monthly attack-surface report for each client, with your logo and a month-to-month diff. US$40 per client a month. Book a 15-min call."
url: "https://n03-tecnico-marca-blanca-msp.vercel.app/white-label-attack-surface-report/"
lang: "en"
updated: "2026-12-04"
---

## What the report covers

- Public certificates from Certificate Transparency logs, which reveal subdomains and expiry dates.
- DNS records.
- Mail protections (SPF, DKIM, DMARC) and browser protections such as HSTS.
- A check against CISA's Known Exploited Vulnerabilities (KEV) catalog.
- A month-to-month diff: new findings and resolved findings, each with severity and next step.

## How it runs

- Only with the end client's written authorization, which you keep.
- Passive review only: no port scans and no active tests.
- You receive the report with your logo every month and send it to your client.
- My name does not appear on it.

## Sample deliverable

Monthly client report made for a fictitious MSP, “Caribe IT Partners (demo)”, and an invented client. This sample also shows DMARC and Microsoft 365 data, which come from the other services:

[Monthly client report (PDF)](https://n03-tecnico-marca-blanca-msp.vercel.app/muestras/informe-mensual-en.pdf)

Public case with the method: [P11](https://pp11-vigia-externo.vercel.app/)

## Price and how to order

US$40 per client per month. Wholesale price: you set the price for your client.

- Mutual NDA and subcontractor agreement first. Your client relationship, your contract and your insurance stay with you.
- You give me a named account with MFA in your tools. Credentials only through your password manager, never by chat or email.
- I log every hour against a ticket. You get the timesheet with the invoice.
- Deliverables are written in English or Spanish, with your logo, colors and contact details. My name does not appear.

I work Monday to Friday, 08:00 to 18:00 in Santo Domingo (UTC-4). No 24/7.

First project with me? There is a 10-hour pilot for US$400, and you can estimate a whole month on the main page: [Estimate a month](https://n03-tecnico-marca-blanca-msp.vercel.app/msp-partners/#calculadora)

### Not included

- Port scans or active tests
- Reviewing domains without the end client's written authorization
- Promising that a client is secure or compliant

## Other white-label services

- [White-label DMARC to p=reject for MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/white-label-dmarc/)
- [White-label Microsoft 365 security review for MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/white-label-microsoft-365-review/)
- [White-label technician for MSPs](https://n03-tecnico-marca-blanca-msp.vercel.app/msp-partners/)

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com)

## Frequently asked questions

### What is a white-label attack surface report for an MSP client?

A monthly report of what a client exposes on the public internet, such as subdomains, certificates, DNS and mail protections, delivered with your MSP's logo so you can send it as your own.

### Is the US$40 surface report charged per client or per domain?

Per client, per month. It is a monthly subscription paid through Creem.

### Can I resell the monthly surface report at a higher price under my brand?

Yes. US$40 is a wholesale price; you choose what to charge your client, and the report carries your logo.

### What does 'passive' mean in a passive attack surface report?

It means I only read information that is already public, like certificate logs, DNS records and the headers a website sends. Nothing is sent to the client's systems to probe them.

### Why do Certificate Transparency logs reveal a client's subdomains?

Public TLS certificates are recorded in open logs, and each one lists the names it covers. Subdomains a client forgot, like a staging site, often show up there.

### Does the surface report warn before a client's TLS certificate expires?

Expiry dates come from public certificates, so an upcoming expiry shows up as a finding. In the demo report, a certificate expiring in 9 days is listed as high severity.

### How does the month-to-month diff in the surface report work?

Each month's findings are compared with the previous month. The report shows which findings are new and which were resolved, so your client sees progress.

### What browser protections does the surface report check on a client's website?

Security headers the site sends, such as HSTS, which tells browsers to use HTTPS only. The demo report flags a new subdomain without HSTS.

### Does the surface report check SPF, DKIM and DMARC every month?

Yes, mail protections are part of the passive review, read from public DNS. Moving a domain to DMARC p=reject is a separate product.

### Why does the report compare findings with the CISA KEV catalog?

KEV lists vulnerabilities known to be exploited in the wild, so a match is a strong reason to act first. It helps your client prioritize instead of reading a long list.

### What is a dangling DNS record and why does the report flag it?

A DNS record that still points to a service that no longer exists. Someone could claim that service and serve content on the client's subdomain. The demo report shows one removed.

### Who needs to authorize the monthly surface report for a client?

The end client, in writing. Your MSP keeps that authorization, and no domain is reviewed without it.

### Why ask for written authorization if the review is only passive?

Because the report is about a specific company and its systems. Written authorization keeps it clear that the review was requested by the owner.

### Can I see a sample of the white-label monthly report?

Yes. The page links a PDF made for a fictitious MSP, Caribe IT Partners (demo), and an invented client. It also includes DMARC and Microsoft 365 data from the other services.

### Why does the sample monthly report show DMARC and Microsoft 365 data?

The sample shows a client that also has DMARC and Microsoft 365 work. Those sections come from the other services; the US$40 product is the passive surface report.

### How is each finding presented in the surface report?

With a severity, the finding in plain words and the next step. Resolved findings stay visible for a month so the client sees what was closed.

### Who sends the monthly surface report to my client?

Your MSP. I deliver it to you with your logo and you send it to your client. I don't contact your clients unless you ask me to.

### Can the monthly surface report be delivered in Spanish?

Yes. Reports are written in English or Spanish, depending on your client.

### Will my client see your name or company on the surface report?

No. It goes out with your MSP's name, logo and contact details only.

### Is a passive surface report the same as a vulnerability scan?

No. A vulnerability scanner sends traffic to the client's systems to test them. This report only reads public information, so it finds less but needs no access and touches nothing.

### What can a passive report not see that an internal assessment would?

Anything not public: internal servers, patch levels behind the firewall, user accounts and endpoint settings. The report says its method so nobody mistakes it for a full assessment.

### Do you need any access to my client's systems for the surface report?

No. It uses only public information, so no account, VPN or agent is needed. What is needed is the client's written authorization.

### Which tool produces the white-label surface report?

The method of P11, a public project for passive external monitoring linked from the page. The output is rebranded with your MSP's logo.

### What does my MSP do when the report lists a high-severity finding?

Your team or your client fixes it, or you hand it to me as hours. The report gives the next step; the next month's diff shows whether it was resolved.

### Can a new subdomain appearing in the report be a problem?

It can be: a staging or test site may be public by mistake and lack protections. The report flags it so you can confirm with your client whether it should be public.

### How do I cancel the monthly surface report for a client?

Through Creem, which manages the subscription. The site terms say monthly plans cancel with 30 days' notice and months already started are not refunded.

### Can I add the surface report for only some of my MSP's clients?

Yes. It is per client, so you subscribe only the clients you want.

### How does the surface report help an MSP justify its monthly fee?

It gives your client a regular written record of what is exposed and what was fixed, under your brand. How you use it in your pricing is up to your MSP.

### Does the surface report include port scans of my client's IP addresses?

No port scans and no active tests. Those are never done without written authorization and are not part of this product.

### What happens if the surface report reveals an active incident?

I warn your MSP through its urgent channel within one hour during my working hours, leave the evidence alone and follow your incident plan.

### Does a clean surface report mean my client is safe from attacks?

No. It documents what was publicly visible at a point in time. It is not a promise of security or compliance.

### Can the surface report go to my client's cyber insurer?

Your MSP can share it if it helps. Answering the insurer's questionnaire with evidence is a separate product, the insurance evidence pack.

### What information do you need to set up the surface report for a new client?

The client's domains, the written authorization your MSP keeps, and your logo, colors and contact for the report.

### What brand details do you need to put my MSP's logo on the report?

An SVG logo, your brand color and your contact details. If your color is too light for text, it is darkened so the report stays readable.

### How do you store the monthly scan history for each client?

In an encrypted client folder outside any repository. Data is deleted 30 days after the task is closed.

### Why should a small business care about its external attack surface?

Attackers start with what is public: forgotten subdomains, expired certificates, weak mail settings. Seeing that list each month helps a small company close easy openings.

### What is the difference between an attack surface report and a DMARC project?

The surface report watches what is public every month. The DMARC project is a one-time migration of one domain to p=reject. They are separate products with separate prices.

### Is the white-label surface report useful for clients without a website?

It still reviews their domain's DNS and mail protections, which matter for any company that sends email. With fewer public services, the report is shorter.

### Does my client have to install anything for the surface report?

No. There is no agent or software to install, because the report only reads public information about the client's domains.

### Does the surface report need to be signed off by my MSP before the client sees it?

Yes, it comes to you first. You decide what to send and when, since the relationship with the client stays with your MSP.

### What should we sign before you start monthly reports for our clients?

The mutual NDA and the white-label subcontractor agreement, and your MSP keeps each end client's written authorization.

### Can I combine the surface report with hours for fixing what it finds?

Yes. Fixes can go in hourly work, a 20-hour block or a retainer; the estimator on the main page shows which fits your monthly volume.

### What does a missing HSTS header mean for a client's website?

Without HSTS, a browser may first try plain HTTP, which leaves room for downgrade attacks on unsafe networks. Adding it tells browsers to use HTTPS only for that site.

### Is US$40 a month enough for a full security assessment of a client?

No, and it is not meant to be one. It is a passive monthly view of what is public. Deeper work, like a Microsoft 365 review, is a separate product.

### Can the surface report cover several domains of the same client?

It is priced per client. If a client has many domains, mention it before subscribing so the scope is clear.

### Can I try the surface report on one client before adding more?

Yes. Since it is per client and monthly, you can start with one and add others later.

### Does the surface report store screenshots or copies of my client's website?

No copies of the site are part of the report. It records findings from public sources such as certificates, DNS and HTTP headers.

### How do you count the hours spent on monthly surface reports?

The report is a fixed monthly price per client. Like all work for your MSP, each session is still noted against a ticket in your PSA.

### Why would an MSP outsource monthly external reports instead of doing them in-house?

Because they are recurring, detailed work that rarely fits a busy week. Outsourcing at a fixed price per client keeps them going while your team handles tickets.

### Can I pause the surface report for a client who stops working with my MSP?

Yes. Cancel that client's subscription in Creem; under the site terms monthly plans end with 30 days' notice. The client's data is deleted 30 days after the task closes.
