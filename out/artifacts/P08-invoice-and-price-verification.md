# Invoice-to-Deal-Ticket Verification Checklist

*CHECKLIST drafted for opportunity #4: Invoice and price verification (estimated 0.9 h/month, $76/month). Draft for review; bracketed [E#] marks point to the sources below.*

**Purpose:** Check every counterparty invoice against the deal ticket before payment or dispute, so price, volume and missing-deal problems are caught once and logged in one place.

**Owner:** [settlements analyst]  **Run:** each time an invoice arrives, and again at month-end close for [month].

**Why this is needed (from past cases)**
- Counterparties invoice deals we cannot find in the system [E4][E5].
- Prices differ between the invoice and Sitara, for example 5.25 on the invoice against 5.20 in Sitara [E14].
- Sitara has sometimes held two different prices for the same day [E9].
- Invoices have gone unpaid for months [E2][E3].
- Disputes sit unanswered when no one owns the follow-up [E8][E11].

**A. Before matching**
- [ ] Record counterparty, invoice number, delivery month and deal number: [fill in]
- [ ] Confirm the deal exists in the deal system. If not, send it to the deal's trader or originator to enter or confirm: [name]. A missing sales draft is a common cause of stuck invoices [E7].

**B. Match each invoice line to the deal ticket**
- [ ] Price: invoice [price] vs ticket [price]. Note any difference.
- [ ] Volume and dates: invoice [volume, date range] vs ticket [volume, date range]. Partial-month volumes at a different price need a separate check [E12].
- [ ] Fees or deductions that the deal requires, such as an origination fee, are applied [E1].
- [ ] Only one price exists for each day in the system [E9].

**C. If everything matches**
- [ ] Mark verified and pass to payment on [date].
- [ ] Check that earlier months from this counterparty are paid [E2][E3].

**D. If there is a mismatch**
- [ ] Email the counterparty and the deal owner with: deal number, invoice value, ticket value, and the correction you need.
- [ ] When the correct price is confirmed, ask for a corrected invoice [E13].
- [ ] Correct the deal system if our ticket was wrong, and tell anyone waiting on the fix [E6].
- [ ] Log the dispute in [tracker] with the owner and a follow-up date of [date].
- [ ] If there is no reply by the follow-up date, escalate to [manager] rather than waiting [E8][E11].

**E. Close**
- [ ] Dispute resolved, system updated, invoice paid or credited: [date and initials]

## Sources

- **[E1]** `corpus/farmer-d/logistics/28.` (Wed, 31 Oct 2001 12:50:34 -0800 (PST), d..winfree@enron.com): "As I mentioned to you yesterday, it still looks like the volumes for gas delivered to TX GLO do not have Linda Robert's origination fee deducted."
- **[E2]** `corpus/farmer-d/logistics/29.` (Wed, 31 Oct 2001 11:51:29 -0800 (PST), megan.parker@enron.com): "I received an invoice from Four Square Gas Company today for May 2001 gas that was never paid."
- **[E3]** `corpus/farmer-d/logistics/41.` (Thu, 18 Oct 2001 14:49:47 -0700 (PDT), antoinette.beale@enron.com): "Currently, the August invoices have not been paid."
- **[E4]** `corpus/farmer-d/logistics/67.` (Tue, 4 Sep 2001 12:13:24 -0700 (PDT), megan.parker@enron.com): "ENA was invoiced by Coral Energy for two deals on Tejas for June 2001 that I do not see in the system."
- **[E5]** `corpus/farmer-d/logistics/72.` (Tue, 21 Aug 2001 06:42:09 -0700 (PDT), joy.werner@enron.com): "We are not able to find out July deal for TGLO in the system."
- **[E6]** `corpus/farmer-d/logistics/74.` (Fri, 17 Aug 2001 12:54:45 -0700 (PDT), valerie.vela@enron.com): "Please notify me when these changes have been made. Thanks!"
- **[E7]** `corpus/farmer-d/logistics/98.` (Fri, 13 Jul 2001 07:13:03 -0700 (PDT), tnray@aep.com): "there is no sales draft in Unify for this sale. Please advise if the 360"
- **[E8]** `corpus/farmer-d/logistics/99.` (Mon, 9 Jul 2001 08:38:26 -0700 (PDT), l..hernandez@enron.com): "I have not received a response from you regarding the pricing discrepancies on these deals."
- **[E9]** `corpus/farmer-d/logistics/106.` (Mon, 25 Jun 2001 12:56:01 -0700 (PDT), aepin@aep.com): "Sitara has two different prices for May 31,2001 causing a problem."
- **[E10]** `corpus/farmer-d/logistics/110.` (Thu, 21 Jun 2001 09:27:54 -0700 (PDT), l..hernandez@enron.com): "The customer is showing a pricing difference according to what we have in Sitara."
- **[E11]** `corpus/farmer-d/logistics/111.` (Wed, 20 Jun 2001 14:08:16 -0700 (PDT), l..hernandez@enron.com): "I've called Gary Lamphier, but no response and Client Services needs to get an answer."
- **[E12]** `corpus/farmer-d/logistics/119.` (Mon, 11 Jun 2001 13:58:56 -0700 (PDT), megan.parker@enron.com): "They sent me an invoice for 40,000 from the 24th to the 31st at $3.975."
- **[E13]** `corpus/farmer-d/logistics/124.` (Thu, 24 May 2001 13:21:36 -0700 (PDT), tess.ray@enron.com): "Mary - Confirmed $5.30 price per correct deal for cowtrap & will send corrected invoice to you via e-mail for this."
- **[E14]** `corpus/farmer-d/logistics/133.` (Tue, 22 May 2001 14:09:22 -0700 (PDT), megan.parker@enron.com): "DEFS says the price on 4/4 should be 5.25 and we have 5.20 in Sitara."
