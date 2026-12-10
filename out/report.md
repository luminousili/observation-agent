# Where the time goes: automation opportunities in the mail archive

Run 20261210-152542. Read **3,240 files** (3,205 unique messages, 35 duplicate files) in 104 batches. 1,956 cited observations kept, 49 dropped by the citation check.

**25 ranked opportunities, 12.3 hours/month, $1,042/month at $85/hour.**

Formula for every row: messages with dated evidence / months spanned = touches per month; touches x minutes per touch x automatable share / 60 = hours per month; hours x $85 = dollars per month. Minutes and shares are assumptions per work type (table at the end).

| # | Opportunity | Work type | Messages | Touches/mo | h/mo | $/mo | Running $ | Artifact |
|---|---|---|---|---|---|---|---|---|
| 1 | California capacity and market reports | recurring_report | 27 | 4.58 | 1.1 | $94 | $94 | [checklist](artifacts/P02-california-capacity-and-market-reports.md) |
| 2 | Pipeline volume and imbalance reconciliation | data_reconciliation | 110 | 4.01 | 1.0 | $85 | $179 | [template](artifacts/P06-pipeline-volume-and-imbalance-reconciliation.md) |
| 3 | Allocation error and meter correction | data_reconciliation | 95 | 3.96 | 1.0 | $85 | $264 | [template](artifacts/P07-allocation-error-and-meter-correction.md) |
| 4 | Invoice and price verification | data_reconciliation | 96 | 3.6 | 0.9 | $76 | $340 | [checklist](artifacts/P08-invoice-and-price-verification.md) |
| 5 | Congestion and ISO settlement reporting | data_reconciliation | 25 | 3.47 | 0.9 | $76 | $416 | [checklist](artifacts/P23-congestion-and-iso-settlement-reporting.md) |
| 6 | Deal extensions for unallocated meter flow | change_request | 109 | 4.56 | 0.7 | $59 | $475 | [template](artifacts/P04-deal-extensions-for-unallocated-meter-flow.md) |
| 7 | Contract and ticket setup | contract_admin | 92 | 3.54 | 0.7 | $59 | $534 | [template](artifacts/P20-contract-and-ticket-setup.md) |
| 8 | Unaccounted gas write-off approvals | data_reconciliation | 40 | 2.6 | 0.7 | $59 | $593 | [template](artifacts/P05-unaccounted-gas-write-off-approvals.md) |
| 9 | Monthly accounting and P&L review | data_reconciliation | 54 | 2.26 | 0.6 | $51 | $644 | [checklist](artifacts/P22-monthly-accounting-and-p-l-review.md) |
| 10 | Monthly gas nominations | change_request | 77 | 3.49 | 0.5 | $42 | $686 |  |
| 11 | System access requests and credentials | system_access | 71 | 3.06 | 0.5 | $42 | $728 |  |
| 12 | Daily credit report distribution | recurring_report | 25 | 2.12 | 0.5 | $42 | $770 |  |
| 13 | Moving deals between trading books | change_request | 66 | 2.84 | 0.4 | $34 | $804 |  |
| 14 | Daily P&L and position reporting | recurring_report | 44 | 1.66 | 0.4 | $34 | $838 |  |
| 15 | Month-end close and survey collection | recurring_report | 42 | 1.57 | 0.4 | $34 | $872 |  |
| 16 | Meeting and training scheduling | scheduling | 91 | 3.49 | 0.3 | $26 | $898 |  |
| 17 | Deal price and rate change requests | change_request | 52 | 2.02 | 0.3 | $26 | $924 |  |
| 18 | New trading book setup and access | change_request | 47 | 2.04 | 0.3 | $26 | $950 |  |
| 19 | Market and system notice distribution | notice_distribution | 67 | 2.65 | 0.2 | $17 | $967 |  |
| 20 | Expense and HR approvals | approval | 63 | 2.52 | 0.2 | $17 | $984 |  |
| 21 | Counterparty name and data changes | change_request | 29 | 1.07 | 0.2 | $17 | $1,001 |  |
| 22 | Book officialization and position checks | data_reconciliation | 19 | 0.86 | 0.2 | $17 | $1,018 |  |
| 23 | Absence and shift coverage | scheduling | 42 | 1.59 | 0.1 | $8 | $1,026 |  |
| 24 | Pipeline maintenance and meter shut-in notices | notice_distribution | 38 | 1.43 | 0.1 | $8 | $1,034 |  |
| 25 | Daily position and short-long notices | notice_distribution | 23 | 2.17 | 0.1 | $8 | $1,042 |  |

## 1. California capacity and market reports

Analysts publish weekly California capacity reports and daily western energy and power market reports to the desk. Traders and managers receive them by email.

- Automation: Automate report generation and send through a managed distribution list with list-maintenance self-service.
- Estimate: 27 dated messages / 5.9 months = 4.58/month; x 20 min x 0.7 / 60 = 1.1 h/month; x $85 = $94/month
- Seen 2001-09-21 to 2002-03-22 in 7 calendar months; 0 undated messages
- People: michelle.lokay@enron.com (16), jill.chatterton@enron.com (7), brian.redmond@enron.com (1), craig.buehler@enron.com (1), theresa.villeggiante@enron.com (1)
- Stalls: 2 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/56.` (Fri, 21 Sep 2001 13:27:20 -0700 (PDT)): "I have asked Troy Denetsosie to be responsible for compiling and updating a detailed supply, market and infrastructure analysis of Texas."
- `corpus/lokay-m/inbox/10.` (Fri, 26 Oct 2001 07:22:26 -0700 (PDT)): "Transwestern's average deliveries to California were 945 MMBtu/d (87%), with San Juan lateral throughput at 865 MMBtu/d."
- `corpus/lokay-m/inbox/32.` (Fri, 22 Mar 2002 07:22:48 -0800 (PST)): "Transwestern's average deliveries to California were 884 MMBtu/d (81%), with San Juan lateral throughput at 773 MMBtu/d."
- `corpus/lokay-m/inbox/72.` (Tue, 27 Nov 2001 14:51:07 -0800 (PST)): "* EOL Agreements and Agreements with day-to-day terms are not included on this list..."
- `corpus/lokay-m/sent_items/18.` (Fri, 14 Dec 2001 11:37:51 -0800 (PST)): "Transwestern's average deliveries to California were 1122 MMBtu/d (103%), with San Juan lateral throughput at 844 MMBtu/d."
- `corpus/lokay-m/sent_items/30.` (Thu, 24 Jan 2002 07:22:04 -0800 (PST)): "Transwestern's average deliveries to California were 933 MMBtu/d (86%), with San Juan lateral throughput at 864 MMBtu/d."
- `corpus/lokay-m/sent_items/40.` (Fri, 18 Jan 2002 12:02:50 -0800 (PST)): "Transwestern's average deliveries to California were 854 MMBtu/d (78%), with San Juan lateral throughput at 844 MMBtu/d."
- `corpus/lokay-m/sent_items/46.` (Fri, 11 Jan 2002 09:02:07 -0800 (PST)): "Sorry, the effective date for this new report is 01/07-01/11."
- ... 20 more in out/data.json and on the dashboard

## 2. Pipeline volume and imbalance reconciliation

Schedulers reconcile monthly volumes, imbalances and nominations with pipelines and counterparties. They investigate flow versus nomination differences and settle imbalances.

- Automation: Load pipeline statements automatically and flag variances against nominations and deals for review.
- Estimate: 109 dated messages / 27.2 months = 4.01/month; x 30 min x 0.5 / 60 = 1.0 h/month; x $85 = $85/month
- Seen 1999-12-14 to 2002-03-20 in 27 calendar months; 1 undated messages
- People: michelle.lokay@enron.com (11), aimee.lannou@enron.com (9), mary.poorman@enron.com (7), kimberly.vaughn@enron.com (7), bill.williams@enron.com (6)
- Stalls: 56 quotes show waiting, chasing or rework; 24 reply gaps in these threads, median 15.5 h, 9 over 48 h

Evidence:

- `corpus/farmer-d/logistics/14.` (Fri, 30 Nov 2001 05:18:13 -0800 (PST)): "However, there is only 1,195,754 MMBTU on report 006 in Unify (for contracts 96018371, 96014189, and 96019236)."
- `corpus/farmer-d/logistics/21.` (Thu, 8 Nov 2001 15:19:34 -0800 (PST)): "Because the payback was done for October 2001, we can't do it in POPS so we will have to make manual entries to clear the imbalance from the books"
- `corpus/farmer-d/logistics/43.` (Tue, 16 Oct 2001 15:30:34 -0700 (PDT)): "I am missing the following meters:"
- `corpus/farmer-d/logistics/45.` (Mon, 15 Oct 2001 12:26:49 -0700 (PDT)): "Lobo wants to pay this gas back on Wednesday."
- `corpus/farmer-d/logistics/46.` (Mon, 15 Oct 2001 11:48:54 -0700 (PDT)): "Please respond to this email if you all agree with this date."
- `corpus/farmer-d/logistics/60.` (Wed, 12 Sep 2001 07:15:14 -0700 (PDT)): "I need another deal ticket."
- `corpus/farmer-d/logistics/62.` (Mon, 10 Sep 2001 11:08:59 -0700 (PDT)): "This is the e-mail that we sent to you on the 27th of August."
- `corpus/farmer-d/logistics/78.` (Tue, 14 Aug 2001 11:18:43 -0700 (PDT)): "Did your information conflict with Jill's--she shows 30,000 for that day"
- ... 105 more in out/data.json and on the dashboard

## 3. Allocation error and meter correction

Schedulers fix feedback and bridgeback errors and correct meter allocations on deals. They also zero volumes and adjust meter assignments.

- Automation: Surface allocation errors in a single queue with suggested corrections that can be applied in one step.
- Estimate: 95 dated messages / 24.0 months = 3.96/month; x 30 min x 0.5 / 60 = 1.0 h/month; x $85 = $85/month
- Seen 1999-12-14 to 2001-12-14 in 22 calendar months; 0 undated messages
- People: charlotte.hawkins@enron.com (7), jackie.young@enron.com (7), mary.poorman@enron.com (6), mark.mccoy@enron.com (5), aimee.lannou@enron.com (5)
- Stalls: 56 quotes show waiting, chasing or rework; 28 reply gaps in these threads, median 19.6 h, 10 over 48 h

Evidence:

- `corpus/farmer-d/logistics/1.` (Fri, 14 Dec 2001 08:11:23 -0800 (PST)): "Here is a list of the 66 physical deals that were zeroed out from December 15 onwards las night."
- `corpus/farmer-d/logistics/4.` (Thu, 13 Dec 2001 15:10:30 -0800 (PST)): "Let's not assume what impact this will have. Even though it is better to zero out deals we(VM) wouldn't want to go in and zero out 2000 deals."
- `corpus/farmer-d/logistics/5.` (Thu, 13 Dec 2001 14:29:25 -0800 (PST)): "If a deal is killed it poses a problem for us in Unify if there are any paths associated with the deal; therefore, we request the deals be zeroed out."
- `corpus/farmer-d/logistics/6.` (Thu, 13 Dec 2001 14:22:01 -0800 (PST)): "I talked to Matt, we'll zero these deals out as opposed to killing them."
- `corpus/farmer-d/logistics/18.` (Tue, 20 Nov 2001 13:16:41 -0800 (PST)): "I am down to the last few error messages on the EPGT Quick Response and also looking into the external pool for WH034 in Unify."
- `corpus/farmer-d/logistics/39.` (Tue, 23 Oct 2001 08:00:20 -0700 (PDT)): "As you may recall, this meter needs to be set up for May 2001 just as it was for April 2001."
- `corpus/farmer-d/logistics/59.` (Fri, 14 Sep 2001 11:19:31 -0700 (PDT)): "Have you had a chance to look at this yet?"
- `corpus/farmer-d/logistics/63.` (Fri, 7 Sep 2001 14:41:12 -0700 (PDT)): "This deal expired 12/31/00, and the late pathing has caused a bridgeback error for January and February 2001."
- ... 90 more in out/data.json and on the dashboard

## 4. Invoice and price verification

Settlements verify prices and volumes on invoices against deal tickets and correct them in the deal system. Disputes with counterparties are resolved.

- Automation: Automatically compare invoice lines to deal tickets and flag price or volume mismatches.
- Estimate: 96 dated messages / 26.7 months = 3.6/month; x 30 min x 0.5 / 60 = 0.9 h/month; x $85 = $76/month
- Seen 1999-12-14 to 2002-03-05 in 24 calendar months; 0 undated messages
- People: darron.giron@enron.com (26), megan.parker@enron.com (9), katherine.herrera@enron.com (7), julie.meyers@enron.com (5), bill.williams@enron.com (5)
- Stalls: 75 quotes show waiting, chasing or rework; 14 reply gaps in these threads, median 38.5 h, 7 over 48 h

Evidence:

- `corpus/farmer-d/logistics/28.` (Wed, 31 Oct 2001 12:50:34 -0800 (PST)): "As I mentioned to you yesterday, it still looks like the volumes for gas delivered to TX GLO do not have Linda Robert's origination fee deducted."
- `corpus/farmer-d/logistics/29.` (Wed, 31 Oct 2001 11:51:29 -0800 (PST)): "I received an invoice from Four Square Gas Company today for May 2001 gas that was never paid."
- `corpus/farmer-d/logistics/41.` (Thu, 18 Oct 2001 14:49:47 -0700 (PDT)): "Currently, the August invoices have not been paid."
- `corpus/farmer-d/logistics/67.` (Tue, 4 Sep 2001 12:13:24 -0700 (PDT)): "ENA was invoiced by Coral Energy for two deals on Tejas for June 2001 that I do not see in the system."
- `corpus/farmer-d/logistics/72.` (Tue, 21 Aug 2001 06:42:09 -0700 (PDT)): "We are not able to find out July deal for TGLO in the system."
- `corpus/farmer-d/logistics/74.` (Fri, 17 Aug 2001 12:54:45 -0700 (PDT)): "For June, I need a couple of things changed in Sitara:"
- `corpus/farmer-d/logistics/74.` (Fri, 17 Aug 2001 12:54:45 -0700 (PDT)): "Please notify me when these changes have been made. Thanks!"
- `corpus/farmer-d/logistics/91.` (Fri, 27 Jul 2001 06:47:06 -0700 (PDT)): "For deal 551414, we have tiered pricing for days 13-16. The first 20,000 at $8.71"
- ... 94 more in out/data.json and on the dashboard

## 5. Congestion and ISO settlement reporting

Staff reconcile and report congestion revenue and ancillary settlements with the ISO.

- Automation: Automatic ingestion of ISO settlement data into reports.
- Estimate: 25 dated messages / 7.2 months = 3.47/month; x 30 min x 0.5 / 60 = 0.9 h/month; x $85 = $76/month
- Seen 2001-07-02 to 2002-02-06 in 7 calendar months; 0 undated messages
- People: bill.williams@enron.com (24), crcommunications@caiso.com (1)
- Stalls: 10 quotes show waiting, chasing or rework; 1 reply gaps in these threads, median 0.8 h, 0 over 48 h

Evidence:

- `corpus/williams-w3/inbox/3.` (Wed, 6 Feb 2002 21:03:56 -0800 (PST)): "The attached document contains the CERS January Settlement figures:"
- `corpus/williams-w3/sent_items/17.` (Fri, 18 Jan 2002 19:30:42 -0800 (PST)): "SPS HAS MANAGED TO OVER SCHEDULE BY 100MW PER HOUR ON PEAK HOURS SUNDAY 1/20 AT PV THEIR EDDY/PV SWAP WITH EPE."
- `corpus/williams-w3/sent_items/89.` (Thu, 15 Nov 2001 03:44:22 -0800 (PST)): "You should find probably another $60,000 maybe $70,000 at the bottom of the sheet."
- `corpus/williams-w3/sent_items/96.` (Tue, 13 Nov 2001 19:35:19 -0800 (PST)): "Please use the inc sheet or CAPS to settle in the morning."
- `corpus/williams-w3/sent_items/117.` (Mon, 5 Nov 2001 15:48:45 -0800 (PST)): "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- `corpus/williams-w3/sent_items/159.` (Mon, 22 Oct 2001 10:52:45 -0700 (PDT)): "We got awarded cong for hours ending 5,6,7,8,and 23 on the 21st the volumes were 50,100,100,75,and 50 respectively."
- `corpus/williams-w3/sent_items/159.` (Mon, 22 Oct 2001 10:52:45 -0700 (PDT)): "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- `corpus/williams-w3/sent_items/169.` (Thu, 18 Oct 2001 12:41:54 -0700 (PDT)): "I am concerned that our bids to relieve congestion were awarded but that the respective dollar value for those bids was incorrect."
- ... 19 more in out/data.json and on the dashboard

## 6. Deal extensions for unallocated meter flow

Schedulers and settlements ask deal owners to extend expired or missing deals so metered flow can be allocated. These requests clear allocation exceptions and unassigned volumes.

- Automation: Auto-detect meter flow without a valid deal and propose or create extended deal tickets for approval.
- Estimate: 109 dated messages / 23.9 months = 4.56/month; x 15 min x 0.6 / 60 = 0.7 h/month; x $85 = $59/month
- Seen 1999-12-15 to 2001-12-11 in 21 calendar months; 0 undated messages
- People: jackie.young@enron.com (23), aimee.lannou@enron.com (21), mary.poorman@enron.com (14), michael.olsen@enron.com (10), stella.morris@enron.com (6)
- Stalls: 59 quotes show waiting, chasing or rework; 30 reply gaps in these threads, median 18.9 h, 8 over 48 h

Evidence:

- `corpus/farmer-d/logistics/12.` (Tue, 11 Dec 2001 06:07:33 -0800 (PST)): "Have the two of you been able to get the deal in for the sale of the Centana storage to AEP?"
- `corpus/farmer-d/logistics/95.` (Fri, 20 Jul 2001 06:39:52 -0700 (PDT)): "I have not heard back from Mike Olsen on this. Can you extend this deal for me?"
- `corpus/farmer-d/logistics/112.` (Wed, 20 Jun 2001 13:46:49 -0700 (PDT)): "Has contract expired? Unable to get deal to come across to Unify"
- `corpus/farmer-d/logistics/114.` (Fri, 15 Jun 2001 09:04:56 -0700 (PDT)): "Deal 70120 has been extended through May 31, 2001."
- `corpus/farmer-d/logistics/117.` (Thu, 14 Jun 2001 09:43:37 -0700 (PDT)): "I did a search and found no deals for May for this counterparty."
- `corpus/farmer-d/logistics/121.` (Wed, 30 May 2001 16:35:00 -0700 (PDT)): "I rolled 740208, 740209,740210 and 740235 into June."
- `corpus/farmer-d/logistics/137.` (Mon, 21 May 2001 08:01:59 -0700 (PDT)): "We had flow of 76 for the month of April but no deal came across in Sitarra."
- `corpus/farmer-d/logistics/145.` (Tue, 8 May 2001 06:29:32 -0700 (PDT)): "I need deal ticket 745546 extended on both ends."
- ... 102 more in out/data.json and on the dashboard

## 7. Contract and ticket setup

Contract administrators create spot deal tickets, transport usage tickets, meter contracts and accounting arrangements, and route contract amendments for signature.

- Automation: Template-driven ticket creation and e-signature routing.
- Estimate: 92 dated messages / 26.0 months = 3.54/month; x 30 min x 0.4 / 60 = 0.7 h/month; x $85 = $59/month
- Seen 1999-12-22 to 2002-02-20 in 23 calendar months; 0 undated messages
- People: michelle.lokay@enron.com (9), bill.williams@enron.com (9), mary.poorman@enron.com (7), aimee.lannou@enron.com (5), jackie.young@enron.com (4)
- Stalls: 28 quotes show waiting, chasing or rework; 25 reply gaps in these threads, median 19.3 h, 8 over 48 h

Evidence:

- `corpus/farmer-d/logistics/11.` (Tue, 11 Dec 2001 06:09:08 -0800 (PST)): "As soon as someone from global counterparties gets here I am going to have them activate the old contracts so that Mike can finish pathing."
- `corpus/farmer-d/logistics/14.` (Fri, 30 Nov 2001 05:18:13 -0800 (PST)): "I need a deal entered into Sitra and pathed for the sale of the Centana Storage to AEP."
- `corpus/farmer-d/logistics/154.` (Fri, 27 Apr 2001 13:45:39 -0700 (PDT)): "Per Butch Cheatham's request, I am sending you the following documents:"
- `corpus/farmer-d/logistics/155.` (Fri, 27 Apr 2001 11:28:11 -0700 (PDT)): "We want to keep these transport contracts with ENA."
- `corpus/farmer-d/logistics/157.` (Fri, 27 Apr 2001 07:55:32 -0700 (PDT)): "I have created the following tickets to account for the physical and economic impact of the ENA Texas PLE00004 agreement"
- `corpus/farmer-d/logistics/165.` (Tue, 24 Apr 2001 08:54:42 -0700 (PDT)): "Please add a deal in March for 17, 18, & 19th for 5,000 a day at HSC GD -.03"
- `corpus/farmer-d/logistics/191.` (Thu, 5 Apr 2001 17:06:00 -0700 (PDT)): "Tom and I spoke with Clem about the most correct way to reflect the physical and determined that a Transport Usage ticket needed to be put into place"
- `corpus/farmer-d/logistics/199.` (Fri, 30 Mar 2001 19:12:00 -0800 (PST)): "Please add a spot sale for Feb 21 at $5.16 for 5K."
- ... 94 more in out/data.json and on the dashboard

## 8. Unaccounted gas write-off approvals

Schedulers request approval to write off unaccounted-for or unallocated gas volumes and reconcile remaining meter variances. Managers approve and the volumes are reallocated.

- Automation: Create a write-off workflow that lists unresolved volumes, routes approval and posts the adjustment automatically.
- Estimate: 40 dated messages / 15.4 months = 2.6/month; x 30 min x 0.5 / 60 = 0.7 h/month; x $85 = $59/month
- Seen 1999-12-16 to 2001-03-28 in 13 calendar months; 0 undated messages
- People: clem.cernosek@enron.com (20), stella.morris@enron.com (2), aimee.lannou@enron.com (2), rita.wynne@enron.com (2), becky.pitre@enron.com (2)
- Stalls: 9 quotes show waiting, chasing or rework; 7 reply gaps in these threads, median 20.6 h, 2 over 48 h

Evidence:

- `corpus/farmer-d/logistics/203.` (Wed, 28 Mar 2001 22:05:00 -0800 (PST)): "I put a file in your folder. Hope it helps with the UA4."
- `corpus/farmer-d/logistics/595.` (Thu, 16 Dec 1999 10:04:00 -0800 (PST)): "Daren - I need your help in resolving this issue."
- `corpus/farmer-d/logistics/669.` (Tue, 11 Jan 2000 01:36:00 -0800 (PST)): "We are currently working to clear some UA4 issues for 1998. I am looking"
- `corpus/farmer-d/logistics/670.` (Tue, 11 Jan 2000 04:54:00 -0800 (PST)): "The above meter is non-allocatable and was off system, actuals at meter #8693."
- `corpus/farmer-d/logistics/910.` (Wed, 15 Mar 2000 11:50:00 -0800 (PST)): "work as a team, on production months where the UA4 number per our accounting systems is considerably larger in comparison to"
- `corpus/farmer-d/logistics/917.` (Mon, 20 Mar 2000 01:00:00 -0800 (PST)): "As of Thursday night's P &L calc., unaccounted for March 2000 on Texas was a little over 400,000 mmbtus."
- `corpus/farmer-d/logistics/1009.` (Mon, 3 Apr 2000 10:10:00 -0700 (PDT)): "The above mentioned meter is on stranger's for the entire month of Jan."
- `corpus/farmer-d/logistics/1133.` (Tue, 23 May 2000 02:36:00 -0700 (PDT)): "I entered these cuts in the estimate column in MOPS for both Oasis/HPL &"
- ... 32 more in out/data.json and on the dashboard

## 9. Monthly accounting and P&L review

Accounting and analysts review monthly prior-month adjustments, ledger entries and variances and send curve validations.

- Automation: Automated variance reports highlighting changes for review.
- Estimate: 54 dated messages / 23.9 months = 2.26/month; x 30 min x 0.5 / 60 = 0.6 h/month; x $85 = $51/month
- Seen 2000-02-07 to 2002-02-04 in 18 calendar months; 0 undated messages
- People: darron.giron@enron.com (26), bill.williams@enron.com (9), lisa.cousino@enron.com (5), richard.tomaski@enron.com (3), david.baumbach@enron.com (2)
- Stalls: 26 quotes show waiting, chasing or rework; 4 reply gaps in these threads, median 2.5 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/757.` (Mon, 7 Feb 2000 00:34:00 -0800 (PST)): "I will review January Industrial activity {alloc., links/buybacks, ect.} by"
- `corpus/farmer-d/logistics/825.` (Tue, 22 Feb 2000 06:53:00 -0800 (PST)): "please forward a copy of your RC report to me as soon as possible so that I can work with Brian Heinrich"
- `corpus/farmer-d/logistics/836.` (Thu, 24 Feb 2000 05:13:00 -0800 (PST)): "Please check your January 2000 RC report and make sure you were properly charged for"
- `corpus/farmer-d/logistics/863.` (Wed, 1 Mar 2000 11:08:00 -0800 (PST)): "Please review the attached files for January and February to ensure that the proper RC was and"
- `corpus/farmer-d/logistics/864.` (Wed, 1 Mar 2000 11:25:00 -0800 (PST)): "If you receive a charge in error on your RC report, please let me know immediately"
- `corpus/farmer-d/logistics/868.` (Thu, 2 Mar 2000 09:41:00 -0800 (PST)): "a list of Sitara deals that had volume variances or where one side (purchase/sale) did not get accrued for the FEB 2000 accrual"
- `corpus/farmer-d/logistics/877.` (Fri, 3 Mar 2000 09:05:00 -0800 (PST)): "We are required to clear intercompany variances by the end of the month, so it would help if you could research this"
- `corpus/farmer-d/logistics/1017.` (Wed, 5 Apr 2000 08:53:00 -0700 (PDT)): "Attached are your preliminary March ledgers. Please review and have any"
- ... 49 more in out/data.json and on the dashboard

## 10. Monthly gas nominations

Customers, producers and plants send monthly or daily nomination volumes and revisions. Schedulers enter them in the system and submit to pipelines.

- Automation: Accept nominations through a structured form or email parser that loads them into the nomination system.
- Estimate: 76 dated messages / 21.8 months = 3.49/month; x 15 min x 0.6 / 60 = 0.5 h/month; x $85 = $42/month
- Seen 1999-12-15 to 2001-10-10 in 19 calendar months; 1 undated messages
- People: susan.trevino@enron.com (9), ami.chokshi@enron.com (9), michael.mitcham@enron.com (7), lee.papayoti@enron.com (7), rickya@calpine.com (6)
- Stalls: 14 quotes show waiting, chasing or rework; 10 reply gaps in these threads, median 16.6 h, 3 over 48 h

Evidence:

- `corpus/farmer-d/logistics/52.` (Wed, 3 Oct 2001 11:28:49 -0700 (PDT)): "I have the following outstanding issue with TXU:"
- `corpus/farmer-d/logistics/53.` (Wed, 3 Oct 2001 10:48:04 -0700 (PDT)): "A path is needed on Delivery 17054701 for 19087mmbtus with the Receipt point 175054701."
- `corpus/farmer-d/logistics/131.` (Wed, 23 May 2001 14:17:07 -0700 (PDT)): "Could we please make the appropriate nomination change and also let me know how we plan to price the buyback."
- `corpus/farmer-d/logistics/144.` (Tue, 8 May 2001 11:50:38 -0700 (PDT)): "Equistar will be bringing the Syngas plant back up effective May 10."
- `corpus/farmer-d/logistics/146.` (Mon, 7 May 2001 14:03:06 -0700 (PDT)): "For scheduling purposes, we will show a receipt from HPL (transportation"
- `corpus/farmer-d/logistics/152.` (Mon, 30 Apr 2001 12:28:14 -0700 (PDT)): "Can you give me deal numbers so I can confirm it."
- `corpus/farmer-d/logistics/170.` (Thu, 19 Apr 2001 12:30:51 -0700 (PDT)): "We need to update our forward position and our nomination by 4,000/day to stay in balance to entitlements."
- `corpus/farmer-d/logistics/586.` (Wed, 15 Dec 1999 00:40:00 -0800 (PST)): "As we discussed, this change was missed but was discussed with you"
- ... 73 more in out/data.json and on the dashboard

## 11. System access requests and credentials

Employees and managers request system access, accounts and password resets, routed for approval to IT or security.

- Automation: Self-service access portal with automated approval routing and password reset.
- Estimate: 71 dated messages / 23.2 months = 3.06/month; x 20 min x 0.5 / 60 = 0.5 h/month; x $85 = $42/month
- Seen 2000-03-03 to 2002-02-06 in 18 calendar months; 0 undated messages
- People: bill.williams@enron.com (22), darron.giron@enron.com (13), david.steiner@enron.com (3), arsystem@mailman.enron.com (2), david.oxley@enron.com (2)
- Stalls: 20 quotes show waiting, chasing or rework; 6 reply gaps in these threads, median 0.8 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/20.` (Mon, 12 Nov 2001 09:43:23 -0800 (PST)): "Please ask your schedulers to e-mail me which pipelines still maintain the ability to do Nominations via a dial up connection to their EBB"
- `corpus/farmer-d/logistics/66.` (Thu, 6 Sep 2001 12:42:06 -0700 (PDT)): "Your order (see below) has been assigned to Garza-TraderDeployments Tommy."
- `corpus/farmer-d/logistics/65.` (Fri, 7 Sep 2001 07:56:50 -0700 (PDT)): "Can you provide me with the following information so I can start imaging your pc:"
- `corpus/farmer-d/logistics/87.` (Tue, 31 Jul 2001 05:56:31 -0700 (PDT)): "You have received this email because you are listed as a data approver. Please click"
- `corpus/farmer-d/logistics/202.` (Thu, 29 Mar 2001 17:18:00 -0800 (PST)): "Oasis will be doing away with the temporary passwords for their on-line nom & confirm system effective 4/1/01"
- `corpus/farmer-d/logistics/870.` (Fri, 3 Mar 2000 00:54:00 -0800 (PST)): "Please give her access to a recorded line."
- `corpus/farmer-d/logistics/1339.` (Wed, 16 Aug 2000 03:08:00 -0700 (PDT)): "Request Type: New Hire-Employee"
- `corpus/farmer-d/logistics/1361.` (Wed, 23 Aug 2000 11:34:00 -0700 (PDT)): "Additional Information for Security Resource Request DJFR-4NGPA6 has been provided by Security."
- ... 65 more in out/data.json and on the dashboard

## 12. Daily credit report distribution

The credit group sends the daily counterparty credit report to traders and managers. Recipients forward it to others as needed.

- Automation: Schedule the report to be generated and emailed automatically to a maintained distribution list.
- Estimate: 25 dated messages / 11.8 months = 2.12/month; x 20 min x 0.7 / 60 = 0.5 h/month; x $85 = $42/month
- Seen 2001-02-05 to 2002-02-01 in 6 calendar months; 0 undated messages
- People: darron.giron@enron.com (22), bill.williams@enron.com (2), elena.chilkina@enron.com (1)
- Stalls: 2 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/giron-d/inbox/35.` (Fri, 1 Feb 2002 09:35:48 -0800 (PST)): "we will need Risk and Credit Aggregation to pull the same Post IDs in order to have counterparties $ exposure to reconcile."
- `corpus/giron-d/sent/11.` (Wed, 9 May 2001 06:37:00 -0700 (PDT)): "From: Veronica Espinoza/ENRON@enronXgate on 05/08/2001 06:10 PM"
- `corpus/giron-d/sent/24.` (Wed, 2 May 2001 02:41:00 -0700 (PDT)): "Forwarded by Darron C Giron/HOU/ECT on 05/02/2001"
- `corpus/giron-d/sent/28.` (Tue, 1 May 2001 03:53:00 -0700 (PDT)): "Forwarded by Darron C Giron/HOU/ECT on 05/01/2001"
- `corpus/giron-d/sent/31.` (Mon, 30 Apr 2001 04:35:00 -0700 (PDT)): "Forwarded by Darron C Giron/HOU/ECT on 04/30/2001"
- `corpus/giron-d/sent/33.` (Mon, 30 Apr 2001 01:37:00 -0700 (PDT)): "Forwarded by Darron C Giron/HOU/ECT on 04/30/2001"
- `corpus/giron-d/sent/39.` (Thu, 26 Apr 2001 04:03:00 -0700 (PDT)): "Forwarded by Darron C Giron/HOU/ECT on 04/26/2001"
- `corpus/giron-d/sent/41.` (Wed, 25 Apr 2001 02:55:00 -0700 (PDT)): "Forwarded by Darron C Giron/HOU/ECT on 04/25/2001"
- ... 17 more in out/data.json and on the dashboard

## 13. Moving deals between trading books

Credit, settlements and traders ask book administrators to move, flip or rebook deals between books, including bankruptcy books and settlement books. Counterparty-driven rebooking is tracked until done.

- Automation: Provide a request form with bulk book-move tooling and an automatic status tracker for rebooking requests.
- Estimate: 66 dated messages / 23.2 months = 2.84/month; x 15 min x 0.6 / 60 = 0.4 h/month; x $85 = $34/month
- Seen 2000-02-24 to 2002-01-31 in 15 calendar months; 0 undated messages
- People: darron.giron@enron.com (35), m..love@enron.com (8), stacey.richardson@enron.com (6), bill.williams@enron.com (5), scott.palmer@enron.com (3)
- Stalls: 16 quotes show waiting, chasing or rework; 8 reply gaps in these threads, median 9.6 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/2.` (Fri, 14 Dec 2001 07:59:41 -0800 (PST)): "Here are some more deals to move into the bankruptcy books."
- `corpus/farmer-d/logistics/3.` (Fri, 14 Dec 2001 07:41:29 -0800 (PST)): "More deals that will be moved to the Bankruptcy book in TAGG and zeroed out 12/01 forward in Sitara."
- `corpus/farmer-d/logistics/175.` (Tue, 17 Apr 2001 08:19:44 -0700 (PDT)): "Please confirm that it is the Crude Swap and rebook as necessary."
- `corpus/farmer-d/logistics/840.` (Thu, 24 Feb 2000 07:10:00 -0800 (PST)): "The CES transactions that are current on this pipe should be"
- `corpus/farmer-d/logistics/977.` (Tue, 28 Mar 2000 03:15:00 -0800 (PST)): "This transaction has not been scheduled correctly."
- `corpus/giron-d/inbox/39.` (Thu, 31 Jan 2002 08:16:32 -0800 (PST)): "Attached is the list of counterparties we need moved today."
- `corpus/giron-d/inbox/42.` (Thu, 31 Jan 2002 06:51:39 -0800 (PST)): "can you tell me why EH6453.2 is not on the list? We are moving EH6453.5, in the comments it says it is an unwind of leg 2."
- `corpus/giron-d/inbox/42.` (Thu, 31 Jan 2002 06:51:39 -0800 (PST)): "Attached are some additional phy gas deals that need to be moved over to the bankruptcy books."
- ... 63 more in out/data.json and on the dashboard

## 14. Daily P&L and position reporting

Analysts produce and distribute daily and monthly P&L, position and top sheet reports to managers and traders. Managers review and sign off.

- Automation: Automate report production from the trading system and route sign-off electronically.
- Estimate: 44 dated messages / 26.5 months = 1.66/month; x 20 min x 0.7 / 60 = 0.4 h/month; x $85 = $34/month
- Seen 2000-01-05 to 2002-03-22 in 21 calendar months; 0 undated messages
- People: darron.giron@enron.com (21), bill.williams@enron.com (5), scott.palmer@enron.com (2), m..love@enron.com (2), robert.superty@enron.com (1)
- Stalls: 7 quotes show waiting, chasing or rework; 6 reply gaps in these threads, median 0.8 h, 2 over 48 h

Evidence:

- `corpus/farmer-d/logistics/8.` (Wed, 12 Dec 2001 08:55:59 -0800 (PST)): "here is the information you requested on where we were as of December 11th."
- `corpus/farmer-d/logistics/35.` (Tue, 30 Oct 2001 08:16:37 -0800 (PST)): "Attached are the Texas Monthly Budget vs. Actual Comparison Reports for June, July, & August 2001."
- `corpus/farmer-d/logistics/650.` (Wed, 5 Jan 2000 03:08:00 -0800 (PST)): "PLEASE MAKE SURE THAT YOU FORWARD THIS ON TO WHOM EVER NEEDS IT."
- `corpus/farmer-d/logistics/852.` (Mon, 28 Feb 2000 06:36:00 -0800 (PST)): "I need you to update this for March. This will need to be"
- `corpus/farmer-d/logistics/956.` (Fri, 24 Mar 2000 02:54:00 -0800 (PST)): "Final February budget numbers attached."
- `corpus/farmer-d/logistics/1162.` (Wed, 31 May 2000 08:25:00 -0700 (PDT)): "The first report reflects buys/sells by HPL across all pipes for the entire month of May."
- `corpus/farmer-d/logistics/1226.` (Wed, 21 Jun 2000 06:43:00 -0700 (PDT)): "this report is used during bidweek to check positions on a particular pipe"
- `corpus/farmer-d/logistics/3221.` (Tue, 20 Nov 2001 17:48:09 -0800 (PST)): "Please pull your own meters out of this and confirm back to me by close of business Thursday."
- ... 45 more in out/data.json and on the dashboard

## 15. Month-end close and survey collection

Managers collect monthly hours, activity driver and budget surveys from staff and distribute close schedules.

- Automation: Online survey with automatic reminders and consolidated results.
- Estimate: 42 dated messages / 26.7 months = 1.57/month; x 20 min x 0.7 / 60 = 0.4 h/month; x $85 = $34/month
- Seen 1999-12-15 to 2002-03-08 in 19 calendar months; 0 undated messages
- People: shari.mao@enron.com (9), michelle.lokay@enron.com (5), diane.cook@enron.com (4), darron.giron@enron.com (4), james.scribner@enron.com (3)
- Stalls: 7 quotes show waiting, chasing or rework; 4 reply gaps in these threads, median 132.4 h, 3 over 48 h

Evidence:

- `corpus/farmer-d/logistics/55.` (Tue, 25 Sep 2001 06:40:48 -0700 (PDT)): "After discussions with Bryce, Rita and myself, attached is the revised schedule."
- `corpus/farmer-d/logistics/68.` (Wed, 29 Aug 2001 11:48:25 -0700 (PDT)): "As noted in the table, after Friday, August 31st at 6PM there can be no changes"
- `corpus/farmer-d/logistics/84.` (Tue, 7 Aug 2001 11:13:38 -0700 (PDT)): "Will you please let know which commercial team you supported and the percentage"
- `corpus/farmer-d/logistics/589.` (Wed, 15 Dec 1999 01:28:00 -0800 (PST)): "The following is the close schedule for this coming month (year-end.)"
- `corpus/farmer-d/logistics/700.` (Wed, 19 Jan 2000 09:52:00 -0800 (PST)): "I need each of you to review the 2000 Plan allocations as I submitted them earlier today, and provide an accurate allocation of your RC for 1/00."
- `corpus/farmer-d/logistics/829.` (Wed, 23 Feb 2000 03:15:00 -0800 (PST)): "please provide me with your monthly calendars showing your vital business days, close, bid-week, etc."
- `corpus/farmer-d/logistics/856.` (Tue, 29 Feb 2000 05:52:00 -0800 (PST)): "Please fill out the attached activity driver survey"
- `corpus/farmer-d/logistics/862.` (Wed, 1 Mar 2000 10:54:00 -0800 (PST)): "Please review the attached January Allocation %'s and update accordingly for"
- ... 34 more in out/data.json and on the dashboard

## 16. Meeting and training scheduling

Assistants and staff schedule and reschedule meetings, training sessions and events, and book rooms.

- Automation: Use shared calendar scheduling with automatic invitations and registration tracking.
- Estimate: 91 dated messages / 26.1 months = 3.49/month; x 10 min x 0.5 / 60 = 0.3 h/month; x $85 = $26/month
- Seen 2000-01-19 to 2002-03-25 in 22 calendar months; 0 undated messages
- People: bill.williams@enron.com (19), darron.giron@enron.com (15), michelle.lokay@enron.com (7), heather.choate@enron.com (5), yvette.connevey@enron.com (3)
- Stalls: 17 quotes show waiting, chasing or rework; 15 reply gaps in these threads, median 44.5 h, 7 over 48 h

Evidence:

- `corpus/farmer-d/logistics/80.` (Mon, 13 Aug 2001 11:50:52 -0700 (PDT)): "I will be sending both our customers and employees a confirmation of this weekend's itinerary, today."
- `corpus/farmer-d/logistics/104.` (Wed, 27 Jun 2001 14:08:49 -0700 (PDT)): "We have still have open slots for the following desks:"
- `corpus/farmer-d/logistics/699.` (Wed, 19 Jan 2000 09:09:00 -0800 (PST)): "Please plan to attend a meeting Tuesday the 25th from 4 - 5 pm reviewing the"
- `corpus/farmer-d/logistics/705.` (Fri, 21 Jan 2000 03:45:00 -0800 (PST)): "I will contact everyone for a time to reschedule next week."
- `corpus/farmer-d/logistics/788.` (Mon, 14 Feb 2000 02:59:00 -0800 (PST)): "we had to reschedule our second meeting that was scheduled for Wednesday 2/16 to Tuesday 2/22 in room 3013."
- `corpus/farmer-d/logistics/824.` (Tue, 22 Feb 2000 05:42:00 -0800 (PST)): "I would like for these sessions to be separate, only because my group is"
- `corpus/farmer-d/logistics/841.` (Thu, 24 Feb 2000 08:00:00 -0800 (PST)): "The date and time of the Baxter/Whalley meeting has been changed, please mark"
- `corpus/farmer-d/logistics/1104.` (Thu, 11 May 2000 04:25:00 -0700 (PDT)): "Please confirm to me ASAP (by end of day, TODAY) that you will be available."
- ... 84 more in out/data.json and on the dashboard

## 17. Deal price and rate change requests

Traders ask for rate, price and attribute changes on deals in the deal system.

- Automation: Standard change request form with automatic application.
- Estimate: 52 dated messages / 25.8 months = 2.02/month; x 15 min x 0.6 / 60 = 0.3 h/month; x $85 = $26/month
- Seen 2000-01-25 to 2002-03-20 in 22 calendar months; 0 undated messages
- People: darron.giron@enron.com (10), bill.williams@enron.com (9), katherine.herrera@enron.com (3), sherlyn.schumack@enron.com (2), buddy.majorwitz@enron.com (2)
- Stalls: 30 quotes show waiting, chasing or rework; 8 reply gaps in these threads, median 6.0 h, 2 over 48 h

Evidence:

- `corpus/farmer-d/logistics/15.` (Tue, 27 Nov 2001 10:54:24 -0800 (PST)): "I need to get some payments finaled by 3pm tomorrow."
- `corpus/farmer-d/logistics/16.` (Tue, 27 Nov 2001 10:20:53 -0800 (PST)): "Have you had a chance to look at this yet?"
- `corpus/farmer-d/logistics/22.` (Thu, 8 Nov 2001 12:02:46 -0800 (PST)): "Can you back date deals 83347 and 83905 to start 6/1/99 through 12/31/99 for the Black Marlin meter."
- `corpus/farmer-d/logistics/31.` (Wed, 31 Oct 2001 09:07:13 -0800 (PST)): "but this deal was subsequently killed (no reason found)."
- `corpus/farmer-d/logistics/33.` (Tue, 30 Oct 2001 14:25:11 -0800 (PST)): "but this deal was subsequently killed (no reason found)."
- `corpus/farmer-d/logistics/73.` (Fri, 17 Aug 2001 13:21:48 -0700 (PDT)): "The volume of 50,000 for deal 819594 was a mistake."
- `corpus/farmer-d/logistics/73.` (Fri, 17 Aug 2001 13:21:48 -0700 (PDT)): "Please notify me when these changes have been made."
- `corpus/farmer-d/logistics/113.` (Tue, 19 Jun 2001 13:30:29 -0700 (PDT)): "I needed the demand charge for April entered on supply deal 229758."
- ... 46 more in out/data.json and on the dashboard

## 18. New trading book setup and access

Traders ask book administrators to create trading books and counterparty setups and grant access. Administrators assign traders to books.

- Automation: Single request form that creates books, mappings and access with approval routing.
- Estimate: 47 dated messages / 23.0 months = 2.04/month; x 15 min x 0.6 / 60 = 0.3 h/month; x $85 = $26/month
- Seen 2000-03-07 to 2002-02-06 in 16 calendar months; 0 undated messages
- People: darron.giron@enron.com (30), m..love@enron.com (5), kam.keiser@enron.com (5), david.baumbach@enron.com (2), bob.hall@enron.com (1)
- Stalls: 4 quotes show waiting, chasing or rework; 4 reply gaps in these threads, median 0.9 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/187.` (Tue, 10 Apr 2001 10:08:48 -0700 (PDT)): "Request for New/maintenance of counterparties. Once Web page is developed, procedures will"
- `corpus/farmer-d/logistics/883.` (Tue, 7 Mar 2000 02:14:00 -0800 (PST)): "Would you have an objection to mapping the East Texas Gas System to the Carthage curve as opposed to the Texoma curve?"
- `corpus/farmer-d/logistics/1110.` (Mon, 15 May 2000 04:01:00 -0700 (PDT)): "Please re-map HPL Zone 4 from A/S East Beaumont to A/S East Beaumont Offer."
- `corpus/giron-d/inbox/10.` (Wed, 6 Feb 2002 07:40:55 -0800 (PST)): "I currently granted access to each of you for access to everything."
- `corpus/giron-d/inbox/43.` (Thu, 31 Jan 2002 06:42:48 -0800 (PST)): "Here is a list of Canadian products that were traded out of our office. I think this is all of them. Please fill out the book and trader name."
- `corpus/giron-d/inbox/60.` (Mon, 28 Jan 2002 13:24:40 -0800 (PST)): "Per Grigsby, all ten traders have signed on and the products are fixed."
- `corpus/giron-d/inbox/63.` (Mon, 28 Jan 2002 11:31:29 -0800 (PST)): "Can you confirm with your desk heads that the list of names we have is correct, and then update the product mappings by tomorrow afternoon?"
- `corpus/giron-d/inbox/70.` (Mon, 28 Jan 2002 06:23:17 -0800 (PST)): "The following books have been created in Netco database today (Canadian P/B/I). Users access have been granted also."
- ... 39 more in out/data.json and on the dashboard

## 19. Market and system notice distribution

Staff relay ISO, market, pipeline and system outage notices to traders and desks.

- Automation: Subscribe a group list to source notices and auto-forward by category.
- Estimate: 66 dated messages / 24.9 months = 2.65/month; x 5 min x 0.8 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-01-11 to 2002-02-07 in 16 calendar months; 1 undated messages
- People: bill.williams@enron.com (26), crcommunications@caiso.com (8), michelle.lokay@enron.com (3), marketopshourahead@caiso.com (3), brandee.jackson@enron.com (2)
- Stalls: 7 quotes show waiting, chasing or rework; 7 reply gaps in these threads, median 10.7 h, 2 over 48 h

Evidence:

- `corpus/farmer-d/logistics/25.` (Fri, 2 Nov 2001 13:06:41 -0800 (PST)): "Purpose: Scheduled @ 2 week interval on 1st and the 3rd Friday of each month."
- `corpus/farmer-d/logistics/26.` (Fri, 2 Nov 2001 12:46:22 -0800 (PST)): "Purpose: Scheduled @ 2 week interval on 1st and the 3rd Friday of each month."
- `corpus/farmer-d/logistics/49.` (Thu, 11 Oct 2001 15:40:11 -0700 (PDT)): "Can you please go through and prioritize the list by pipeline name and send that back to me"
- `corpus/farmer-d/logistics/76.` (Wed, 15 Aug 2001 09:29:32 -0700 (PDT)): "We will be bringing the server down at 6pm. Please make every effort to have your work done by that time."
- `corpus/farmer-d/logistics/674.` (Tue, 11 Jan 2000 14:15:00 -0800 (PST)): "In order to prepare for the upcoming Sitara Release to production scheduled"
- `corpus/farmer-d/logistics/943.` (Wed, 22 Mar 2000 05:06:00 -0800 (PST)): "The Methanol Plant went down about 5 a.m. today."
- `corpus/farmer-d/logistics/1171.` (Sun, 4 Jun 2000 09:26:00 -0700 (PDT)): "Pleas check meters: 6780, 71, 68 for weekend scheduling changes."
- `corpus/farmer-d/logistics/1513.` (Mon, 13 Nov 2000 09:31:00 -0800 (PST)): "The name of the SCADA server has been changed from ECTHOU_SCADA1 to"
- ... 59 more in out/data.json and on the dashboard

## 20. Expense and HR approvals

Managers approve expense reports, vacation requests and performance review reviewers, and HR collects review forms and paperwork.

- Automation: Route approvals electronically with status reminders.
- Estimate: 63 dated messages / 25.0 months = 2.52/month; x 10 min x 0.4 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-01-06 to 2002-02-05 in 20 calendar months; 0 undated messages
- People: darron.giron@enron.com (15), bill.williams@enron.com (13), enron_update@concureworkplace.com (7), brenda.herod@enron.com (4), michelle.lokay@enron.com (3)
- Stalls: 16 quotes show waiting, chasing or rework; 2 reply gaps in these threads, median 0.6 h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/37.` (Wed, 24 Oct 2001 11:49:30 -0700 (PDT)): "This is now the new policy. Please email justification to me when hiring replacements."
- `corpus/farmer-d/logistics/57.` (Wed, 19 Sep 2001 16:00:14 -0700 (PDT)): "The following expense report is ready for approval:"
- `corpus/farmer-d/logistics/656.` (Thu, 6 Jan 2000 02:21:00 -0800 (PST)): "Please notify me if you have any outstanding items that should be expensed. All invoices (mobile, pager, etc.) and travel arrangements"
- `corpus/farmer-d/logistics/689.` (Mon, 17 Jan 2000 06:17:00 -0800 (PST)): "I received a call from Shannon last Wednesday (1/12), requesting what our"
- `corpus/farmer-d/logistics/892.` (Wed, 8 Mar 2000 03:06:00 -0800 (PST)): "Please review as soon as you have time and get back to me with any questions or concerns you may have."
- `corpus/farmer-d/logistics/966.` (Mon, 27 Mar 2000 01:45:00 -0800 (PST)): "Please read the attached and provide Shelley the requested information if you"
- `corpus/farmer-d/logistics/1102.` (Thu, 11 May 2000 01:55:00 -0700 (PDT)): "How do you get your hands around this?? Are there reports which can help?"
- `corpus/farmer-d/logistics/1143.` (Wed, 24 May 2000 11:18:00 -0700 (PDT)): "Please submit your June Vacation to me ASAP."
- ... 56 more in out/data.json and on the dashboard

## 21. Counterparty name and data changes

Staff correct counterparty names and identifiers on deals and notify users of changes.

- Automation: Mass-update counterparty data across systems with automatic notice.
- Estimate: 29 dated messages / 27.1 months = 1.07/month; x 15 min x 0.6 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 1999-12-14 to 2002-03-19 in 17 calendar months; 0 undated messages
- People: darron.giron@enron.com (6), bill.williams@enron.com (4), marilyn.colbert@enron.com (2), mary.poorman@enron.com (2), michelle.lokay@enron.com (2)
- Stalls: 9 quotes show waiting, chasing or rework; 3 reply gaps in these threads, median 2.0 h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/15.` (Tue, 27 Nov 2001 10:54:24 -0800 (PST)): "Can you change the counterparty name on deal 93836 to Black Marlin Pipeline Company Inc.?"
- `corpus/farmer-d/logistics/40.` (Fri, 19 Oct 2001 14:42:26 -0700 (PDT)): "For TXU Gas Distribution, this is a unconsolidated division of TXU Gas Company and all deals booked under TXU Gas Distribution should be confirmed as TXU Gas Company."
- `corpus/farmer-d/logistics/132.` (Tue, 22 May 2001 14:34:54 -0700 (PDT)): "Deal 709296 should be on ASTRA Power LLC, we have it on ADTRA Resources, Inc."
- `corpus/farmer-d/logistics/584.` (Tue, 14 Dec 1999 06:36:00 -0800 (PST)): "If you do not agree or have a problem with the DnB number change please"
- `corpus/farmer-d/logistics/855.` (Tue, 29 Feb 2000 01:00:00 -0800 (PST)): "This is the final list for February 2000 for counterparty name changes and"
- `corpus/farmer-d/logistics/869.` (Fri, 3 Mar 2000 00:02:00 -0800 (PST)): "Jackie is still having difficulty identifying all the wellhead purchase."
- `corpus/farmer-d/logistics/900.` (Mon, 13 Mar 2000 03:04:00 -0800 (PST)): "This is the initial merger/name change notice for March 2000."
- `corpus/farmer-d/logistics/942.` (Wed, 22 Mar 2000 02:33:00 -0800 (PST)): "Someone needs to either correct the deal"
- ... 21 more in out/data.json and on the dashboard

## 22. Book officialization and position checks

Administrators check nightly that books are officialized and positions reload correctly, listing books for credit.

- Automation: Automated nightly checks with exception alerts.
- Estimate: 19 dated messages / 22.0 months = 0.86/month; x 30 min x 0.5 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-01-04 to 2001-11-05 in 9 calendar months; 0 undated messages
- People: darron.giron@enron.com (16), kenneth.seaman@enron.com (2), bill.williams@enron.com (1)
- Stalls: 7 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/642.` (Tue, 4 Jan 2000 01:59:00 -0800 (PST)): "meter 1373 has several deals set up and 6 of them are ranked 10. These will not allocate properly as you know."
- `corpus/farmer-d/logistics/758.` (Mon, 7 Feb 2000 00:46:00 -0800 (PST)): "I am currently going over the February setup in UNIFY to locate current and"
- `corpus/giron-d/sent/266.` (Fri, 2 Feb 2001 02:51:00 -0800 (PST)): "Please look over the following and call Dawn with any books that need to be deleted from their system."
- `corpus/giron-d/sent/293.` (Thu, 25 Jan 2001 08:58:00 -0800 (PST)): "Can you provide for your desk all Org Region Codes used on your desk"
- `corpus/giron-d/sent/309.` (Mon, 22 Jan 2001 01:53:00 -0800 (PST)): "It necessary for you to calc and officialize one last time"
- `corpus/giron-d/sent/401.` (Mon, 11 Dec 2000 03:00:00 -0800 (PST)): "if a book is no longer used, please officialize it the first day it is no longer used, so credit will pick up 0"
- `corpus/giron-d/sent/466.` (Wed, 22 Nov 2000 01:24:00 -0800 (PST)): "For Basis, add -BAS to the end of the book name."
- `corpus/giron-d/sent/502.` (Mon, 13 Nov 2000 05:46:00 -0800 (PST)): "I appologize for the tardiness of this list. I was out of the office last"
- ... 12 more in out/data.json and on the dashboard

## 23. Absence and shift coverage

Staff arrange desk coverage during vacation, holidays and weekends, and track on-call schedules and handoffs.

- Automation: Shared coverage calendar with automatic handoff notices.
- Estimate: 42 dated messages / 26.4 months = 1.59/month; x 10 min x 0.5 / 60 = 0.1 h/month; x $85 = $8/month
- Seen 2000-01-10 to 2002-03-25 in 20 calendar months; 0 undated messages
- People: bill.williams@enron.com (11), mary.poorman@enron.com (5), robert.lloyd@enron.com (5), carlos.rodriguez@enron.com (4), robert.cotten@enron.com (2)
- Stalls: 2 quotes show waiting, chasing or rework; 19 reply gaps in these threads, median 19.8 h, 7 over 48 h

Evidence:

- `corpus/farmer-d/logistics/142.` (Wed, 9 May 2001 13:18:48 -0700 (PDT)): "Tom Acton will be my back up 713-571-3256, pager 713-707-3527"
- `corpus/farmer-d/logistics/210.` (Mon, 26 Mar 2001 11:33:00 -0800 (PST)): "Friday 3/23 - Received a page from Silver in Gas Control at 8:00 pm regarding the Gulf Plains Plant."
- `corpus/farmer-d/logistics/229.` (Mon, 12 Mar 2001 11:43:00 -0800 (PST)): "Please find attached the On-Call Notes for the weekend of 3/10 & 11/01."
- `corpus/farmer-d/logistics/227.` (Wed, 14 Mar 2001 12:09:00 -0800 (PST)): "I will be out of the office from 3/15 thru 3/25 on vacation."
- `corpus/farmer-d/logistics/665.` (Mon, 10 Jan 2000 05:03:00 -0800 (PST)): "please forward all correspondence to me directly in the future."
- `corpus/farmer-d/logistics/776.` (Wed, 9 Feb 2000 03:01:00 -0800 (PST)): "Please call George Grant in my absence at ext. 36224."
- `corpus/farmer-d/logistics/849.` (Mon, 28 Feb 2000 04:08:00 -0800 (PST)): "In an attempt to continue cross training on our desk, Jackie and Susan will"
- `corpus/farmer-d/logistics/899.` (Sat, 11 Mar 2000 04:19:00 -0800 (PST)): "Should Daren or Julie get back w/you, while I'm on vacation, please get back w/Anita Luong"
- ... 35 more in out/data.json and on the dashboard

## 24. Pipeline maintenance and meter shut-in notices

Schedulers relay planned maintenance, outages and meter shut-ins and nomination cuts to commercial and operations teams.

- Automation: Template notices and push alerts from the pipeline outage feed to affected contacts.
- Estimate: 38 dated messages / 26.6 months = 1.43/month; x 5 min x 0.8 / 60 = 0.1 h/month; x $85 = $8/month
- Seen 1999-12-27 to 2002-03-15 in 19 calendar months; 0 undated messages
- People: gary.hanks@enron.com (12), mark.mccoy@enron.com (5), bill.williams@enron.com (4), mary.poorman@enron.com (3), juliann.kemp@enron.com (2)
- Stalls: 6 quotes show waiting, chasing or rework; 3 reply gaps in these threads, median 23.4 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/149.` (Fri, 4 May 2001 13:28:55 -0700 (PDT)): "Looks like the outage scheduled is postponed."
- `corpus/farmer-d/logistics/150.` (Tue, 1 May 2001 09:23:27 -0700 (PDT)): "What would you like to do with the two day outage on May 8th and 9th. Meter 6722 will be shutdown for two days."
- `corpus/farmer-d/logistics/171.` (Thu, 19 Apr 2001 10:57:47 -0700 (PDT)): "I need help on this one. I spoke to Gary shortly after he sent this e-mail the other day."
- `corpus/farmer-d/logistics/200.` (Thu, 29 Mar 2001 18:44:00 -0800 (PST)): "Kinder Morgan will be injecting 30.0/day into Bammel storage during April."
- `corpus/farmer-d/logistics/613.` (Mon, 27 Dec 1999 00:04:00 -0800 (PST)): "These supply volumes are based on the Supply Deals in the Unify system. If there are variances operationally, then the Sitara Supply Deals should be lowered appropriately."
- `corpus/farmer-d/logistics/635.` (Thu, 30 Dec 1999 00:44:00 -0800 (PST)): "The 12,200 that was being delivered into Transco off of the 216 for TXU was cut a/o pipeline capacity constraints."
- `corpus/farmer-d/logistics/671.` (Tue, 11 Jan 2000 08:14:00 -0800 (PST)): "meter 986240 El Campon/Shanghai Common Point was shut in due to a leak on a 6" lateral off of"
- `corpus/farmer-d/logistics/761.` (Mon, 7 Feb 2000 06:14:00 -0800 (PST)): "The following meters were shut-in for approximately 12 Hours beginning"
- ... 31 more in out/data.json and on the dashboard

## 25. Daily position and short-long notices

Pipelines and desks send long, short and shortfall position notices that are relayed to traders. Lending and short position scheduling follows.

- Automation: Parse the notices and broadcast alerts to traders automatically, with scheduling suggestions.
- Estimate: 23 dated messages / 10.6 months = 2.17/month; x 5 min x 0.8 / 60 = 0.1 h/month; x $85 = $8/month
- Seen 2001-01-19 to 2001-12-09 in 7 calendar months; 0 undated messages
- People: bill.williams@enron.com (21), darron.giron@enron.com (1), albert.meyers@enron.com (1)
- Stalls: 3 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/giron-d/sent/312.` (Fri, 19 Jan 2001 06:32:00 -0800 (PST)): "Make sure your group is looking out for this."
- `corpus/williams-w3/inbox/133.` (Sun, 9 Dec 2001 21:52:27 -0800 (PST)): "I cut IID to a 100mw from a 120mw which integrated to a 115mw"
- `corpus/williams-w3/sent_items/168.` (Thu, 18 Oct 2001 16:18:46 -0700 (PDT)): "ST-WBOM is long at PV parking with PNM for HE 2 through HE 5, 20 mws each hour--for Friday and Saturday."
- `corpus/williams-w3/sent_items/148.` (Thu, 25 Oct 2001 17:38:04 -0700 (PDT)): "Please sell this energy in the off-peak (on-peak will go to fill our W-BOM short)."
- `corpus/williams-w3/sent_items/171.` (Wed, 17 Oct 2001 10:38:21 -0700 (PDT)): "We are short 3 pieces tomorrow at $27.20, $28.00, and a piece at the ST-CALI index."
- `corpus/williams-w3/sent_items/175.` (Mon, 15 Oct 2001 09:55:55 -0700 (PDT)): "We are short 2 pieces of BOM at SP-15 7-22."
- `corpus/williams-w3/sent_items/183.` (Wed, 10 Oct 2001 13:28:11 -0700 (PDT)): "Please Buy to fill this short at the MidC, for the STNW book."
- `corpus/williams-w3/sent_items/198.` (Wed, 3 Oct 2001 10:44:23 -0700 (PDT)): "We are long at MIDC for Tuesday, 10/02/01. HE 7-22 at 25mw, #797763.1. This is due to parking by the NW Cash desk."
- ... 16 more in out/data.json and on the dashboard

## Processes seen but not ranked


## Assumptions (minutes per touch, automatable share)

| Work type | Minutes | Share | Basis |
|---|---|---|---|
| change_request | 15 | 0.6 | Read the request, change the system of record, confirm back. |
| data_reconciliation | 30 | 0.5 | Find the mismatch across two sources, fix it, tell the other side. |
| recurring_report | 20 | 0.7 | Pull numbers, format, send the same report again. |
| approval | 10 | 0.4 | Route, wait, chase a sign-off; judgment stays human. |
| scheduling | 10 | 0.5 | Find a time, book, notify. |
| contract_admin | 30 | 0.4 | Draft or amend paperwork, track versions and signatures. |
| system_access | 20 | 0.5 | Request or fix access, passwords, system errors. |
| follow_up | 10 | 0.8 | Chase an answer that has not come. |
| notice_distribution | 5 | 0.8 | Forward or broadcast the same notice to a list. |
