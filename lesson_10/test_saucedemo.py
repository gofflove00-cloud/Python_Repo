import allure
from selenium import webdriver

try:
    from lesson_10.cart_page import CartPage
    from lesson_10.checkout_page import CheckoutPage
    from lesson_10.inventory_page import InventoryPage
    from lesson_10.login_page import LoginPage
except ModuleNotFoundError:
    from cart_page import CartPage
    from checkout_page import CheckoutPage
    from inventory_page import InventoryPage
    from login_page import LoginPage


@allure.title("Оформление заказа в интернет-магазине SauceDemo")
@allure.description(
    "Тест проверяет авторизацию, добавление 3 товаров в корзину, "
    "оформление заказа и корректность итоговой суммы ($58.29)."
)
@allure.feature("Оформление заказа")
@allure.severity(allure.severity_level.BLOCKER)
def test_saucedemo_checkout() -> None:
    with allure.step("Запустить браузер Firefox"):
        driver = webdriver.Firefox()
        driver.maximize_window()

        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

    with allure.step("Открыть сайт магазина и авторизоваться"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    items_to_buy = [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Onesie",
    ]
    with allure.step("Добавить выбранные товары в корзину"):
        for item in items_to_buy:
            inventory_page.add_item_to_cart(item)

    with allure.step("Перейти в корзину и проверить список товаров"):
        inventory_page.go_to_cart()
        assert cart_page.get_cart_items() == items_to_buy, (
            "Список товаров в корзине не совпадает с добавленными"
        )

    with allure.step("Нажать Checkout и заполнить данные покупателя"):
        cart_page.click_checkout()
        checkout_page.fill_shipping_info("Иван", "Петров", "123456")

    with allure.step("Получить итоговую стоимость и закрыть браузер"):
        total_price = checkout_page.get_total_price()
        driver.quit()

    with allure.step("Проверить, что итоговая сумма равна $58.29"):
        assert total_price == "$58.29", (
            f"Ожидалась сумма '$58.29', но получили '{total_price}'"
        )
