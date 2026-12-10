# Daily Congestion Revenue Reconciliation Checklist

*CHECKLIST drafted for opportunity #5: Congestion and ISO settlement reporting (estimated 0.9 h/month, $76/month). Draft for review; bracketed [E#] marks point to the sources below.*

**Purpose:** Reconcile congestion revenue and ISO settlements each morning against the CAISO finals, so gaps are caught before the numbers go to Risk.
**Owner:** [owner]  **Run by:** [time] each business day

**Why this exists**
- Congestion hours and volumes are recorded in the inc sheet [E14], and settlement is done each morning from the inc sheet or CAPS [E11].
- Awards from the CAISO have appeared in CAPS finals but not in the inc sheet [E6].
- A flash report has been missing congestion revenue for an hour (HE 7, 10 MW at $99.00) [E9].
- Published prices have not always matched our bids, even though the MWs were awarded [E3][E5].
- ISO true-up information has reached Risk incompletely [E8].

**Daily steps**
- [ ] Open the inc sheet for [date] and list every congestion relief hour and volume [E14].
- [ ] Pull the CAISO finals from CAPS for the same date [E11].
- [ ] Compare line by line. Flag any award in CAPS that is not in the inc sheet (for example, wheels) [E6].
- [ ] Compare the flash report to CAPS hour by hour. Flag any missing hour [E9].
- [ ] For each awarded bid, check the published price against our submitted bid price. Flag mismatches [E3][E5].
- [ ] Check that the total at the bottom of the sheet includes all lines [E2].
- [ ] Confirm that Hour-Ahead congestion charges or revenues are allocated to the [group] [E13].
- [ ] Check master file values against the intended values, and correct any that are wrong [E7].
- [ ] Send the reconciled total and the list of flagged items to [recipients].

**Monthly steps**
- [ ] When the CAISO posts settlement figures (for example, CERS monthly settlement notices) [E10], compare them to our booked revenue and expenses.
- [ ] Send the true-up variance and its explanation to Risk, and confirm receipt [E8].

**Exceptions**
- If the CAISO published price does not match our bid, or the ISO cannot read our bids [E4], send the dispute to [CAISO contact] with the date, hour, MW, bid price and published price. Keep a log of open disputes: [log location].
- If a gap is larger than [threshold], escalate to [owner] the same day.

## Sources

- **[E1]** `corpus/williams-w3/sent_items/17.` (Fri, 18 Jan 2002 19:30:42 -0800 (PST), bill.williams@enron.com): "SPS HAS MANAGED TO OVER SCHEDULE BY 100MW PER HOUR ON PEAK HOURS SUNDAY 1/20 AT PV THEIR EDDY/PV SWAP WITH EPE."
- **[E2]** `corpus/williams-w3/sent_items/89.` (Thu, 15 Nov 2001 03:44:22 -0800 (PST), bill.williams@enron.com): "You should find probably another $60,000 maybe $70,000 at the bottom of the sheet."
- **[E3]** `corpus/williams-w3/sent_items/117.` (Mon, 5 Nov 2001 15:48:45 -0800 (PST), bill.williams@enron.com): "Basically, we were awarded mw's on a congestion management schedule and the published prices did not match our bids."
- **[E4]** `corpus/williams-w3/sent_items/159.` (Mon, 22 Oct 2001 10:52:45 -0700 (PDT), bill.williams@enron.com): "The CISO is again having difficulties reading our bids. They have been working on this for a week."
- **[E5]** `corpus/williams-w3/sent_items/169.` (Thu, 18 Oct 2001 12:41:54 -0700 (PDT), bill.williams@enron.com): "I am concerned that our bids to relieve congestion were awarded but that the respective dollar value for those bids was incorrect."
- **[E6]** `corpus/williams-w3/sent_items/194.` (Mon, 8 Oct 2001 14:02:43 -0700 (PDT), bill.williams@enron.com): "We had two wheels that were not in the inc sheet but were awarded by the CAISO and are in finals in CAPS."
- **[E7]** `corpus/williams-w3/sent_items/234.` (Tue, 18 Sep 2001 18:51:58 -0700 (PDT), bill.williams@enron.com): "It still is in the master file at 87.92. I will follow-up and make sure that it is changed to 80."
- **[E8]** `corpus/williams-w3/sent_items/266.` (Wed, 5 Sep 2001 10:00:49 -0700 (PDT), bill.williams@enron.com): "the only ISO true-up information Risk received was regarding our July variance of $86,743."
- **[E9]** `corpus/williams-w3/sent_items/302.` (Wed, 15 Aug 2001 09:05:51 -0700 (PDT), bill.williams@enron.com): "We are missing the congestion revenue from HE 7 on Saturday morning (10 mws at $99.00) in the flash we received yesterday."
- **[E10]** `corpus/williams-w3/inbox/3.` (Wed, 6 Feb 2002 21:03:56 -0800 (PST), crcommunications@caiso.com): "The attached document contains the CERS January Settlement figures:"
- **[E11]** `corpus/williams-w3/sent_items/96.` (Tue, 13 Nov 2001 19:35:19 -0800 (PST), bill.williams@enron.com): "Please use the inc sheet or CAPS to settle in the morning."
- **[E12]** `corpus/williams-w3/sent_items/191.` (Mon, 8 Oct 2001 17:26:16 -0700 (PDT), bill.williams@enron.com): "EPMI makes a forward deal with Duke to provide its "obligation" for A/S."
- **[E13]** `corpus/williams-w3/sent_items/270.` (Thu, 30 Aug 2001 13:20:08 -0700 (PDT), bill.williams@enron.com): "please allocate all Hour-Ahead Congestion charges or revenues to the ECTRT group."
- **[E14]** `corpus/williams-w3/sent_items/300.` (Thu, 16 Aug 2001 11:29:34 -0700 (PDT), bill.williams@enron.com): "We relieved congestion this morning (08/16/01). The hours and volumes are in the inc sheet."
