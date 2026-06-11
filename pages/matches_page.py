from urllib.parse import urlencode

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class MatchesPage:
    def __init__(self, driver, base_url: str, user_id: str) -> None:
        self.driver = driver
        self.base_url = base_url
        self.user_id = user_id
        self.wait = WebDriverWait(driver, 10)

    def open(self) -> None:
        self.driver.get(f"{self.base_url}?{urlencode({'user-id': self.user_id})}")

    def select_first_upcoming_odds(self, position: int) -> None:
        selection = self.wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"(//div[contains(@class, 'matchCard')][.//*[normalize-space()='UPCOMING']]"
                    f"//button[contains(@class, 'oddsButton')])[{position}]",
                )
            )
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", selection)
        self.wait.until(EC.element_to_be_clickable(selection)).click()

    def select_first_upcoming_home_win(self) -> None:
        self.select_first_upcoming_odds(1)
