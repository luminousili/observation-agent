# Where the time goes: automation opportunities in the mail archive

Run 20261210-154525. Read **3,240 files** (3,205 unique messages, 35 duplicate files) in 104 batches. 1,957 cited observations kept, 52 dropped by the citation check.

**27 ranked opportunities, 14.5 hours/month, $1,230/month at $85/hour.**

Formula for every row: messages with dated evidence / months spanned = touches per month; touches x minutes per touch x automatable share / 60 = hours per month; hours x $85 = dollars per month. Minutes and shares are assumptions per work type (table at the end).

| # | Opportunity | Work type | Messages | Touches/mo | h/mo | $/mo | Running $ | Artifact |
|---|---|---|---|---|---|---|---|---|
| 1 | Daily credit report distribution | recurring_report | 46 | 15.33 | 3.6 | $306 | $306 | [sop](artifacts/P01-daily-credit-report-distribution.md) |
| 2 | Moving deals to bankruptcy books | change_request | 22 | 14.67 | 2.2 | $187 | $493 | [template](artifacts/P03-moving-deals-to-bankruptcy-books.md) |
| 3 | Congestion revenue reporting and reconciliation | data_reconciliation | 20 | 4.76 | 1.2 | $102 | $595 | [template](artifacts/P09-congestion-revenue-reporting-and-reconciliation.md) |
| 4 | Meter flow without deal investigation | data_reconciliation | 55 | 2.44 | 0.6 | $51 | $646 | [template](artifacts/P05-meter-flow-without-deal-investigation.md) |
| 5 | Weekly California capacity reporting | recurring_report | 13 | 2.71 | 0.6 | $51 | $697 | [sop](artifacts/P06-weekly-california-capacity-reporting.md) |
| 6 | Deal corrections in Sitara | change_request | 72 | 3.03 | 0.5 | $42 | $739 |  |
| 7 | Expired deal extensions for metered flow | change_request | 66 | 3.44 | 0.5 | $42 | $781 |  |
| 8 | Monthly volume reconciliation with pipelines | data_reconciliation | 57 | 2.11 | 0.5 | $42 | $823 |  |
| 9 | Deal pricing and invoice verification | data_reconciliation | 43 | 2.02 | 0.5 | $42 | $865 |  |
| 10 | Credit and risk book officialization | recurring_report | 13 | 2.06 | 0.5 | $42 | $907 |  |
| 11 | Trading book and system access setup | system_access | 59 | 2.54 | 0.4 | $34 | $941 |  |
| 12 | Daily gas nomination submissions | change_request | 58 | 2.81 | 0.4 | $34 | $975 |  |
| 13 | Moving deals between books | change_request | 31 | 1.81 | 0.3 | $26 | $1,001 |  |
| 14 | Unallocated gas write-off approvals | approval | 24 | 5.0 | 0.3 | $26 | $1,027 |  |
| 15 | Monthly hours and activity surveys | recurring_report | 21 | 1.22 | 0.3 | $26 | $1,053 |  |
| 16 | Meeting and training scheduling | scheduling | 74 | 2.85 | 0.2 | $17 | $1,070 |  |
| 17 | System and market outage notices | notice_distribution | 71 | 2.67 | 0.2 | $17 | $1,087 |  |
| 18 | Performance review and HR administration | follow_up | 38 | 1.65 | 0.2 | $17 | $1,104 |  |
| 19 | Contract amendments and terminations | contract_admin | 29 | 1.18 | 0.2 | $17 | $1,121 |  |
| 20 | Deal setup requests for new flow | change_request | 28 | 1.21 | 0.2 | $17 | $1,138 |  |
| 21 | Market and energy report distribution | recurring_report | 20 | 0.76 | 0.2 | $17 | $1,155 |  |
| 22 | Monthly natural gas P&L reporting | recurring_report | 15 | 0.81 | 0.2 | $17 | $1,172 |  |
| 23 | Unaccounted gas investigation | data_reconciliation | 14 | 0.62 | 0.2 | $17 | $1,189 |  |
| 24 | Bridgeback and feedback error correction | data_reconciliation | 13 | 0.63 | 0.2 | $17 | $1,206 |  |
| 25 | Staff coverage and shift scheduling | scheduling | 31 | 1.14 | 0.1 | $8 | $1,214 |  |
| 26 | Monthly counterparty position and volume reports | recurring_report | 9 | 0.36 | 0.1 | $8 | $1,222 |  |
| 27 | Prior month adjustment review | follow_up | 7 | 0.88 | 0.1 | $8 | $1,230 |  |

## 1. Daily credit report distribution

Credit staff send the daily counterparty credit report to trading desks and books. Recipients are traders and book administrators.

- Automation: Schedule the credit report to generate and email automatically to a managed distribution list.
- Estimate: 46 dated messages / 3.0 months = 15.33/month; x 20 min x 0.7 / 60 = 3.6 h/month; x $85 = $306/month
- Seen 2001-02-05 to 2001-05-09 in 4 calendar months; 0 undated messages
- People: darron.giron@enron.com (46)
- Stalls: 2 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/giron-d/sent/10.` (Wed, 9 May 2001 06:37:00 -0700 (PDT)): "Credit Report--5/9/01"
- `corpus/giron-d/sent/11.` (Wed, 9 May 2001 06:37:00 -0700 (PDT)): "Credit Report--5/8/01"
- `corpus/giron-d/sent/16.` (Fri, 4 May 2001 03:17:00 -0700 (PDT)): "Credit Report--5/4/01"
- `corpus/giron-d/sent/19.` (Fri, 4 May 2001 01:22:00 -0700 (PDT)): "Credit Report--5/3/01"
- `corpus/giron-d/sent/24.` (Wed, 2 May 2001 02:41:00 -0700 (PDT)): "Subject: Credit Report--5/2/01"
- `corpus/giron-d/sent/31.` (Mon, 30 Apr 2001 04:35:00 -0700 (PDT)): "Subject: Credit Report--4/30/01"
- `corpus/giron-d/sent/67.` (Mon, 16 Apr 2001 02:27:00 -0700 (PDT)): "Subject: Credit Report--4/13/01"
- `corpus/giron-d/sent/70.` (Thu, 12 Apr 2001 03:02:00 -0700 (PDT)): "Subject: Credit Report--4/12/01"
- ... 38 more in out/data.json and on the dashboard

## 2. Moving deals to bankruptcy books

Traders and credit staff ask for deals with terminated or bankrupt counterparties to be moved into bankruptcy books. Back-office staff move the deals and confirm.

- Automation: Script bulk deal moves from a counterparty list with automatic confirmation of completion.
- Estimate: 22 dated messages / 1.5 months = 14.67/month; x 15 min x 0.6 / 60 = 2.2 h/month; x $85 = $187/month
- Seen 2001-12-14 to 2002-01-31 in 2 calendar months; 0 undated messages
- People: m..love@enron.com (6), stacey.richardson@enron.com (6), scott.palmer@enron.com (3), cyndie.balfour-flanagan@enron.com (2), cecilia.cheung@enron.com (2)
- Stalls: 5 quotes show waiting, chasing or rework; 8 reply gaps in these threads, median 10.1 h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/3.` (Fri, 14 Dec 2001 07:41:29 -0800 (PST)): "More deals that will be moved to the Bankruptcy book in TAGG and zeroed out 12/01 forward in Sitara."
- `corpus/farmer-d/logistics/3.` (Fri, 14 Dec 2001 07:41:29 -0800 (PST)): "Here are more deals that need to be moved into the bankruptcy books as a result of our contracts auto-terminating."
- `corpus/farmer-d/logistics/2.` (Fri, 14 Dec 2001 07:59:41 -0800 (PST)): "Here are some more deals to move into the bankruptcy books. I will be out of the office tomorrow"
- `corpus/giron-d/inbox/42.` (Thu, 31 Jan 2002 06:51:39 -0800 (PST)): "can you tell me why EH6453.2 is not on the list? We are moving EH6453.5, in the comments it says it is an unwind of leg 2."
- `corpus/giron-d/inbox/42.` (Thu, 31 Jan 2002 06:51:39 -0800 (PST)): "Attached are some additional phy gas deals that need to be moved over to the bankruptcy books."
- `corpus/giron-d/inbox/46.` (Wed, 30 Jan 2002 14:30:52 -0800 (PST)): "Attached are some additional phy gas deals that need to be moved over to the bankruptcy books."
- `corpus/giron-d/inbox/55.` (Tue, 29 Jan 2002 07:08:27 -0800 (PST)): "Here are a few more stragglers to move into the bankruptcy books:"
- `corpus/giron-d/inbox/57.` (Mon, 28 Jan 2002 15:12:58 -0800 (PST)): "Here are a few more stragglers to move into the bankruptcy books:"
- ... 16 more in out/data.json and on the dashboard

## 3. Congestion revenue reporting and reconciliation

Staff report daily congestion revenue and reconcile settlements with the ISO. Desks receive allocations and variance explanations.

- Automation: Load ISO settlement data automatically and produce reconciliation and allocation reports.
- Estimate: 20 dated messages / 4.2 months = 4.76/month; x 30 min x 0.5 / 60 = 1.2 h/month; x $85 = $102/month
- Seen 2001-07-10 to 2001-11-15 in 5 calendar months; 0 undated messages
- People: bill.williams@enron.com (20)
- Stalls: 7 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/williams-w3/sent_items/89.` (Thu, 15 Nov 2001 03:44:22 -0800 (PST)): "You can find HE 10 through 18 at the bottom of the November Service Sheet."
- `corpus/williams-w3/sent_items/90.` (Thu, 15 Nov 2001 03:27:50 -0800 (PST)): "We also received congestion revenue for HE 10 through HE 18."
- `corpus/williams-w3/sent_items/94.` (Tue, 13 Nov 2001 20:04:22 -0800 (PST)): "We have recieved significant amounts of congestion revenue on real-time for 11/13."
- `corpus/williams-w3/sent_items/96.` (Tue, 13 Nov 2001 19:35:19 -0800 (PST)): "Please use the inc sheet or CAPS to settle in the morning."
- `corpus/williams-w3/sent_items/117.` (Mon, 5 Nov 2001 15:48:45 -0800 (PST)): "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- `corpus/williams-w3/sent_items/159.` (Mon, 22 Oct 2001 10:52:45 -0700 (PDT)): "We got awarded cong for hours ending 5,6,7,8,and 23 on the 21st the volumes were 50,100,100,75,and 50 respectively."
- `corpus/williams-w3/sent_items/169.` (Thu, 18 Oct 2001 12:41:54 -0700 (PDT)): "I am concerned that our bids to relieve congestion were awarded but that the respective dollar value for those bids was incorrect."
- `corpus/williams-w3/sent_items/194.` (Mon, 8 Oct 2001 14:02:43 -0700 (PDT)): "We had two wheels that were not in the inc sheet but were awarded by the CAISO and are in finals in CAPS."
- ... 12 more in out/data.json and on the dashboard

## 4. Meter flow without deal investigation

Logistics analysts research flow with no deal, nomination or contract and set up missing deals or tickets. They ask schedulers and traders to identify the right deal.

- Automation: Produce a daily exception report matching meter flow to deals and nominations with suggested owners.
- Estimate: 55 dated messages / 22.5 months = 2.44/month; x 30 min x 0.5 / 60 = 0.6 h/month; x $85 = $51/month
- Seen 1999-12-16 to 2001-10-31 in 19 calendar months; 0 undated messages
- People: aimee.lannou@enron.com (19), jackie.young@enron.com (8), michael.olsen@enron.com (5), stella.morris@enron.com (4), mary.poorman@enron.com (4)
- Stalls: 36 quotes show waiting, chasing or rework; 10 reply gaps in these threads, median 21.9 h, 4 over 48 h

Evidence:

- `corpus/farmer-d/logistics/31.` (Wed, 31 Oct 2001 09:07:13 -0800 (PST)): "Please set up a valid deal for March 2000 just like either one of these deals whereby HPL is buying gas from ENA on Tejas"
- `corpus/farmer-d/logistics/72.` (Tue, 21 Aug 2001 06:42:09 -0700 (PDT)): "We are not able to find out July deal for TGLO in the system."
- `corpus/farmer-d/logistics/137.` (Mon, 21 May 2001 08:01:59 -0700 (PDT)): "We had flow of 76 for the month of April but no deal came across in Sitarra."
- `corpus/farmer-d/logistics/143.` (Tue, 8 May 2001 14:38:39 -0700 (PDT)): "the meter statement is showing some gas was pulled on days April 04 & 07 that was not priced or pathed."
- `corpus/farmer-d/logistics/183.` (Wed, 11 Apr 2001 08:31:23 -0700 (PDT)): "I understand that there were no tickets entered into Sitara to cover that flow, so I have captured the transaction"
- `corpus/farmer-d/logistics/188.` (Tue, 10 Apr 2001 09:33:11 -0700 (PDT)): "I added meter 987195 to the above deal for August 1999 to clean up a strangers gas issue for Clem."
- `corpus/farmer-d/logistics/209.` (Mon, 26 Mar 2001 12:49:00 -0800 (PST)): "No record here and I was here at that time. He may have done it with Janet."
- `corpus/farmer-d/logistics/215.` (Wed, 21 Mar 2001 17:18:00 -0800 (PST)): "This meter has recorded flow for the following days with no deal."
- ... 49 more in out/data.json and on the dashboard

## 5. Weekly California capacity reporting

Analysts compile and send the weekly California capacity and basis report to the desk.

- Automation: Generate the report automatically from source data and email on a schedule.
- Estimate: 13 dated messages / 4.8 months = 2.71/month; x 20 min x 0.7 / 60 = 0.6 h/month; x $85 = $51/month
- Seen 2001-10-26 to 2002-03-22 in 5 calendar months; 0 undated messages
- People: michelle.lokay@enron.com (13)
- Stalls: 1 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/lokay-m/inbox/10.` (Fri, 26 Oct 2001 07:22:26 -0700 (PDT)): "Transwestern's average deliveries to California were 945 MMBtu/d (87%), with San Juan lateral throughput at 865 MMBtu/d."
- `corpus/lokay-m/inbox/32.` (Fri, 22 Mar 2002 07:22:48 -0800 (PST)): "Transwestern's average deliveries to California were 884 MMBtu/d (81%), with San Juan lateral throughput at 773 MMBtu/d."
- `corpus/lokay-m/sent_items/18.` (Fri, 14 Dec 2001 11:37:51 -0800 (PST)): "California Capacity Report for Week of 12/10-12/14"
- `corpus/lokay-m/sent_items/30.` (Thu, 24 Jan 2002 07:22:04 -0800 (PST)): "California Capacity Report for Week of 01/21-01/25"
- `corpus/lokay-m/sent_items/40.` (Fri, 18 Jan 2002 12:02:50 -0800 (PST)): "California Capacity Report for Week of 01/14-01/18"
- `corpus/lokay-m/sent_items/46.` (Fri, 11 Jan 2002 09:02:07 -0800 (PST)): "Sorry, the effective date for this new report is 01/07-01/11."
- `corpus/lokay-m/sent_items/47.` (Fri, 11 Jan 2002 06:30:39 -0800 (PST)): "Transwestern's average deliveries to California were 855 MMBtu/d (79%), with San Juan lateral throughput at 839 MMBtu/d."
- `corpus/lokay-m/sent_items/86.` (Fri, 8 Feb 2002 07:26:16 -0800 (PST)): "Transwestern's average deliveries to California were 1011 MMBtu/d (93%), with San Juan lateral throughput at 872 MMBtu/d."
- ... 5 more in out/data.json and on the dashboard

## 6. Deal corrections in Sitara

Traders and schedulers ask for deal price, volume, counterparty or rate corrections in Sitara.

- Automation: Provide a structured correction request form with validation and audit trail.
- Estimate: 72 dated messages / 23.8 months = 3.03/month; x 15 min x 0.6 / 60 = 0.5 h/month; x $85 = $42/month
- Seen 1999-12-21 to 2001-12-14 in 24 calendar months; 0 undated messages
- People: darron.giron@enron.com (20), katherine.herrera@enron.com (5), mark.mccoy@enron.com (5), mary.poorman@enron.com (4), thu.nguyen@enron.com (3)
- Stalls: 45 quotes show waiting, chasing or rework; 11 reply gaps in these threads, median 0.7 h, 2 over 48 h

Evidence:

- `corpus/farmer-d/logistics/1.` (Fri, 14 Dec 2001 08:11:23 -0800 (PST)): "we request the deals be zeroed out. Call me if this is a problem."
- `corpus/farmer-d/logistics/1.` (Fri, 14 Dec 2001 08:11:23 -0800 (PST)): "Here is a list of the 66 physical deals that were zeroed out from December 15 onwards las night."
- `corpus/farmer-d/logistics/15.` (Tue, 27 Nov 2001 10:54:24 -0800 (PST)): "Can you change the counterparty name on deal 93836 to Black Marlin Pipeline Company Inc.?"
- `corpus/farmer-d/logistics/22.` (Thu, 8 Nov 2001 12:02:46 -0800 (PST)): "Can you back date deals 83347 and 83905 to start 6/1/99 through 12/31/99 for the Black Marlin meter."
- `corpus/farmer-d/logistics/31.` (Wed, 31 Oct 2001 09:07:13 -0800 (PST)): "it needs to be Brokered instead of Service as Tejas does not show any transport."
- `corpus/farmer-d/logistics/40.` (Fri, 19 Oct 2001 14:42:26 -0700 (PDT)): "all deals booked under TXU Gas Distribution should be confirmed as TXU Gas Company."
- `corpus/farmer-d/logistics/73.` (Fri, 17 Aug 2001 13:21:48 -0700 (PDT)): "For June, I need a couple of things changed in Sitara:"
- `corpus/farmer-d/logistics/74.` (Fri, 17 Aug 2001 12:54:45 -0700 (PDT)): "For June, I need a couple of things changed in Sitara:"
- ... 73 more in out/data.json and on the dashboard

## 7. Expired deal extensions for metered flow

Schedulers ask deal-entry staff to extend expired or short deal tickets so metered flow and allocation exceptions are covered. Requests arrive when flow shows up without a valid deal.

- Automation: Auto-detect meter flow lacking a valid deal and propose or apply the extension for approval.
- Estimate: 66 dated messages / 19.2 months = 3.44/month; x 15 min x 0.6 / 60 = 0.5 h/month; x $85 = $42/month
- Seen 1999-12-15 to 2001-07-20 in 19 calendar months; 0 undated messages
- People: jackie.young@enron.com (21), mary.poorman@enron.com (9), michael.olsen@enron.com (7), aimee.lannou@enron.com (6), julie.meyers@enron.com (4)
- Stalls: 33 quotes show waiting, chasing or rework; 20 reply gaps in these threads, median 18.9 h, 6 over 48 h

Evidence:

- `corpus/farmer-d/logistics/95.` (Fri, 20 Jul 2001 06:39:52 -0700 (PDT)): "I have not heard back from Mike Olsen on this."
- `corpus/farmer-d/logistics/112.` (Wed, 20 Jun 2001 13:46:49 -0700 (PDT)): "Has contract expired? Unable to get deal to come across to Unify Settlements."
- `corpus/farmer-d/logistics/114.` (Fri, 15 Jun 2001 09:04:56 -0700 (PDT)): "Deal 70120 has been extended through May 31, 2001."
- `corpus/farmer-d/logistics/145.` (Tue, 8 May 2001 06:29:32 -0700 (PDT)): "I need deal ticket 745546 extended on both ends. 4/23 for flow of 35 and 5/1/ for flow of 132."
- `corpus/farmer-d/logistics/148.` (Mon, 7 May 2001 09:14:44 -0700 (PDT)): "I need deal ticket 745546 extended on both ends. 4/23 for flow of 35 and 5/1/ for flow of 132."
- `corpus/farmer-d/logistics/194.` (Wed, 4 Apr 2001 13:48:00 -0700 (PDT)): "This deal has expired for Teco Gas Processing, but we did have a sale in 02/01."
- `corpus/farmer-d/logistics/195.` (Wed, 4 Apr 2001 12:57:00 -0700 (PDT)): "Unable to draft volume in Unify due to the expired deal ticket;"
- `corpus/farmer-d/logistics/221.` (Tue, 20 Mar 2001 15:55:00 -0800 (PST)): "Can this deal be extended to cover the January and February flow?"
- ... 61 more in out/data.json and on the dashboard

## 8. Monthly volume reconciliation with pipelines

Analysts reconcile monthly volumes, imbalances and interconnects with pipelines and counterparties. Variances are investigated and corrected.

- Automation: Automate matching of pipeline statements to internal volumes and flag variances.
- Estimate: 57 dated messages / 27.0 months = 2.11/month; x 30 min x 0.5 / 60 = 0.5 h/month; x $85 = $42/month
- Seen 1999-12-20 to 2002-03-22 in 20 calendar months; 0 undated messages
- People: michelle.lokay@enron.com (7), mary.poorman@enron.com (4), victor.lamadrid@enron.com (4), aimee.lannou@enron.com (3), thu.nguyen@enron.com (3)
- Stalls: 31 quotes show waiting, chasing or rework; 17 reply gaps in these threads, median 16.7 h, 4 over 48 h

Evidence:

- `corpus/farmer-d/logistics/62.` (Mon, 10 Sep 2001 11:08:59 -0700 (PDT)): "I need a transport usage ticket to clear these balances"
- `corpus/farmer-d/logistics/107.` (Fri, 22 Jun 2001 15:06:50 -0700 (PDT)): "the difference between the two pipes for July 2000 is the actuals came in lower than what was nominated"
- `corpus/farmer-d/logistics/108.` (Fri, 22 Jun 2001 14:50:23 -0700 (PDT)): "I just have a couple of paths that I need to finish it: January 2000 - I need deal #854688 pathed for EPGT"
- `corpus/farmer-d/logistics/120.` (Fri, 1 Jun 2001 07:50:54 -0700 (PDT)): "I want to confirm the May MidCon volumes for Mobil - I think it is 30,000 mmbtu/day?"
- `corpus/farmer-d/logistics/159.` (Wed, 25 Apr 2001 12:15:36 -0700 (PDT)): "I think that I have found the missing volumes on Big Cowboy."
- `corpus/farmer-d/logistics/160.` (Wed, 25 Apr 2001 07:57:59 -0700 (PDT)): "Would you please fax the meter statements from GEPL for February so that I can try to determine which meters"
- `corpus/farmer-d/logistics/163.` (Tue, 24 Apr 2001 11:02:25 -0700 (PDT)): "However, we are booking an imbalance every month on the parking and lending contract."
- `corpus/farmer-d/logistics/166.` (Mon, 23 Apr 2001 07:43:03 -0700 (PDT)): "Current Mth: 201K (7.580) Due Oasis 202K 1.176 Due HPL"
- ... 51 more in out/data.json and on the dashboard

## 9. Deal pricing and invoice verification

Settlements and schedulers verify deal prices and volumes against invoices and counterparties. Price differences are chased and corrected.

- Automation: Automatically compare invoice lines to deal tickets and flag mismatches.
- Estimate: 43 dated messages / 21.3 months = 2.02/month; x 30 min x 0.5 / 60 = 0.5 h/month; x $85 = $42/month
- Seen 2000-02-18 to 2001-11-27 in 18 calendar months; 0 undated messages
- People: megan.parker@enron.com (8), julie.meyers@enron.com (5), darron.giron@enron.com (4), sherlyn.schumack@enron.com (3), l..hernandez@enron.com (2)
- Stalls: 39 quotes show waiting, chasing or rework; 5 reply gaps in these threads, median 20.3 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/16.` (Tue, 27 Nov 2001 10:20:53 -0800 (PST)): "Will you let me know when this change has been made? I need to get some payments finaled by 3pm tomorrow."
- `corpus/farmer-d/logistics/29.` (Wed, 31 Oct 2001 11:51:29 -0800 (PST)): "I have another HPLC issue...I received an invoice from Four Square Gas Company today for May 2001 gas that was never paid."
- `corpus/farmer-d/logistics/67.` (Tue, 4 Sep 2001 12:13:24 -0700 (PDT)): "ENA was invoiced by Coral Energy for two deals on Tejas for June 2001 that I do not see in the system."
- `corpus/farmer-d/logistics/77.` (Tue, 14 Aug 2001 15:25:03 -0700 (PDT)): "it was actualized at 0. He thinks this is incorrect."
- `corpus/farmer-d/logistics/91.` (Fri, 27 Jul 2001 06:47:06 -0700 (PDT)): "I have a price issue with MGI Supply for January 2001."
- `corpus/farmer-d/logistics/99.` (Mon, 9 Jul 2001 08:38:26 -0700 (PDT)): "I have not received a response from you regarding the pricing discrepancies on these deals."
- `corpus/farmer-d/logistics/105.` (Tue, 26 Jun 2001 05:51:04 -0700 (PDT)): "Was that trade between ENA & AEP or HPLC & AEP?"
- `corpus/farmer-d/logistics/110.` (Thu, 21 Jun 2001 09:27:54 -0700 (PDT)): "The customer is showing a pricing difference according to what we have in Sitara."
- ... 36 more in out/data.json and on the dashboard

## 10. Credit and risk book officialization

Staff officialize books and track unofficialized books before credit reporting.

- Automation: Automate nightly checks and alerts for unofficialized books.
- Estimate: 13 dated messages / 6.3 months = 2.06/month; x 20 min x 0.7 / 60 = 0.5 h/month; x $85 = $42/month
- Seen 2000-07-12 to 2001-01-22 in 5 calendar months; 0 undated messages
- People: darron.giron@enron.com (13)
- Stalls: 3 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/giron-d/sent/309.` (Mon, 22 Jan 2001 01:53:00 -0800 (PST)): "did you calc and officialize the book one last time to insure that the positions are zeroed out for credit purposes?"
- `corpus/giron-d/sent/401.` (Mon, 11 Dec 2000 03:00:00 -0800 (PST)): "if a book is no longer used, please officialize it the first day it is no longer used, so credit will pick up 0"
- `corpus/giron-d/sent/500.` (Mon, 13 Nov 2000 07:19:00 -0800 (PST)): "I have updated the list to include every book we officialize each night."
- `corpus/giron-d/sent/502.` (Mon, 13 Nov 2000 05:46:00 -0800 (PST)): "I appologize for the tardiness of this list."
- `corpus/giron-d/sent/492.` (Tue, 14 Nov 2000 00:50:00 -0800 (PST)): "I believe this is all of the Enovate/EMW books that are officialized each"
- `corpus/giron-d/sent/491.` (Tue, 14 Nov 2000 01:26:00 -0800 (PST)): "Here is another one. It will be another Chicago book."
- `corpus/giron-d/sent/533.` (Thu, 2 Nov 2000 02:39:00 -0800 (PST)): "Let's make sure we are doing this every night. I think Jason has been running the official post id macro most nights"
- `corpus/giron-d/sent/580.` (Tue, 17 Oct 2000 08:20:00 -0700 (PDT)): "If you had the same book and portfolio code for more than one book (ex. GG) it will pull in all GG post-id's."
- ... 5 more in out/data.json and on the dashboard

## 11. Trading book and system access setup

Managers request trading books, user IDs and system access for new traders and desks. Administrators set these up and confirm.

- Automation: Provide a self-service request form with approval routing and automated provisioning.
- Estimate: 59 dated messages / 23.2 months = 2.54/month; x 20 min x 0.5 / 60 = 0.4 h/month; x $85 = $34/month
- Seen 2000-03-03 to 2002-02-06 in 17 calendar months; 0 undated messages
- People: darron.giron@enron.com (26), bill.williams@enron.com (7), kam.keiser@enron.com (5), m..love@enron.com (4), arsystem@mailman.enron.com (2)
- Stalls: 15 quotes show waiting, chasing or rework; 6 reply gaps in these threads, median 1.2 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/87.` (Tue, 31 Jul 2001 05:56:31 -0700 (PDT)): "You have received this email because you are listed as a data approver."
- `corpus/farmer-d/logistics/870.` (Fri, 3 Mar 2000 00:54:00 -0800 (PST)): "Please give her access to a recorded line."
- `corpus/farmer-d/logistics/1339.` (Wed, 16 Aug 2000 03:08:00 -0700 (PDT)): "Request Type: New Hire-Employee"
- `corpus/farmer-d/logistics/1361.` (Wed, 23 Aug 2000 11:34:00 -0700 (PDT)): "Additional Information for Security Resource Request DJFR-4NGPA6 has been"
- `corpus/farmer-d/logistics/1407.` (Thu, 14 Sep 2000 01:58:00 -0700 (PDT)): "Please review and act upon this request. You have received this email because the requester specified you as their Manager."
- `corpus/giron-d/inbox/6.` (Wed, 6 Feb 2002 12:30:58 -0800 (PST)): "Your PRODUCTION User ID and Password has been set up on UBSWenergy."
- `corpus/giron-d/inbox/10.` (Wed, 6 Feb 2002 07:40:55 -0800 (PST)): "I am attaching the application that you can use to grant access to the books in your regions."
- `corpus/giron-d/inbox/38.` (Thu, 31 Jan 2002 11:36:00 -0800 (PST)): "You have received this email because you are listed as a data approver."
- ... 57 more in out/data.json and on the dashboard

## 12. Daily gas nomination submissions

Schedulers submit or change daily and monthly gas nominations for counterparties, plants and producers. Producers and customers send revisions that must be entered.

- Automation: Ingest nomination files and change emails into the scheduling system automatically with confirmations.
- Estimate: 57 dated messages / 20.3 months = 2.81/month; x 15 min x 0.6 / 60 = 0.4 h/month; x $85 = $34/month
- Seen 1999-12-14 to 2001-08-24 in 17 calendar months; 1 undated messages
- People: rickya@calpine.com (10), susan.trevino@enron.com (8), ami.chokshi@enron.com (6), tom.acton@enron.com (5), michael.mitcham@enron.com (4)
- Stalls: 4 quotes show waiting, chasing or rework; 7 reply gaps in these threads, median 19.8 h, 2 over 48 h

Evidence:

- `corpus/farmer-d/logistics/131.` (Wed, 23 May 2001 14:17:07 -0700 (PDT)): "Could we please make the appropriate nomination change and also let me know how we plan to price the buyback."
- `corpus/farmer-d/logistics/583.` (Tue, 14 Dec 1999 06:26:00 -0800 (PST)): "These were buybacks that were incorrectly nominated to transport contracts"
- `corpus/farmer-d/logistics/586.` (Wed, 15 Dec 1999 00:40:00 -0800 (PST)): "Here's REVISED December 1999 (effective 12/9/99 ) setup for Josey: (using 1.081 Btu/Mcf)"
- `corpus/farmer-d/logistics/587.` (Wed, 15 Dec 1999 00:42:00 -0800 (PST)): "Here's REVISED December 1999 (effective 12/15/99 ) setup for Josey: (using 1.081 Btu/Mcf)"
- `corpus/farmer-d/logistics/685.` (Fri, 14 Jan 2000 08:38:00 -0800 (PST)): "(See attached file: hpl0115.xls)"
- `corpus/farmer-d/logistics/716.` (Tue, 25 Jan 2000 09:28:00 -0800 (PST)): "HPL Nomination for January 26, 2000"
- `corpus/farmer-d/logistics/719.` (Tue, 25 Jan 2000 08:59:00 -0800 (PST)): "Enron Methanol nominates the following requirements for the Methanol Plant for February 2000:"
- `corpus/farmer-d/logistics/721.` (Wed, 26 Jan 2000 01:20:00 -0800 (PST)): "i'll fix it ... that's not right ...."
- ... 52 more in out/data.json and on the dashboard

## 13. Moving deals between books

Traders ask for misbooked or month-end deals to be flipped to the correct book for settlement or invoicing.

- Automation: Create a request form and script that moves deals and logs the change.
- Estimate: 31 dated messages / 17.1 months = 1.81/month; x 15 min x 0.6 / 60 = 0.3 h/month; x $85 = $26/month
- Seen 2000-08-29 to 2002-01-31 in 11 calendar months; 0 undated messages
- People: darron.giron@enron.com (26), m..love@enron.com (2), julie.meyers@enron.com (1), thomas.engel@enron.com (1), bill.williams@enron.com (1)
- Stalls: 11 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/175.` (Tue, 17 Apr 2001 08:19:44 -0700 (PDT)): "Please confirm that it is the Crude Swap and rebook as necessary."
- `corpus/farmer-d/logistics/1371.` (Tue, 29 Aug 2000 00:24:00 -0700 (PDT)): "When you convert to ENA - IM Texas - don't forget to remove the evergreen flag on the old ECT - IM Waha deals."
- `corpus/giron-d/inbox/39.` (Thu, 31 Jan 2002 08:16:32 -0800 (PST)): "Attached is the list of counterparties we need moved today."
- `corpus/giron-d/inbox/44.` (Thu, 31 Jan 2002 06:29:02 -0800 (PST)): "Pleae let me know when this is done, we are waiting to calc today on this."
- `corpus/giron-d/sent/23.` (Wed, 2 May 2001 09:31:00 -0700 (PDT)): "The WEST-PERM deals have been flipped."
- `corpus/giron-d/sent/124.` (Tue, 27 Mar 2001 03:34:00 -0800 (PST)): "Can you please have this deal rebooked as indicated by credit."
- `corpus/giron-d/sent/127.` (Fri, 23 Mar 2001 06:02:00 -0800 (PST)): "Can you please have the following deals rebooked from ENA to ECC."
- `corpus/giron-d/sent/114.` (Wed, 28 Mar 2001 06:16:00 -0800 (PST)): "Here is a list of the deals that I've come across in the different books that"
- ... 26 more in out/data.json and on the dashboard

## 14. Unallocated gas write-off approvals

Schedulers and logistics staff ask managers to approve writing off unallocated or unaccounted gas volumes. Approvers review the meter volumes before sign-off.

- Automation: Build an approval workflow that attaches meter and volume details and records sign-off.
- Estimate: 24 dated messages / 4.8 months = 5.0/month; x 10 min x 0.4 / 60 = 0.3 h/month; x $85 = $26/month
- Seen 2000-08-18 to 2001-01-12 in 5 calendar months; 0 undated messages
- People: clem.cernosek@enron.com (20), robert.cotten@enron.com (2), fred.boas@enron.com (1), aimee.lannou@enron.com (1)
- Stalls: 3 quotes show waiting, chasing or rework; 2 reply gaps in these threads, median 61.4 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/1346.` (Fri, 18 Aug 2000 04:21:00 -0700 (PDT)): "Logistics needs either a deal to record these volumes which have flowed into HPL's Pipeline or"
- `corpus/farmer-d/logistics/1468.` (Tue, 24 Oct 2000 02:04:00 -0700 (PDT)): "The volumes that we determined to be written off at this meter need to go"
- `corpus/farmer-d/logistics/1499.` (Tue, 7 Nov 2000 07:45:00 -0800 (PST)): "Logistics needs approval to writeoff this volume to Unaccounted for Gas Loss."
- `corpus/farmer-d/logistics/1961.` (Mon, 11 Dec 2000 08:27:00 -0800 (PST)): "Logistics needs approval to writeoff these volumes to Unaccounted for Gas."
- `corpus/farmer-d/logistics/1963.` (Tue, 12 Dec 2000 05:44:00 -0800 (PST)): "We just need a deal set up so we can write these volumes off."
- `corpus/farmer-d/logistics/1973.` (Thu, 14 Dec 2000 05:12:00 -0800 (PST)): "Here are the months and volumes that need resolution:"
- `corpus/farmer-d/logistics/1973.` (Thu, 14 Dec 2000 05:12:00 -0800 (PST)): "Volume Mgmt had previously requested a deal to cover these volumes from"
- `corpus/farmer-d/logistics/1974.` (Thu, 14 Dec 2000 08:54:00 -0800 (PST)): "Logistics needs approval to writeoff these volumes to Unaccounted for Gas. Please print, sign, and return original to Clem Cernosek."
- ... 17 more in out/data.json and on the dashboard

## 15. Monthly hours and activity surveys

Staff collect monthly hours and activity driver surveys from teams for cost allocation.

- Automation: Use an online survey with automatic reminders and consolidated results.
- Estimate: 21 dated messages / 17.2 months = 1.22/month; x 20 min x 0.7 / 60 = 0.3 h/month; x $85 = $26/month
- Seen 2000-02-29 to 2001-08-07 in 9 calendar months; 0 undated messages
- People: shari.mao@enron.com (10), james.scribner@enron.com (6), suzanne.nicholie@enron.com (2), roxanne.saldana@enron.com (1), brenda.herod@enron.com (1)
- Stalls: 5 quotes show waiting, chasing or rework; 3 reply gaps in these threads, median 168.3 h, 3 over 48 h

Evidence:

- `corpus/farmer-d/logistics/84.` (Tue, 7 Aug 2001 11:13:38 -0700 (PDT)): "I noticed you both attributed hours to the ES002 Activity in the hours survey."
- `corpus/farmer-d/logistics/854.` (Tue, 29 Feb 2000 00:22:00 -0800 (PST)): "Please provide a completed "Hours" survey for each position within your group. This survey will collect the the time your team spent"
- `corpus/farmer-d/logistics/856.` (Tue, 29 Feb 2000 05:52:00 -0800 (PST)): "Please fill out the attached activity driver survey with February numbers for your RC by end of day Friday, March 3rd."
- `corpus/farmer-d/logistics/923.` (Mon, 20 Mar 2000 08:43:00 -0800 (PST)): "If there is a specialist in your team, we have not received a survey from this person."
- `corpus/farmer-d/logistics/997.` (Fri, 31 Mar 2000 03:44:00 -0800 (PST)): "For the month of March, please provide a completed "Hours" survey for each position within your group."
- `corpus/farmer-d/logistics/998.` (Fri, 31 Mar 2000 04:22:00 -0800 (PST)): "Please fill out the attached activity driver survey with March numbers for your RC by end of day Wednesday"
- `corpus/farmer-d/logistics/1084.` (Tue, 2 May 2000 01:44:00 -0700 (PDT)): "Please fill out the attached activity driver survey with April numbers for your RC by end of day Thursday, May 4th."
- `corpus/farmer-d/logistics/1154.` (Tue, 30 May 2000 04:43:00 -0700 (PDT)): "Attached please find the Activity Survey for the month of May, 2000."
- ... 14 more in out/data.json and on the dashboard

## 16. Meeting and training scheduling

Assistants schedule meetings, training classes and events and collect confirmations.

- Automation: Use shared calendar booking and automated RSVP tracking.
- Estimate: 74 dated messages / 26.0 months = 2.85/month; x 10 min x 0.5 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-01-19 to 2002-03-22 in 23 calendar months; 0 undated messages
- People: bill.williams@enron.com (20), darron.giron@enron.com (12), michelle.lokay@enron.com (6), heather.choate@enron.com (4), yvette.connevey@enron.com (3)
- Stalls: 6 quotes show waiting, chasing or rework; 10 reply gaps in these threads, median 163.4 h, 6 over 48 h

Evidence:

- `corpus/farmer-d/logistics/80.` (Mon, 13 Aug 2001 11:50:52 -0700 (PDT)): "I will be sending both our customers and employees a confirmation of this weekend's itinerary, today."
- `corpus/farmer-d/logistics/104.` (Wed, 27 Jun 2001 14:08:49 -0700 (PDT)): "If you plan on replacing them with another customer, please let me know no later than Friday"
- `corpus/farmer-d/logistics/699.` (Wed, 19 Jan 2000 09:09:00 -0800 (PST)): "Please plan to attend a meeting Tuesday the 25th from 4 - 5 pm reviewing the"
- `corpus/farmer-d/logistics/808.` (Thu, 17 Feb 2000 04:03:00 -0800 (PST)): "I also realize we have some follow-up to do, and would like for us to schedule our next time to meet."
- `corpus/farmer-d/logistics/841.` (Thu, 24 Feb 2000 08:00:00 -0800 (PST)): "The date and time of the Baxter/Whalley meeting has been changed, please mark your calendar as follows"
- `corpus/farmer-d/logistics/842.` (Thu, 24 Feb 2000 09:10:00 -0800 (PST)): "Please hold Thursday, March 9th 11:30 - 5:00 pm as Tentative for the Follow Up Meeting to our Off-Site."
- `corpus/farmer-d/logistics/915.` (Sun, 19 Mar 2000 10:51:00 -0800 (PST)): "Please make note of the room change, Monday's Devon pricing (January) meeting"
- `corpus/farmer-d/logistics/1113.` (Wed, 17 May 2000 04:02:00 -0700 (PDT)): "Let me know if you can make this."
- ... 66 more in out/data.json and on the dashboard

## 17. System and market outage notices

Staff distribute system outage, pipeline maintenance and market notices to traders and schedulers.

- Automation: Route notices automatically from source feeds to targeted lists.
- Estimate: 71 dated messages / 26.6 months = 2.67/month; x 5 min x 0.8 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 1999-12-27 to 2002-03-15 in 22 calendar months; 0 undated messages
- People: bill.williams@enron.com (20), gary.hanks@enron.com (10), crcommunications@caiso.com (9), sabrae.zajac@enron.com (3), marketopshourahead@caiso.com (3)
- Stalls: 7 quotes show waiting, chasing or rework; 3 reply gaps in these threads, median 23.4 h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/26.` (Fri, 2 Nov 2001 12:46:22 -0800 (PST)): "W E E K E N D S Y S T E M S A V A I L A B I L I T Y"
- `corpus/farmer-d/logistics/25.` (Fri, 2 Nov 2001 13:06:41 -0800 (PST)): "CORRECTION ON WEST DESK"
- `corpus/farmer-d/logistics/76.` (Wed, 15 Aug 2001 09:29:32 -0700 (PDT)): "Please reply and tell us when we can shut down the Unify Gas Production system for this maintenance on Saturday, Aug. 18th."
- `corpus/farmer-d/logistics/150.` (Tue, 1 May 2001 09:23:27 -0700 (PDT)): "What would you like to do with the two day outage on May 8th and 9th. Meter 6722 will be shutdown for two days."
- `corpus/farmer-d/logistics/613.` (Mon, 27 Dec 1999 00:04:00 -0800 (PST)): "You may want to notify the traders that there will not be as much supply in King Ranch to meet these sales."
- `corpus/farmer-d/logistics/632.` (Wed, 29 Dec 1999 07:05:00 -0800 (PST)): "The following meters will be shut in at approximately 8:00 AM on January 4, 2000"
- `corpus/farmer-d/logistics/671.` (Tue, 11 Jan 2000 08:14:00 -0800 (PST)): "The meter will be shut in until late Thursday or early on Friday, January 13 or 14, after repairs are complete."
- `corpus/farmer-d/logistics/674.` (Tue, 11 Jan 2000 14:15:00 -0800 (PST)): "In order to prepare for the upcoming Sitara Release to production scheduled"
- ... 64 more in out/data.json and on the dashboard

## 18. Performance review and HR administration

HR and managers run performance reviews, surveys, hiring and onboarding paperwork.

- Automation: Use an HR workflow system for reviews, requisitions and onboarding.
- Estimate: 38 dated messages / 23.0 months = 1.65/month; x 10 min x 0.8 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-03-07 to 2002-02-05 in 16 calendar months; 0 undated messages
- People: darron.giron@enron.com (13), bill.williams@enron.com (7), brenda.herod@enron.com (3), amy.fitzpatrick@enron.com (3), yvette.connevey@enron.com (2)
- Stalls: 14 quotes show waiting, chasing or rework; 3 reply gaps in these threads, median 1.1 h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/37.` (Wed, 24 Oct 2001 11:49:30 -0700 (PDT)): "This is now the new policy. Please email justification to me when hiring replacements."
- `corpus/farmer-d/logistics/887.` (Tue, 7 Mar 2000 09:18:00 -0800 (PST)): "Please fill out and have submitted back to Kim by Friday at 3:00 pm."
- `corpus/farmer-d/logistics/966.` (Mon, 27 Mar 2000 01:45:00 -0800 (PST)): "Please read the attached and provide Shelley the requested information if you have needs for a new analyst or summer intern!!"
- `corpus/farmer-d/logistics/1117.` (Thu, 18 May 2000 07:31:00 -0700 (PDT)): "please submit your list of reviewers to Brenda via e-mail."
- `corpus/farmer-d/logistics/1173.` (Mon, 5 Jun 2000 02:52:00 -0700 (PDT)): "I just wanted to urge you to provide this to me ASAP, as"
- `corpus/farmer-d/logistics/1496.` (Mon, 6 Nov 2000 08:48:00 -0800 (PST)): "Heather -- Darren and Donna were left off of Bob's e:mail"
- `corpus/farmer-d/logistics/3214.` (Mon, 8 May 2000 10:14:00 -0700 (PDT)): "The Performance Management Process is now Enron wide."
- `corpus/farmer-d/logistics/3216.` (Fri, 9 Jun 2000 04:39:00 -0700 (PDT)): "Each of you will provide a general business assessment of your team."
- ... 31 more in out/data.json and on the dashboard

## 19. Contract amendments and terminations

Contract staff prepare, route and track amendments, name changes and termination letters.

- Automation: Use a contract workflow tool with templates and signature tracking.
- Estimate: 29 dated messages / 24.6 months = 1.18/month; x 30 min x 0.4 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-02-29 to 2002-03-20 in 14 calendar months; 0 undated messages
- People: michelle.lokay@enron.com (11), cheryl.dudley@enron.com (3), marlene.hilliard@enron.com (3), marilyn.colbert@enron.com (2), a..martin@enron.com (1)
- Stalls: 8 quotes show waiting, chasing or rework; 6 reply gaps in these threads, median 9.1 h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/81.` (Fri, 10 Aug 2001 15:05:01 -0700 (PDT)): "This is to confirm our telephone conversation of earlier today in which we advised that the October 5, 1998 Contract"
- `corpus/farmer-d/logistics/211.` (Fri, 23 Mar 2001 18:23:00 -0800 (PST)): "Attached is the April 2001 Assignment, Termination & Expiration Report for Houston Pipe Line's contracts."
- `corpus/farmer-d/logistics/224.` (Fri, 16 Mar 2001 11:58:00 -0800 (PST)): "I don't think we need to do anything. The contract will expire at the end of this month on its own."
- `corpus/farmer-d/logistics/225.` (Thu, 15 Mar 2001 17:42:00 -0800 (PST)): "Please prepare and send a termination letter by tomorrow March 16, 2001 on the above referenced deal."
- `corpus/farmer-d/logistics/855.` (Tue, 29 Feb 2000 01:00:00 -0800 (PST)): "This is the final list for February 2000 for counterparty name changes and mergers."
- `corpus/farmer-d/logistics/900.` (Mon, 13 Mar 2000 03:04:00 -0800 (PST)): "This is the initial merger/name change notice for March 2000."
- `corpus/farmer-d/logistics/958.` (Fri, 24 Mar 2000 03:39:00 -0800 (PST)): "Contract No. Teco9121 shows in the Global Contract system as PG&E Texas Pipeline, L.P., however, the pipeline name should be"
- `corpus/farmer-d/logistics/1028.` (Mon, 10 Apr 2000 06:08:00 -0700 (PDT)): "Please let me know if there are any deals attached to these contracts before I terminate them in the system."
- ... 24 more in out/data.json and on the dashboard

## 20. Deal setup requests for new flow

Create spot, production and storage deals and tickets from counterparty requests.

- Automation: Create tickets from standard request templates automatically.
- Estimate: 28 dated messages / 23.2 months = 1.21/month; x 15 min x 0.6 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-01-04 to 2001-12-12 in 13 calendar months; 0 undated messages
- People: vance.taylor@enron.com (4), tom.acton@enron.com (4), stephen.swisher@enron.com (2), mary.poorman@enron.com (2), michael.olsen@enron.com (1)
- Stalls: 4 quotes show waiting, chasing or rework; 15 reply gaps in these threads, median 27.5 h, 5 over 48 h

Evidence:

- `corpus/farmer-d/logistics/9.` (Wed, 12 Dec 2001 07:11:30 -0800 (PST)): "The deals have been pathed and I have just actualized and balanced them."
- `corpus/farmer-d/logistics/14.` (Fri, 30 Nov 2001 05:18:13 -0800 (PST)): "I need a deal entered into Sitra and pathed for the sale of the Centana Storage to AEP."
- `corpus/farmer-d/logistics/60.` (Wed, 12 Sep 2001 07:15:14 -0700 (PDT)): "I need another deal ticket. I need the opposite of 1038590. The Receipt point is HPL 6780"
- `corpus/farmer-d/logistics/157.` (Fri, 27 Apr 2001 07:55:32 -0700 (PDT)): "I have created the following tickets to account for the physical and economic impact of the ENA Texas PLE00004 agreement"
- `corpus/farmer-d/logistics/165.` (Tue, 24 Apr 2001 08:54:42 -0700 (PDT)): "Please add a deal in March for 17, 18, & 19th for 5,000 a day at HSC GD -.03"
- `corpus/farmer-d/logistics/199.` (Fri, 30 Mar 2001 19:12:00 -0800 (PST)): "Please add a spot sale for Feb 21 at $5.16 for 5K."
- `corpus/farmer-d/logistics/647.` (Tue, 4 Jan 2000 08:51:00 -0800 (PST)): "Please create a Sitara record for this production at your earliest convenience."
- `corpus/farmer-d/logistics/659.` (Fri, 7 Jan 2000 05:25:00 -0800 (PST)): "Please set up appropriate deal tickets"
- ... 20 more in out/data.json and on the dashboard

## 21. Market and energy report distribution

Staff forward daily market, position and performance reports to traders and groups.

- Automation: Automate scheduled report generation and mailing from a maintained list.
- Estimate: 20 dated messages / 26.4 months = 0.76/month; x 20 min x 0.7 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-01-07 to 2002-03-22 in 11 calendar months; 0 undated messages
- People: jill.chatterton@enron.com (7), bill.williams@enron.com (3), kimberly.vaughn@enron.com (2), darron.giron@enron.com (2), cheryl.dudley@enron.com (1)
- Stalls: 3 quotes show waiting, chasing or rework; 1 reply gaps in these threads, median 3695.7 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/211.` (Fri, 23 Mar 2001 18:23:00 -0800 (PST)): "If you do not need to receive this report or if you know of someone else that should receive it, please let me know by e-mail or phone"
- `corpus/farmer-d/logistics/660.` (Fri, 7 Jan 2000 07:30:00 -0800 (PST)): "Attached are the most recent numbers."
- `corpus/farmer-d/logistics/678.` (Wed, 12 Jan 2000 02:15:00 -0800 (PST)): "Here are the most recent numbers."
- `corpus/farmer-d/logistics/1077.` (Thu, 27 Apr 2000 06:17:00 -0700 (PDT)): "In order to help spread the EnronOnline success story we have created a new daily report which includes slides and statistics"
- `corpus/farmer-d/logistics/3221.` (Tue, 20 Nov 2001 17:48:09 -0800 (PST)): "Pasting the full month position below since the attachment keeps bouncing off the gateway."
- `corpus/farmer-d/logistics/3221.` (Tue, 20 Nov 2001 17:48:09 -0800 (PST)): "1000484 HPL TXU-0084 29/ 5/2001 35,924 25,204 +10,720 SCHEDULED METER-003388"
- `corpus/farmer-d/logistics/3221.` (Tue, 20 Nov 2001 17:48:09 -0800 (PST)): "1001000 HPL TXU-0200 11/ 5/2001 11,000 16,000 -5,000 SCHEDULED METER-007000"
- `corpus/farmer-d/logistics/3221.` (Tue, 20 Nov 2001 17:48:09 -0800 (PST)): "1001948 HPL TXU-0348 17/ 5/2001 19,628 14,788 +4,840 SCHEDULED METER-013636"
- ... 18 more in out/data.json and on the dashboard

## 22. Monthly natural gas P&L reporting

Desks request and review monthly and daily P&L top sheets and restatements. Analysts distribute files.

- Automation: Generate P&L top sheets automatically from the position system on a schedule.
- Estimate: 15 dated messages / 18.6 months = 0.81/month; x 20 min x 0.7 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-07-18 to 2002-02-04 in 8 calendar months; 0 undated messages
- People: darron.giron@enron.com (11), richard.tomaski@enron.com (2), lynn.pikofsky@enron.com (1), scott.palmer@enron.com (1)
- Stalls: 7 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/giron-d/inbox/21.` (Mon, 4 Feb 2002 13:43:34 -0800 (PST)): "We have restated our p&l for 1/31/02."
- `corpus/giron-d/inbox/25.` (Mon, 4 Feb 2002 09:34:12 -0800 (PST)): "We add erroneously added back Nov and Dec liquidations into Jan for NSS1."
- `corpus/giron-d/inbox/28.` (Mon, 4 Feb 2002 07:51:25 -0800 (PST)): "Once we correct the problem, we need to change Jan for EMW and enovate."
- `corpus/giron-d/inbox/36.` (Thu, 31 Jan 2002 12:19:17 -0800 (PST)): "To simplify and speed up the reporting process, I added buttons that will link to the P&L's."
- `corpus/giron-d/sent/201.` (Fri, 23 Feb 2001 05:31:00 -0800 (PST)): "As part of our monthly testing, we review the monthly Natural Gas P & L"
- `corpus/giron-d/sent/248.` (Wed, 7 Feb 2001 01:44:00 -0800 (PST)): "He made an error in the sharing calculation."
- `corpus/giron-d/sent/317.` (Thu, 18 Jan 2001 01:21:00 -0800 (PST)): "We are requesting that you supply the P & L top pages for the last day of the month for those regions that are applicable to you."
- `corpus/giron-d/sent/317.` (Thu, 18 Jan 2001 01:21:00 -0800 (PST)): "Could you please read this request and get back to Mark with the info ASAP?"
- ... 10 more in out/data.json and on the dashboard

## 23. Unaccounted gas investigation

Review and clear unaccounted and unallocated gas variances and tickets.

- Automation: Daily exception report with suggested allocations.
- Estimate: 14 dated messages / 22.6 months = 0.62/month; x 30 min x 0.5 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 2000-01-11 to 2001-11-30 in 8 calendar months; 0 undated messages
- People: mary.poorman@enron.com (4), rita.wynne@enron.com (2), becky.pitre@enron.com (2), clem.cernosek@enron.com (2), michael.olsen@enron.com (1)
- Stalls: 11 quotes show waiting, chasing or rework; 2 reply gaps in these threads, median 1.2 h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/14.` (Fri, 30 Nov 2001 05:18:13 -0800 (PST)): "If he cannot have it completed by this close, then we will have unaccounted for until he finishes his reconciliation."
- `corpus/farmer-d/logistics/670.` (Tue, 11 Jan 2000 04:54:00 -0800 (PST)): "Revision - According to measurement, there is flow of 7,394 in 8/98, however,"
- `corpus/farmer-d/logistics/669.` (Tue, 11 Jan 2000 01:36:00 -0800 (PST)): "We are currently working to clear some UA4 issues for 1998."
- `corpus/farmer-d/logistics/910.` (Wed, 15 Mar 2000 11:50:00 -0800 (PST)): "to work as a team, on production months where the UA4 number per our accounting systems is considerably larger"
- `corpus/farmer-d/logistics/917.` (Mon, 20 Mar 2000 01:00:00 -0800 (PST)): "As of Thursday night's P &L calc., unaccounted for March 2000 on Texas was a little over 400,000 mmbtus."
- `corpus/farmer-d/logistics/1175.` (Mon, 5 Jun 2000 05:00:00 -0700 (PDT)): "We need to go back to at least January '00 for corrections."
- `corpus/farmer-d/logistics/1176.` (Mon, 5 Jun 2000 05:10:00 -0700 (PDT)): "All volumes in blue need an explanation."
- `corpus/farmer-d/logistics/1176.` (Mon, 5 Jun 2000 05:10:00 -0700 (PDT)): "Pat, Troy Klussman was wanting to know when you would have something on the gas loss request below."
- ... 7 more in out/data.json and on the dashboard

## 24. Bridgeback and feedback error correction

Fix deals failing system bridge or feedback monitor errors.

- Automation: Automate error alerts and retry or correct failed bridges.
- Estimate: 13 dated messages / 20.5 months = 0.63/month; x 30 min x 0.5 / 60 = 0.2 h/month; x $85 = $17/month
- Seen 1999-12-29 to 2001-09-14 in 8 calendar months; 0 undated messages
- People: jackie.young@enron.com (2), mark.mccoy@enron.com (2), michael.olsen@enron.com (1), sherlyn.schumack@enron.com (1), charlotte.hawkins@enron.com (1)
- Stalls: 12 quotes show waiting, chasing or rework; 6 reply gaps in these threads, median 23.4 h, 1 over 48 h

Evidence:

- `corpus/farmer-d/logistics/58.` (Fri, 14 Sep 2001 11:51:58 -0700 (PDT)): "the late pathing has caused a bridgeback error for January and February 2001."
- `corpus/farmer-d/logistics/63.` (Fri, 7 Sep 2001 14:41:12 -0700 (PDT)): "the late pathing has caused a bridgeback error for January and February 2001."
- `corpus/farmer-d/logistics/629.` (Wed, 29 Dec 1999 03:26:00 -0800 (PST)): "I have an error for Transco Bammel for that 20.0/day on days 23 through 27 - do you change the volumes as they are sent back?"
- `corpus/farmer-d/logistics/649.` (Wed, 5 Jan 2000 02:03:00 -0800 (PST)): "Meter 980068 has a bridge back error for 9/99 production. This meter is linked to deal 76365"
- `corpus/farmer-d/logistics/881.` (Mon, 6 Mar 2000 06:47:00 -0800 (PST)): "Could one of you please extend deal # 151203 for meter 1595? This deal expired 12/31/99."
- `corpus/farmer-d/logistics/1093.` (Mon, 8 May 2000 01:42:00 -0700 (PDT)): "the failed deals which need to be booked into"
- `corpus/farmer-d/logistics/1323.` (Mon, 7 Aug 2000 23:55:00 -0700 (PDT)): "Keep an eye on the bridge - these are still erroring out."
- `corpus/farmer-d/logistics/1354.` (Tue, 22 Aug 2000 07:52:00 -0700 (PDT)): "Please have 1/16 added to the deal so the error will clear."
- ... 6 more in out/data.json and on the dashboard

## 25. Staff coverage and shift scheduling

Managers arrange desk coverage, vacation, shift swaps and weekend on-call rosters.

- Automation: Use a shared roster tool with leave requests and coverage notifications.
- Estimate: 31 dated messages / 27.1 months = 1.14/month; x 10 min x 0.5 / 60 = 0.1 h/month; x $85 = $8/month
- Seen 1999-12-20 to 2002-03-25 in 16 calendar months; 0 undated messages
- People: bill.williams@enron.com (8), robert.lloyd@enron.com (4), carlos.rodriguez@enron.com (3), yvette.connevey@enron.com (2), mark.mccoy@enron.com (2)
- Stalls: 0 quotes show waiting, chasing or rework; 15 reply gaps in these threads, median 28.5 h, 7 over 48 h

Evidence:

- `corpus/farmer-d/logistics/227.` (Wed, 14 Mar 2001 12:09:00 -0800 (PST)): "I will be out of the office from 3/15 thru 3/25 on vacation. If you have any questions Mike Olsen ext - 35796 will be the point person."
- `corpus/farmer-d/logistics/229.` (Mon, 12 Mar 2001 11:43:00 -0800 (PST)): "Please find attached the On-Call Notes for the weekend of 3/10 & 11/01."
- `corpus/farmer-d/logistics/600.` (Mon, 20 Dec 1999 07:36:00 -0800 (PST)): "In my absence please contact the following persons for any POPS support questions/problems:"
- `corpus/farmer-d/logistics/776.` (Wed, 9 Feb 2000 03:01:00 -0800 (PST)): "Please call George Grant in my absence at ext. 36224."
- `corpus/farmer-d/logistics/940.` (Wed, 22 Mar 2000 01:45:00 -0800 (PST)): "I will be on vacation Friday, March 24th,27th,28th and maybe 29th. In my absence please call Jackie Young"
- `corpus/farmer-d/logistics/941.` (Wed, 22 Mar 2000 02:13:00 -0800 (PST)): "Susan {@ 3-5796} will back up Jackie starting Tuesday, March 28th during my absence for Industrial activity."
- `corpus/farmer-d/logistics/952.` (Thu, 23 Mar 2000 08:50:00 -0800 (PST)): "I just wanted to confirm my vacation days with you. I have April 13, 14 and 17 , May 5 and August 10."
- `corpus/farmer-d/logistics/954.` (Fri, 24 Mar 2000 01:13:00 -0800 (PST)): "Please submit your scheduled April Vacation to me by the end of Monday"
- ... 24 more in out/data.json and on the dashboard

## 26. Monthly counterparty position and volume reports

Produce monthly position and volume reports for traders and utilities.

- Automation: Scheduled generation from position system.
- Estimate: 8 dated messages / 22.5 months = 0.36/month; x 20 min x 0.7 / 60 = 0.1 h/month; x $85 = $8/month
- Seen 2000-01-04 to 2001-11-20 in 7 calendar months; 1 undated messages
- People: kimberly.vaughn@enron.com (4), juliann.kemp@enron.com (1), robert.cotten@enron.com (1), aimee.lannou@enron.com (1), daren.farmer@enron.com (1)
- Stalls: 2 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/farmer-d/logistics/153.` (Mon, 30 Apr 2001 07:36:41 -0700 (PDT)): "Break down for Duke - Three Rivers/Live Oak"
- `corpus/farmer-d/logistics/644.` (Tue, 4 Jan 2000 03:38:00 -0800 (PST)): "Attached is the best available for December. I have split 3rd party noms and HPL noms."
- `corpus/farmer-d/logistics/740.` (Tue, 1 Feb 2000 04:37:00 -0800 (PST)): "Attached are the January numbers."
- `corpus/farmer-d/logistics/760.` (Mon, 7 Feb 2000 03:29:00 -0800 (PST)): "Attached are the month to date flow volumes."
- `corpus/farmer-d/logistics/860.` (Wed, 1 Mar 2000 03:16:00 -0800 (PST)): "Attached are the February preliminary numbers....."
- `corpus/farmer-d/logistics/1162.` (Wed, 31 May 2000 08:25:00 -0700 (PDT)): "The first report reflects buys/sells by HPL across all pipes for the entire month of May."
- `corpus/farmer-d/logistics/1217.` (Mon, 19 Jun 2000 07:15:00 -0700 (PDT)): "This is the correct spreadsheet for HL&P."
- `corpus/farmer-d/logistics/3221.` (Tue, 20 Nov 2001 17:48:09 -0800 (PST)): "Please pull your own meters out of this and confirm back to me by close of business Thursday."
- ... 2 more in out/data.json and on the dashboard

## 27. Prior month adjustment review

Analysts review and settle prior month adjustments and true-ups.

- Automation: Automatically list prior month adjustments with owners and status.
- Estimate: 7 dated messages / 8.0 months = 0.88/month; x 10 min x 0.8 / 60 = 0.1 h/month; x $85 = $8/month
- Seen 2001-02-27 to 2001-10-30 in 3 calendar months; 0 undated messages
- People: bill.williams@enron.com (6), darron.giron@enron.com (1)
- Stalls: 6 quotes show waiting, chasing or rework; 0 reply gaps in these threads, median None h, 0 over 48 h

Evidence:

- `corpus/giron-d/sent/185.` (Tue, 27 Feb 2001 04:54:00 -0800 (PST)): "Here are the PMA's for January and the remaining PMA's for 2000."
- `corpus/giron-d/sent/185.` (Tue, 27 Feb 2001 04:54:00 -0800 (PST)): "Darron, you might want to investigate this one further."
- `corpus/williams-w3/sent_items/134.` (Tue, 30 Oct 2001 17:46:12 -0800 (PST)): "I will, as usual, review each charge and determine its validity before anything hits these books."
- `corpus/williams-w3/sent_items/135.` (Tue, 30 Oct 2001 17:32:15 -0800 (PST)): "Just need to know why there will be a BOM charge of $5331.90? My impression is that this was totally trued up..."
- `corpus/williams-w3/sent_items/145.` (Mon, 29 Oct 2001 11:40:53 -0800 (PST)): "I have entered the following annuities to account for discrepancies incurred during the checkout process of February"
- `corpus/williams-w3/sent_items/419.` (Mon, 9 Jul 2001 14:09:27 -0700 (PDT)): "I will get back to you as soon as I hear from them, but at least we know now"
- `corpus/williams-w3/sent_items/424.` (Fri, 6 Jul 2001 16:01:44 -0700 (PDT)): "I am still having a problem with the WBOM $108,000 as you are aware."
- `corpus/williams-w3/sent_items/441.` (Tue, 3 Jul 2001 09:46:35 -0700 (PDT)): "Enpower and the inc sheet do not reflect this change."

## Processes seen but not ranked

- Expense and time report approvals: 17 messages over 6 calendar month(s); ranking needs >= 3 messages over >= 2 months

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
