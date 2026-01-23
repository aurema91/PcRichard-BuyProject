from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from Locators import PcRichBPLocators

class PcRichBPMethods:
    def __init__(self, driver):
        self.driver = driver
        self.locators = PcRichBPLocators

    def hover_over_menu(self):
        element = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(*PcRichBPLocators.shop_menu))
        ActionChains(self.driver).move_to_element(element).perform()

    def hover_over_video_games_toys_menu(self):
        element = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(*PcRichBPLocators.videoGames_toys_menu))
        ActionChains(self.driver).move_to_element(element).perform()

    def hover_over_gaming_accessories_menu(self):
        element = WebDriverWait(self.driver, 10).until(
            ec.visibility_of_element_located(*PcRichBPLocators.gaming_accessories_menu))
        ActionChains(self.driver).move_to_element(element).perform()

    def click_on_video_games_consoles_button(self):
        WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(*PcRichBPLocators.videoGamesConsoles_button)).click()

    def click_on_compare_physical_console_button(self):
        WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(*PcRichBPLocators.compare_physicalConsole_button)).click()

    def click_on_compare_digital_console_button(self):
        WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(*PcRichBPLocators.compare_digitalConsole_button)).click()

    def click_on_compare_ready_button(self):
        WebDriverWait(self.driver, 10).until(
            ec.element_to_be_clickable(*PcRichBPLocators.compareReady_button)).click()

    def is_digital_price_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                ec.presence_of_element_located(PcRichBPLocators.priceDigital_span))
            return True
        except TimeoutException:
            return False

    def is_physical_price_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                ec.presence_of_element_located(PcRichBPLocators.pricePhysical_span))
            return True
        except TimeoutException:
            return False