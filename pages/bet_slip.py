from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BetSlip:
    def __init__(self, driver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_stake(self, amount: int | float | str) -> None:
        stake_input = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".stakeInput"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", stake_input)
        self.wait.until(EC.visibility_of(stake_input))
        stake_input.clear()
        stake_input.send_keys(str(amount))

    def place_bet(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".placeBetButton"))
        ).click()

    def expect_confirmation(self) -> None:
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(., 'Bet Placed Successfully') and contains(., 'Bet ID')]")
            )
        )
