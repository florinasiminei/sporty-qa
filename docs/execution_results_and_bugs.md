# Execution Results and Bugs

Execution date: 2026-06-11

Environment used:

- Windows desktop
- Latest installed Chrome through Selenium WebDriver for the browser flow
- Python 3.14.3 with Pytest
- Direct API calls with `requests`

## Top 3 Scenario Execution

I rechecked the three highest-risk scenarios first. After that I used the same session for a short exploratory pass around payout, balance, receipt data, and reset behavior.

| Scenario | Result | Evidence |
| --- | --- | --- |
| TC-001 - Place a valid single bet | Pass | UI accepted a home-win selection with stake `10` and displayed a success receipt with a bet ID. Receipt sample: stake `EUR 10.00`, odds `2.20`, displayed potential payout `EUR 20.00`. |
| TC-002 - Reject invalid stake values in UI and API | Fail | `POST /api/place-bet` accepted `stake: -1`, returned `200`, and changed balance from `120` to `121`. See BUG-001. |
| TC-003 - Reject stake above available balance | Fail | After one `100` stake reduced balance to `20`, API accepted another `100` stake and changed balance to `-80`. See BUG-002. |

Current automated pytest result:

```text
1 passed, 1 failed
```


## Bugs

### BUG-001 - API accepts negative stake and places bet

- **Severity:** Critical
- **Area:** API validation / financial integrity
- **Steps to Reproduce:**
  1. Reset balance with `POST /api/reset-balance`.
  2. Get a valid match with `GET /api/matches`.
  3. Send `POST /api/place-bet` with a valid `matchId`, `selection: "HOME"`, and `stake: -1`.
- **Expected Result:** API rejects the request with `422` and does not change balance.
- **Actual Result:** API returns `200`, creates a successful bet, and returns a negative payout.
- **Business Impact:** A user could manipulate account balance or create invalid financial transactions.
- **Evidence:** Reproduced by `tests/api/test_place_bet_api.py` and direct API execution. Response sample: status `200`, stake `-1`, payout `-2.46`, response currency `USD`; balance moved from `120 EUR` to `121 EUR`.

### BUG-002 - API allows stake above available balance

- **Severity:** Critical
- **Area:** API validation / financial integrity
- **Steps to Reproduce:**
  1. Reset balance with `POST /api/reset-balance`.
  2. Place a valid bet with stake `100`.
  3. Confirm the remaining balance is below `100`.
  4. Send another `POST /api/place-bet` request for the same match with stake `100`.
- **Expected Result:** API rejects the second bet with `422` and persisted balance remains unchanged.
- **Actual Result:** API returns `200`, places the second bet, and allows a negative balance.
- **Business Impact:** Users can place bets without sufficient funds.
- **Evidence:** Reproduced with direct API calls during the execution pass. First `100` stake left balance at `20 EUR`; second `100` stake returned `200` and left balance at `-80 EUR`.

### BUG-003 - Successful place-bet API response returns USD instead of EUR

- **Severity:** High
- **Area:** API contract / currency consistency
- **Steps to Reproduce:**
  1. Reset balance.
  2. Place a valid single bet with stake `10`.
  3. Inspect the `POST /api/place-bet` response.
- **Expected Result:** Response currency is `"EUR"` per the feature specification.
- **Actual Result:** Response currency is `"USD"`.
- **Business Impact:** UI, reporting, or accounting consumers could display or process the wrong currency.
- **Evidence:** Observed in successful `POST /api/place-bet` responses during TC-002 and TC-003 checks.

### BUG-004 - UI potential payout is calculated incorrectly

- **Severity:** High
- **Area:** UI calculation / financial correctness
- **Steps to Reproduce:**
  1. Reset balance.
  2. Open the application with a valid `user-id`.
  3. Select an upcoming match outcome.
  4. Enter stake `10`.
  5. Compare displayed potential payout with `stake * selected odds`.
- **Expected Result:** Potential payout equals `stake * selected odds`.
- **Actual Result:** Displayed potential payout does not match the expected calculation.
- **Business Impact:** Users see misleading expected returns before confirming a bet.
- **Evidence:** Observed during the TC-001 browser flow. Receipt showed stake `EUR 10.00`, odds `2.20`, and potential payout `EUR 20.00`; expected payout is `EUR 22.00`.

### BUG-005 - UI balance does not update after placing a bet

- **Severity:** High
- **Area:** UI state / balance display
- **Steps to Reproduce:**
  1. Reset balance.
  2. Open the application with a valid `user-id`.
  3. Note the displayed balance.
  4. Place a valid single bet.
  5. Check the displayed balance after success.
- **Expected Result:** Balance updates immediately after the bet is placed.
- **Actual Result:** UI balance does not refresh after successful placement.
- **Business Impact:** Users may believe they still have more funds available than they actually do.
- **Evidence:** Observed during exploratory UI checks after successful placement.

### BUG-006 - Confirmation receipt reverses match team order

- **Severity:** Medium
- **Area:** UI receipt / bet confirmation accuracy
- **Steps to Reproduce:**
  1. Reset balance.
  2. Open the application with a valid `user-id`.
  3. Select the home outcome on a match card.
  4. Enter stake `10` and place the bet.
  5. Compare the receipt match value with the selected match card order.
- **Expected Result:** Receipt preserves home team first and away team second.
- **Actual Result:** Receipt displays the teams in reverse order.
- **Business Impact:** The receipt can appear to confirm a different event than the one selected.
- **Evidence:** Observed during exploratory UI checks. In the recheck flow, the receipt showed `Ajax vs PSV`; this should be compared against the selected match card order during a full manual pass.

### BUG-007 - Reset balance response does not match stored balance

- **Severity:** Medium
- **Area:** API consistency / test data setup
- **Steps to Reproduce:**
  1. Reset balance with `POST /api/reset-balance`.
  2. Note the response body balance and currency.
  3. Immediately call `GET /api/balance` for the same user.
- **Expected Result:** `GET /api/balance` returns the same balance and currency reported by reset.
- **Actual Result:** Reset response and persisted balance do not match.
- **Business Impact:** Test setup and user-facing balance state are ambiguous.
- **Evidence:** Observed with direct API calls during execution. `POST /api/reset-balance` returned `125.5 EUR`; immediate `GET /api/balance` returned `120 EUR`.
