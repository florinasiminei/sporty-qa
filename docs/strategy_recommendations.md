# Strategy and Recommendations

## How I Approached It

I started from the biggest risk in this feature: money. For a betting flow, the most important questions are whether the user can place a normal bet, whether invalid stakes are rejected, and whether balance and payout values stay correct.

The assignment asked for two automated tests, so I did not try to turn the whole test plan into automation. I picked one UI test for confidence in the main journey and one API test for a backend rule that should never depend on the browser.

## Automation Selection

| Test | Why This Test |
| --- | --- |
| E2E UI valid single bet | This proves the main path works from the user's point of view: open the app, select odds, enter stake, place the bet, and see a receipt. |
| API negative stake validation | This checks a financial rule at the service layer. The UI can help the user, but the API still needs to reject bad input directly. |

## What I Left Manual

- Full stake boundary matrix: I would automate this later, but first the backend validation defects need to be fixed. Otherwise a large set of failing tests would not add much new information.
- Payout, receipt details, and balance refresh: I checked these manually because they are important, but several related defects already showed up during exploration.
- Filters and error-modal retry behavior: useful coverage, but lower priority than financial validation for this first pass.

## Recommendations

- Fix API financial validation first: reject negative stakes, stakes above balance, invalid precision, and invalid selections in `POST /api/place-bet`.
- Add stable `data-testid` selectors. The current CSS class selectors work, but they are more fragile than test-specific selectors.
- Add deterministic test data controls for balance, matches, odds, and error simulation.
- Run a small smoke suite in CI first, then expand API contract tests once the current validation and currency issues are fixed.

## Interview Notes

The main explanation I would give is: I intentionally kept the automation narrow. The UI test proves the feature can be used, and the API test targets the highest-risk rule because backend validation is the last line of defense. The other issues are documented as bugs and manual findings rather than automated immediately, because the assignment asks for focus and because several product defects would make a larger suite noisy.
