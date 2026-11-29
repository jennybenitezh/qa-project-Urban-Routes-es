from selenium import webdriver
from selenium.webdriver.chrome.options import Options

import data
from pages import UrbanRoutesPage


class TestUrbanRoutes:
    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(5)

    def teardown_method(self):
        if self.driver:
            self.driver.quit()

    def test_1_set_route(self):
        page = UrbanRoutesPage(self.driver)
        page.open_home()
        page.set_route(data.address_from, data.address_to)
        assert page.get_from() == data.address_from
        assert page.get_to() == data.address_to

    def test_2_select_comfort_tariff(self):
        page = UrbanRoutesPage(self.driver)
        page.open_home()
        page.set_route(data.address_from, data.address_to)
        page.click_call_taxi()
        page.select_comfort_tariff()
        assert "active" in page.get_comfort_tariff_class()

    def test_3_fill_phone_number(self):
        page = UrbanRoutesPage(self.driver)
        page.prepare_comfort_screen()
        page.fill_phone_number(data.phone_number)
        assert data.phone_number in page.get_phone_number_text()

    def test_4_add_credit_card(self):
        page = UrbanRoutesPage(self.driver)
        page.prepare_comfort_screen()
        page.add_credit_card(data.card_number, data.card_code)
        assert "Tarjeta" in page.get_payment_method_text()

    def test_5_set_driver_comment(self):
        page = UrbanRoutesPage(self.driver)
        page.prepare_comfort_screen()
        page.set_driver_comment(data.message_for_driver)
        assert page.get_driver_comment() == data.message_for_driver

    def test_6_request_blanket_and_tissues(self):
        page = UrbanRoutesPage(self.driver)
        page.prepare_comfort_screen()
        page.request_blanket_and_tissues()
        assert page.is_blanket_selected()

    def test_7_add_ice_creams(self):
        page = UrbanRoutesPage(self.driver)
        page.prepare_comfort_screen()
        page.add_ice_creams(2)
        assert page.get_ice_cream_count() == "2"

    def test_8_search_taxi_modal(self):
        page = UrbanRoutesPage(self.driver)
        page.prepare_comfort_screen()
        page.fill_phone_number(data.phone_number)
        page.start_taxi_search()
        assert page.is_car_search_modal_displayed()

    def test_9_wait_for_driver_info(self):
        page = UrbanRoutesPage(self.driver)
        page.prepare_comfort_screen()
        page.fill_phone_number(data.phone_number)
        page.start_taxi_search()
        header_text = page.wait_for_driver_info(timeout=75)
        assert len(header_text) > 0