from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import *


class UrbanRoutesPage:

    IFRAME = (By.TAG_NAME, "iframe")

    FROM_INPUT = (By.XPATH, '(//input[@type="text"])[1]')
    TO_INPUT = (By.XPATH, '(//input[@type="text"])[2]')

    FLASH_PLAN = (By.XPATH, '(//div[contains(@class,"tariff")])[1]')
    COMFORT_PLAN = (By.XPATH, '(//div[contains(@class,"tariff")])[2]')

    PHONE_INPUT = (By.XPATH, '//input[@type="tel"]')

    CARD_INPUT = (By.XPATH, '(//input[@type="text"])[3]')
    CARD_CODE_INPUT = (By.XPATH, '//input[@type="password"]')

    COMMENT_INPUT = (By.TAG_NAME, "textarea")

    BLANKET_CHECKBOX = (By.XPATH, '//input[@type="checkbox"]')
    ICE_CREAM_PLUS = (By.XPATH, '//button[contains(text(), "+")]')

    ORDER_BUTTON = (By.XPATH, '//button[contains(text(),"Pedir")]')

    CAR_MODEL = (By.XPATH, '//div[contains(@class,"car")]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        self._switch_to_iframe()

    def _switch_to_iframe(self):
        iframe = self.wait.until(EC.presence_of_element_located(self.IFRAME))
        self.driver.switch_to.frame(iframe)

    # ===== AÇÕES =====

    def set_route(self):
        self.wait.until(EC.element_to_be_clickable(self.FROM_INPUT)).send_keys(ADDRESS_FROM)
        self.wait.until(EC.element_to_be_clickable(self.TO_INPUT)).send_keys(ADDRESS_TO)

    def select_plan(self):
        self.wait.until(EC.element_to_be_clickable(self.FLASH_PLAN)).click()
        self.wait.until(EC.element_to_be_clickable(self.COMFORT_PLAN)).click()

    def fill_phone(self):
        self.wait.until(EC.visibility_of_element_located(self.PHONE_INPUT)).send_keys(PHONE_NUMBER)

    def fill_card(self):
        self.wait.until(EC.visibility_of_element_located(self.CARD_INPUT)).send_keys(CARD_NUMBER)
        self.wait.until(EC.visibility_of_element_located(self.CARD_CODE_INPUT)).send_keys(CARD_CODE)

    def add_comment(self):
        self.wait.until(EC.visibility_of_element_located(self.COMMENT_INPUT)).send_keys(MESSAGE_FOR_DRIVER)

    def order_blanket(self):
        self.wait.until(EC.element_to_be_clickable(self.BLANKET_CHECKBOX)).click()

    def order_ice_cream(self, count):
        for _ in range(count):
            self.wait.until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS)).click()

    def place_order(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_BUTTON)).click()

    # ===== ASSERT =====

    def is_car_model_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CAR_MODEL)
        ).is_displayed()
