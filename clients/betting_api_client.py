import requests


class BettingApiClient:
    def __init__(self, base_url: str, user_id: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"x-user-id": user_id})

    def get_matches(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/matches", timeout=10)

    def place_bet(self, payload: dict) -> requests.Response:
        return self.session.post(f"{self.base_url}/place-bet", json=payload, timeout=10)

    def reset_balance(self) -> requests.Response:
        return self.session.post(f"{self.base_url}/reset-balance", timeout=10)

    def get_balance(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/balance", timeout=10)
