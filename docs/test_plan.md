# Test Plan

## Scope

I focused on the Single Bet Placement flow for desktop web. The feature spec limits the scope to football, upcoming matches, and single bets, so I treated live betting, accumulators, other sports, and mobile UX as out of scope.

My priority was money movement first: stake validation, balance handling, payout calculation, and the final receipt. Those are the areas where a small defect can become a real customer or business risk.

## Prioritized Scenarios

| ID and Title | Priority | Risk Rationale | Steps | Expected Result |
| --- | --- | --- | --- | --- |
| TC-001 - Place a valid single bet | Critical | This is the main user journey. If this breaks, users cannot place bets at all. | Open the app with a valid `user-id`.<br>Select an upcoming football match outcome.<br>Enter a valid stake such as `10`.<br>Click Place Bet. | Bet is accepted. A receipt shows bet ID, match, selection, stake, odds, potential payout, timestamp, and EUR currency. The active selection is cleared after closing the receipt. |
| TC-002 - Reject invalid stake values in UI and API | Critical | Stake validation protects the balance and must be enforced by the backend, not only by the UI. | Try missing, non-numeric, negative, below-minimum, over-maximum, and more-than-2-decimal stakes through the UI and `POST /api/place-bet`. | Placement is blocked or rejected with clear validation. No bet is created and balance is unchanged. |
| TC-003 - Reject stake above available balance | Critical | Users must not be able to create negative balances. | Reset balance.<br>Place or attempt a bet with stake greater than the current balance through UI and API. | UI shows insufficient balance. API returns semantic validation failure and persisted balance remains unchanged. |
| TC-004 - Calculate payout and balance correctly | High | The user needs to trust the money shown before and after placement. | Record starting balance and selected odds.<br>Enter a stake.<br>Compare displayed payout with `stake * odds`.<br>Place the bet and compare remaining balance with `starting balance - stake`. | Potential payout and remaining balance are correct in UI, receipt, and API response. |
| TC-005 - Keep only one active selection | Medium | The feature supports single bets only; multiple active selections would create accumulator-like behavior. | Select outcome `1` for one match.<br>Select outcome `X` or `2` for another match. | The latest selection replaces the previous one in the bet slip. Only one odds button appears selected. |
| TC-006 - Validate date and odds filters | Medium | Filters affect event discovery and can hide or show incorrect betting options. | Apply a single-day date filter.<br>Apply an inclusive date range.<br>Apply valid odds min/max.<br>Apply invalid odds min greater than max. | Matching events are filtered inclusively. Invalid odds ranges are rejected with clear feedback. |

## Out of Scope For This Plan

- Live betting.
- Multi-bets or accumulators.
- Other sports.
- Mobile-specific UX.
