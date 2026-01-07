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

    def test_digital_price_is_displayed(self):
        self.PcRichBPMethods.digital_price_displayed()
        assert self.PcRichBPMethods.digital_price_displayed() is True

    def test_physical_price_is_displayed(self):
        self.PcRichBPMethods.physical_price_displayed()
        assert self.PcRichBPMethods.physical_price_displayed() is True

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()