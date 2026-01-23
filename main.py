from selenium import webdriver
from Methods import PcRichBPMethods
import Url

class TestPcRichBuyP:

    driver = None

    @classmethod
    def setup_class(cls):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("perfLoggingPrefs", {'enableNetwork': True, 'enablePage': True})
        chrome_options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.driver.get(Url.url)
        cls.PcRichBPMethods = PcRichBPMethods(cls.driver)

    def test_is_prices_displayed(self):
        self.PcRichBPMethods.hover_over_menu()
        self.PcRichBPMethods.hover_over_video_games_toys_menu()
        self.PcRichBPMethods.hover_over_gaming_accessories_menu()
        self.PcRichBPMethods.click_on_video_games_consoles_button()
        self.PcRichBPMethods.click_on_compare_physical_console_button()
        self.PcRichBPMethods.click_on_compare_digital_console_button()
        self.PcRichBPMethods.click_on_compare_ready_button()
        assert self.PcRichBPMethods.is_physical_price_displayed() == True
        assert self.PcRichBPMethods.is_digital_price_displayed() == True


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()