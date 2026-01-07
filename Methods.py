from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from Locators import PcRichBPLocators

class PcRichBPMethods:
    def __init__(self, driver):
        self.driver = driver
        self.locators = PcRichBPLocators

    def hover_over_menu(self):
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(*PcRichBPLocators.shop_menu))
        self.driver.move_to_element(*PcRichBPLocators.shop_menu)

    def hover_over_video_games_toys_menu(self):
        WebDriverWait(self.driver, 2).until(
            ec.visibility_of_element_located(*PcRichBPLocators.videoGames_toys_menu))
        self.driver.move_to_element(*PcRichBPLocators.videoGames_toys_menu)

    def hover_over_gaming_accessories_menu(self):
        WebDriverWait(self.driver, 2).until(
            ec.visibility_of_element_located(*PcRichBPLocators.gaming_accessories_menu))
        self.driver.move_to_element(*PcRichBPLocators.gaming_accessories_menu)

    def click_on_video_games_consoles_button(self):
        WebDriverWait(self.driver, 2).until(
            ec.visibility_of_element_located(*PcRichBPLocators.videoGamesConsoles_button))
        self.driver.move_to_element(*PcRichBPLocators.videoGamesConsoles_button).click()

    def click_on_compare_physical_console_button(self):
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(*PcRichBPLocators.compare_physicalConsole_button))
        self.driver.move_to_element(*PcRichBPLocators.compare_physicalConsole_button).click()

    def click_on_compare_digital_console_button(self):
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(*PcRichBPLocators.compare_digitalConsole_button))
        self.driver.move_to_element(*PcRichBPLocators.compare_digitalConsole_button).click()

    def click_on_compare_ready_button(self):
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(*PcRichBPLocators.compareReady_button))
        self.driver.move_to_element(*PcRichBPLocators.compareReady_button).click()

    def digital_price_displayed(self):
        try:
            WebDriverWait(self.driver, 5).until(
                ec.presence_of_element_located(PcRichBPLocators.priceDigital_span))
            return True
        except:
            return False

    def physical_price_displayed(self):
        try:
            WebDriverWait(self.driver, 5).until(
                ec.presence_of_element_located(PcRichBPLocators.pricePhysical_span))
            return True
        except:
            return False