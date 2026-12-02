from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    """Page Object для страницы корзины покупок."""

    CART_ITEMS = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу корзины."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_cart_items(self) -> list[str]:
        """Возвращает список названий всех товаров в корзине."""
        elements = self.wait.until(
            EC.visibility_of_all_elements_located(self.CART_ITEMS)
        )
        return [el.text for el in elements]

    def click_checkout(self) -> None:
        """Нажимает на кнопку перехода к оформлению заказа."""
        checkout_btn = self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        )
        checkout_btn.click()
