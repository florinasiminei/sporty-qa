import pytest

from clients.betting_api_client import BettingApiClient


def _first_match(client: BettingApiClient) -> dict:
    response = client.get_matches()
    response.raise_for_status()
    return response.json()[0]


@pytest.mark.api
def test_place_bet_rejects_negative_stake(api_base_url, user_id):
    """Covers backend stake validation, which should protect the balance even without the UI."""
    client = BettingApiClient(api_base_url, user_id)
    client.reset_balance().raise_for_status()

    balance_response = client.get_balance()
    balance_response.raise_for_status()
    starting_balance = balance_response.json()["balance"]

    match = _first_match(client)
    payload = {
        "matchId": match["id"],
        "selection": "HOME",
        "stake": -1,
    }

    response = client.place_bet(payload)

    assert response.status_code == 422
    body = response.json()
    assert body["error"] == "invalid_stake_min"

    unchanged_balance_response = client.get_balance()
    unchanged_balance_response.raise_for_status()
    assert unchanged_balance_response.json()["balance"] == pytest.approx(starting_balance)
