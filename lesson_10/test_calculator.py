import allure
from selenium import webdriver

try:
    from lesson_10.calculator_page import CalculatorPage
except ModuleNotFoundError:
    from calculator_page import CalculatorPage


@allure.title("Проверка сложения в медленном калькуляторе")
@allure.description(
    "Тест устанавливает задержку вычисления, складывает 7 и 8 "
    "и проверяет отображение результата 15 с помощью явного ожидания."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_slow_calculator() -> None:
    with allure.step("Инициализировать драйвер Chrome и открыть окно"):
        driver = webdriver.Chrome()
        driver.maximize_window()
        calculator = CalculatorPage(driver, timeout=10)

    try:
        with allure.step("Открыть страницу калькулятора"):
            calculator.open()

        with allure.step("Установить задержку вычисления 2 секунды"):
            calculator.set_delay(2)

        with allure.step("Нажать последовательно кнопки: 7, +, 8, ="):
            for button in ["7", "+", "8", "="]:
                calculator.click_button(button)

        with allure.step("Дождаться результата '15' и проверить его"):
            result = calculator.get_result(expected_result="15")
            assert result == "15", (
                f"Ожидался результат '15', но получили '{result}'"
            )
    finally:
        with allure.step("Закрыть браузер"):
            driver.quit()
