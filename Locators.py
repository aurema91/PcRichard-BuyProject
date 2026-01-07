from selenium.webdriver.common.by import By

class PcRichBPLocators:
    shop_menu = (By.XPATH, '//*[@id="category-shop"]')

    videoGames_toys_menu = (By.XPATH, '//*[@id="link-lg-001-009"]')

    gaming_accessories_menu = (By.XPATH, '//*[@id="menulink-lg-001-009-007"]')

    videoGamesConsoles_button = (By.XPATH, '//*[@id="001-009-007-008"]')

    compare_physicalConsole_button = (By.XPATH, '//*[@id="product-search-results"]/div[1]/div[2]/div[2]/div[2]/div/div/div[2]/div[6]/div/div/label')

    compare_digitalConsole_button = (By.XPATH, '//*[@id="product-search-results"]/div[1]/div[2]/div[2]/div[8]/div/div/div[2]/div[6]/div/div/label')

    compareReady_button = (By.XPATH, '//*[@id="maincontent"]/div[4]/div/div/form/div/div[2]/button')

    priceDigital_span = (By.XPATH, '//*[@id="maincontent"]/div[3]/div[2]/table[1]/thead/tr/td[2]/div[1]/div/div/div[2]/div[4]/div/div/span/span[1]/span')

    pricePhysical_span = (By.XPATH, '//*[@id="maincontent"]/div[3]/div[2]/table[1]/thead/tr/td[3]/div[1]/div/div/div[2]/div[4]/div/div/span/span[1]/span')

    shopNowDigital_button = (By.XPATH, '//*[@id="maincontent"]/div[3]/div[2]/table[1]/thead/tr/td[2]/div[2]/div[1]/button')

    shopNowPhysical_button = (By.XPATH, '//*[@id="maincontent"]/div[3]/div[2]/table[1]/thead/tr/td[3]/div[2]/div[1]/button')