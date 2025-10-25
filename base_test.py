import unittest
from appium import webdriver
from appium.options.android import UiAutomator2Options as Options

class BaseTest(unittest.TestCase):
    def setUp(self):
        """Configurações do ambiente de teste Appium"""
        options = Options()
        options.platform_name = 'Android'
        options.device_name = 'emulator-5554'
        options.app_package = 'protect.budgetwatch'
        options.automation_name = 'UiAutomator2'
        options.app_activity = '.MainActivity'

        # Conexão com o Appium Server
        self.driver = webdriver.Remote('http://127.0.0.1:4723', options=options)
        self.driver.implicitly_wait(10)

    def tearDown(self):
        """Fecha o app e encerra o driver"""
        self.driver.quit()
