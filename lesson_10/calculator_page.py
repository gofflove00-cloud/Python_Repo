from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    """Page Object для страницы медленного калькулятора."""

    URL = (
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "slow-calculator.html"
    )
    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        """Инициализирует страницу калькулятора и объект ожидания."""
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> None:
        """Открывает страницу калькулятора в браузере."""
        self.driver.get(self.URL)

    def set_delay(self, seconds: int) -> None:
        """Устанавливает задержку вычисления в секундах."""
        delay_field = self.wait.until(
            EC.visibility_of_element_located(self.DELAY_INPUT)
        )
        delay_field.clear()
        delay_field.send_keys(str(seconds))

    def click_button(self, button_text: str) -> None:
        """Нажимает на кнопку калькулятора с заданным текстом."""
        locator = (By.XPATH, f"//span[text()='{button_text}']")
        button = self.wait.until(EC.element_to_be_clickable(locator))
        button.click()

    def get_result(self, expected_result: str) -> str:
        """Ожидает появления ожидаемого результата и возвращает его текст."""
        self.wait.until(
            EC.text_to_be_present_in_element(
                self.SCREEN, str(expected_result)
            )
        )
        return self.driver.find_element(*self.SCREEN).text
