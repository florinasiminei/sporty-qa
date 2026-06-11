import pytest

from clients.betting_api_client import BettingApiClient
from pages.bet_slip import BetSlip
from pages.matches_page import MatchesPage


@pytest.mark.ui
def test_user_can_place_valid_single_bet(driver, base_url, api_base_url, user_id):
    """Covers the main user journey from selecting odds to seeing a receipt."""
    BettingApiClient(api_base_url, user_id).reset_balance().raise_for_status()

    matches_page = MatchesPage(driver, base_url, user_id)
    bet_slip = BetSlip(driver)

    matches_page.open()
    matches_page.select_first_upcoming_home_win()

    bet_slip.enter_stake(10)
    bet_slip.place_bet()

    bet_slip.expect_confirmation()
