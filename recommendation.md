# Product Recommendation: Zepto — Fix the "my item was wrong and nobody resolved it" experience

## 1. Summary
Across 2,861 Zepto Play Store reviews from November 2026, 26% are about refunds and customer support, and 91% of those are 1-star. That theme has nearly three times the pain score of any other and appears in 41% of all 1-star reviews. It stayed at about 25–26% of reviews in every full week of the month, so it is a steady problem and not a one-week spike. Reading the reviews shows the complaint is less about the original mistake (a missing, damaged or expired item) than about what happens after: claims rejected, no human reachable, and no clear resolution. I recommend a one-tap, photo-based item-issue flow with instant decisions on small claims, a visible refund tracker, and a human escalation option. The primary metric is the share of item-issue claims resolved in one contact, with repeat orders after a claim as the retention check.

## 2. What I analyzed
- **App:** Zepto, Google Play, India, English-language reviews
- **Sample:** 4,999 reviews dated 1–30 Nov 2026, as returned by the scraper → 2,861 after removing duplicates and reviews under 15 characters
- **Method:** keyword theme tagging (5 themes), a pain score per theme, a weekly trend check, then manual reading of sample reviews and a second-pass keyword breakdown of the refund/support reviews (`refund_subthemes.py`)

## 3. Key findings

| Theme | Reviews | % of reviews | Avg rating | Pain score* |
|---|---|---|---|---|
| **Refunds / support** | 742 | 25.9% | 1.24 | **2,792** |
| Product quality | 260 | 9.1% | 1.13 | 1,005 |
| Fees / pricing | 382 | 13.4% | 2.66 | 894 |
| Missing / wrong items | 203 | 7.1% | 1.08 | 796 |
| Delivery delay | 199 | 7.0% | 1.36 | 724 |

*Pain score = mentions × (5 − average rating). It is a rough ranking aid, not a measure of business impact. Reviews can belong to more than one theme.

- Refunds/support is about 2.8x the next theme on pain score (2,792 vs 1,005), and 675 of the 1,654 one-star reviews (41%) mention it.
- **It is persistent.** In the four full 7-day windows from 1 to 28 Nov, the theme made up 25.4%, 26.2%, 25.4% and 26.1% of reviews (`charts/04_top_theme_trend.png`).
- Inside the 742 refund/support reviews (keyword-based, so approximate and overlapping):
  - about a third (247) start with an item problem: missing, wrong, damaged or expired
  - about a fifth (140) describe a refund or return being denied or rejected
  - about a fifth (138) say nobody responded or they could not reach a human
  - about 8% (58) mention photo or video proof or the open-box rule
  - few (25, 3%) are explicitly about a delayed refund
- This points at the resolution process, not only item accuracy. Fixing deliveries alone would not remove most of these complaints.

**Voice of the user** (short quotes from real reviews):
- "Another day, another missing item from Zepto."
- "one item was missing. But I was refuced to get a refund."
- "Whenever I ask Zepto to return an expired product, they don’t respond properly."

## 4. The problem I chose and why
- **Who:** customers who receive a missing, wrong, damaged or expired item and try to get it resolved
- **Problem:** the resolution experience is slow, opaque and sometimes feels unfair, which turns a fixable mistake into a 1-star review and probably a lost customer
- **Why this one:** highest frequency and a very low average rating (1.24), present in 41% of all 1-star reviews, steady every week, and addressable through product and policy changes
- **What I'm deliberately NOT solving first:**
  - *Fees / pricing* (13.4%, avg 2.66): users are less angry than in the refund theme, and fee changes are a revenue lever with larger business trade-offs. One pattern stands out: 123 reviews mention the handling fee, often saying the app advertises "zero" handling fees but charges ₹13. That is worth a separate study on pricing transparency.
  - *Product quality* (9.1%, second on pain score): mostly a supply chain and dark-store operations problem, harder to fix through the app.
  - *Delivery delay and missing items on their own*: each is about 7% of reviews, and the refund flow covers what happens after a missing item.

## 5. Proposed solution
A faster, more transparent item-issue flow, shown in `wireframes/proposed_fix_wireframe.png`:
1. **One-tap report** right after delivery: items are pre-filled from the order, the user picks a reason and adds a photo. No chat or typing.
2. **Instant decision on small, clear claims**: low-value claims with a clear photo are approved immediately, with a choice of wallet credit (instant) or original payment. Larger or unclear claims go to a human review with a stated time limit.
3. **Honest refund tracker**: the app shows each stage and an expected date, and only says "completed" once the money has actually been sent, with a reference ID.
4. **Human escalation**: a visible "Talk to a human" option when a claim is rejected or overdue.

**MVP scope (v1):**
- [ ] Item-level issue report with photo upload
- [ ] Auto-approval rule for claims under a set order value
- [ ] Refund status tracker with a real expected date
- [ ] Human escalation when a claim is rejected or overdue

**Out of scope for v1:** changes to the open-box policy, fee changes, delivery-time promises, and regional-language support flows.

## 6. How I'd measure success
- **Primary metric:** share of item-issue claims resolved with one contact and no follow-up
- **Supporting metrics:** time from claim to money received; support contacts per claim; share of one-star reviews that mention refund or support (41% in November, my baseline from reviews)
- **Retention check:** repeat orders within 14 days among users who raised a claim, compared with a control group
- **Guardrail metrics:** refund cost as a share of order value, and fraudulent or repeat-claim rate
- **Test plan:** A/B test on a slice of users for a few weeks. Measure baselines first and set targets after, since I do not have Zepto's internal data.

## 7. Risks and trade-offs
| Risk | Mitigation |
|---|---|
| Auto-approval invites refund abuse | Cap by order value, limit claims per user, require photo, flag repeat claimers for review |
| Higher refund cost | Test on small claims first and track refund cost as a share of order value |
| Photo proof can be unclear or faked | Use human review for unclear cases and for high-value claims |
| Ops teams must handle more reviews quickly | Start with a limited slice and prioritize by order value |

## 8. Limitations of this analysis
- **Review bias:** unhappy users post reviews more, so this is not a representative sample. The average rating in my sample is 2.51, far below the store rating a third-party tracker showed (about 4.6, not re-verified), so I treat the data as a map of complaints and not as a measure of overall satisfaction.
- **One month, one country, one store, English reviews.** Hindi and Hinglish reviews are not well captured by my keywords.
- **Keyword tagging is approximate.** About 53% of cleaned reviews matched none of the 5 themes. Most are short positive reviews, but 603 one-star reviews (36% of all 1-star) were unmatched, covering generic complaints, location and login problems, and fraud accusations. A different theme set could surface other problems.
- **Sub-theme shares overlap** and come from keyword rules that I checked by reading samples.
- **Reviews show what, not why.** I do not know Zepto's real policies, costs or refund rates, so the solution is a hypothesis to test.

## 9. Next steps
1. Interview 5–8 users who had a refund issue to understand why the process feels unfair.
2. Add an "app / login / location" theme and rerun, to see whether the unmatched 1-star reviews change the ranking.
3. Quantify cost and abuse risk with ops data, then define the A/B test.
