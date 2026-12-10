# Daily Credit Report Distribution

*SOP drafted for opportunity #1: Daily credit report distribution (estimated 3.6 h/month, $306/month). Draft for review; bracketed [E#] marks point to the sources below.*

**Purpose**
Send the daily counterparty credit report to trading desks and book administrators on a fixed schedule, from one managed distribution list, with one consistent subject line.

**Owner:** [owner, currently Credit staff such as darron.giron@enron.com]
**Backup:** [backup person]
**Trigger:** Every [business day] by [deadline time].

**Why this is needed**
- The report is sent by hand under a dated subject line, such as "Credit Report--5/9/01" [E3]. Some days two reports go out in one batch, for example 5/9 and 5/8 sent at the same minute [E3][E4].
- Reports for earlier dates are sometimes sent late, for example the 4/02 report on 6 April [E13] and the 4/13 report on 16 April [E9].
- System issues have delayed distribution, and the sender had to apologize [E2].
- When the sender is out, recipients may miss reports, and the sender has to ask whether they received any [E1].
- Subject lines are not always the same format: "Credit Report -4/11/01" versus "Credit Report--4/12/01" [E11][E10].

**Steps**
1. Generate the report for [report date] from [source system].
2. Check that it is complete and that the report date matches the file.
3. Send it to the managed list [distribution list name]. Do not use individual addresses.
4. Use this subject line only: Credit Report--M/D/YY.
5. Put the counterparty action table (Counterparty, TAGG#, Action) in the body in the same layout every day [E11]. Attach [file] if needed.
6. Log the send time in [log location].

**Exceptions**
- System issue or late report: send a short note to the list with the expected time [E2]. Then send the report with its original report date in the subject.
- Owner absent: the backup sends the report. On return, the owner confirms that no dates were skipped [E1].
- Multiple dates sent together: send each date as a separate email with its own subject line [E3][E4].

**List maintenance**
The owner reviews list membership [monthly/quarterly]. New traders and book administrators are added to the list, not to individual sends.

**Next step**
Ask IT to schedule generation and send to [distribution list name] at [time], with an alert to the owner if the job fails.

## Sources

- **[E1]** `corpus/giron-d/sent/154.` (Mon, 19 Mar 2001 00:37:00 -0800 (PST), darron.giron@enron.com): "I don't know if you got any of these while I was out."
- **[E2]** `corpus/giron-d/sent/255.` (Mon, 5 Feb 2001 10:43:00 -0800 (PST), darron.giron@enron.com): "I apologize for the delay on the distribution, as we had systems issues."
- **[E3]** `corpus/giron-d/sent/10.` (Wed, 9 May 2001 06:37:00 -0700 (PDT), darron.giron@enron.com): "Credit Report--5/9/01"
- **[E4]** `corpus/giron-d/sent/11.` (Wed, 9 May 2001 06:37:00 -0700 (PDT), darron.giron@enron.com): "Credit Report--5/8/01"
- **[E5]** `corpus/giron-d/sent/16.` (Fri, 4 May 2001 03:17:00 -0700 (PDT), darron.giron@enron.com): "Credit Report--5/4/01"
- **[E6]** `corpus/giron-d/sent/19.` (Fri, 4 May 2001 01:22:00 -0700 (PDT), darron.giron@enron.com): "Credit Report--5/3/01"
- **[E7]** `corpus/giron-d/sent/24.` (Wed, 2 May 2001 02:41:00 -0700 (PDT), darron.giron@enron.com): "Subject: Credit Report--5/2/01"
- **[E8]** `corpus/giron-d/sent/31.` (Mon, 30 Apr 2001 04:35:00 -0700 (PDT), darron.giron@enron.com): "Subject: Credit Report--4/30/01"
- **[E9]** `corpus/giron-d/sent/67.` (Mon, 16 Apr 2001 02:27:00 -0700 (PDT), darron.giron@enron.com): "Subject: Credit Report--4/13/01"
- **[E10]** `corpus/giron-d/sent/70.` (Thu, 12 Apr 2001 03:02:00 -0700 (PDT), darron.giron@enron.com): "Subject: Credit Report--4/12/01"
- **[E11]** `corpus/giron-d/sent/75.` (Wed, 11 Apr 2001 02:11:00 -0700 (PDT), darron.giron@enron.com): "Counterparty TAGG# Action"
- **[E12]** `corpus/giron-d/sent/76.` (Tue, 10 Apr 2001 02:26:00 -0700 (PDT), darron.giron@enron.com): "Subject: Credit Report--4/10/01"
- **[E13]** `corpus/giron-d/sent/85.` (Fri, 6 Apr 2001 04:21:00 -0700 (PDT), darron.giron@enron.com): "Subject: Credit Report--4/02/01"
- **[E14]** `corpus/giron-d/sent/86.` (Fri, 6 Apr 2001 04:09:00 -0700 (PDT), darron.giron@enron.com): "Subject: Credit Report--4/6/01"
