from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    DEFAULT_TIMEOUT = 10

    def __init__(self, driver):
        self.driver = driver

    # Получить текущий URL
    def get_current_url(self):
        return self.driver.current_url

    # Ожидание отображения локатора
    def find_and_wait_locator(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    # Ожидание присутствия локатора в DOM
    def wait_for_element_located(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    # Ожидание, пока URL текущей вкладки не станет равен ожидаемому
    def wait_for_url_to_be(self, expected_url, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.url_to_be(expected_url)
        )

    # Клик по кнопке
    def click_button(self, locator):
        self.find_and_wait_locator(locator).click()

    # Заполнение формы
    def send_keys_to_field(self, locator, text):
        self.find_and_wait_locator(locator).send_keys(text)

    # Получить текст элемента
    def get_text_locator(self, locator):
        return self.find_and_wait_locator(locator).text

    # Скролл к нужному элементу
    def scroll_to_locator(self, locator):
        element = self.find_and_wait_locator(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    # Переход на новую вкладку браузера
    def go_to_new_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

    def check_element(self, locator):
        return self.find_and_wait_locator(locator).is_displayed()