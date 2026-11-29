from selenium.common.exceptions import TimeoutException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

import data
from helpers import retrieve_phone_code


class UrbanRoutesPage:

    # LOCALIZADORES

    FROM_INPUT = (By.ID, "from")
    TO_INPUT = (By.ID, "to")
    PHONE_INPUT = (By.ID, "phone")
    PHONE_CODE_INPUT = (By.ID, "code")
    COMMENT_INPUT = (By.ID, "comment")

    CALL_TAXI_BUTTON = (By.CLASS_NAME, "button")
    PHONE_NUMBER_FIELD = (By.CLASS_NAME, "np-button")
    ADD_CARD_OPTION = (By.CLASS_NAME, "pp-plus")
    ICE_CREAM_VALUE = (By.CLASS_NAME, "counter-value")
    CAR_SEARCH_MODAL = (By.CLASS_NAME, "order-body")

    COMFORT_TARIFF_CARD = (
        By.XPATH,
        "//div[@class='tcard-title' and text()='Comfort']/.."
    )

    PHONE_CONFIRM_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Confirmar')]"
    )

    CARD_LINK_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Agregar') or contains(text(), 'Link')]"
    )

    REQUIREMENTS_HEADER = (
        By.XPATH,
        "//*[contains(text(), 'Requisitos del pedido')]"
    )

    CALL_TAXI_ROUND_BUTTON = (
        By.CSS_SELECTOR,
        "button.button.round"
    )

    TARIFF_PICKER = (
        By.CSS_SELECTOR,
        ".tariff-picker.shown"
    )

    PHONE_NEXT_BUTTON = (
        By.CSS_SELECTOR,
        ".full"
    )

    PAYMENT_METHOD_FIELD = (
        By.CSS_SELECTOR,
        ".pp-button"
    )

    CARD_NUMBER_INPUT = (
        By.CSS_SELECTOR,
        ".card-number input"
    )

    CARD_CVV_INPUT = (
        By.CSS_SELECTOR,
        ".card-second-row input"
    )

    CLOSE_PAYMENT_MODAL_BUTTON = (
        By.CSS_SELECTOR,
        ".payment-picker .close-button"
    )

    BLANKET_SWITCH = (
        By.CSS_SELECTOR,
        ".switch input[type='checkbox'], input.switch-input"
    )

    ICE_CREAM_PLUS = (
        By.CSS_SELECTOR,
        ".counter-plus"
    )

    SEARCH_TAXI_BUTTON = (
        By.CSS_SELECTOR,
        ".smart-button"
    )

    DRIVER_INFO_HEADER = (
        By.CSS_SELECTOR,
        ".order-header-title"
    )

    ORDER_MODAL_FALLBACK = (
        By.CSS_SELECTOR,
        ".order, [class*='order-body']"
    )

    # INICIALIZACIÓN

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # RUTA

    def open_home(self):
        self.driver.get(data.urban_routes_url)

    def set_route(self, from_address: str, to_address: str):
        from_el = self.wait.until(
            EC.visibility_of_element_located(self.FROM_INPUT)
        )
        from_el.clear()
        from_el.send_keys(from_address)

        to_el = self.wait.until(
            EC.visibility_of_element_located(self.TO_INPUT)
        )
        to_el.clear()
        to_el.send_keys(to_address)

    def click_call_taxi(self):
        self.wait.until(
            lambda d: len(d.find_elements(*self.TARIFF_PICKER)) > 0
            or any(
                btn.is_displayed() and btn.is_enabled()
                for btn in d.find_elements(*self.CALL_TAXI_ROUND_BUTTON)
            )
        )

        if len(self.driver.find_elements(*self.TARIFF_PICKER)) == 0:
            for btn in self.driver.find_elements(*self.CALL_TAXI_ROUND_BUTTON):
                if btn.is_displayed() and btn.is_enabled():
                    btn.click()
                    break

    def select_comfort_tariff(self):
        comfort = self.wait.until(
            EC.element_to_be_clickable(self.COMFORT_TARIFF_CARD)
        )
        comfort.click()

    def prepare_comfort_screen(self):
        self.open_home()
        self.set_route(data.address_from, data.address_to)
        self.click_call_taxi()
        self.select_comfort_tariff()

    # REQUISITOS DEL PEDIDO

    def open_requirements_if_needed(self):
        if len(self.driver.find_elements(*self.BLANKET_SWITCH)) == 0:
            headers = self.driver.find_elements(*self.REQUIREMENTS_HEADER)

            for el in headers:
                if el.is_displayed():
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView(true);", el
                    )
                    self.driver.execute_script(
                        "arguments[0].click();", el
                    )
                    break

    # TELÉFONO

    def fill_phone_number(self, phone_number: str):
        self.wait.until(
            EC.element_to_be_clickable(self.PHONE_NUMBER_FIELD)
        ).click()

        phone_input = self.wait.until(
            EC.visibility_of_element_located(self.PHONE_INPUT)
        )
        phone_input.clear()
        phone_input.send_keys(phone_number)

        self.wait.until(
            EC.element_to_be_clickable(self.PHONE_NEXT_BUTTON)
        ).click()

        code = retrieve_phone_code(self.driver)

        code_input = self.wait.until(
            EC.visibility_of_element_located(self.PHONE_CODE_INPUT)
        )
        code_input.send_keys(code)

        self.wait.until(
            EC.element_to_be_clickable(self.PHONE_CONFIRM_BUTTON)
        ).click()

    # TARJETA BANCARIA

    def add_credit_card(self, card_number: str, cvv: str):
        self.wait.until(
            EC.element_to_be_clickable(self.PAYMENT_METHOD_FIELD)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.ADD_CARD_OPTION)
        ).click()

        card_input = self.wait.until(
            EC.visibility_of_element_located(self.CARD_NUMBER_INPUT)
        )
        card_input.clear()
        card_input.send_keys(card_number)

        cvv_input = self.wait.until(
            EC.visibility_of_element_located(self.CARD_CVV_INPUT)
        )
        cvv_input.clear()
        cvv_input.send_keys(cvv)
        cvv_input.send_keys(Keys.TAB)

        link_btn = self.wait.until(
            EC.element_to_be_clickable(self.CARD_LINK_BUTTON)
        )
        link_btn.click()

        try:
            close_btn = WebDriverWait(self.driver, 4).until(
                EC.element_to_be_clickable(
                    self.CLOSE_PAYMENT_MODAL_BUTTON
                )
            )
            close_btn.click()

        except TimeoutException:
            pass

    # COMENTARIO AL CONDUCTOR

    def set_driver_comment(self, comment: str):
        comment_field = self.wait.until(
            EC.visibility_of_element_located(self.COMMENT_INPUT)
        )
        comment_field.clear()
        comment_field.send_keys(comment)

    # MANTA Y PAÑUELOS

    def request_blanket_and_tissues(self):
        self.open_requirements_if_needed()

        switch_el = self.wait.until(
            EC.presence_of_element_located(self.BLANKET_SWITCH)
        )

        if not switch_el.is_selected():
            self.driver.execute_script(
                "arguments[0].click();", switch_el
            )

    # HELADOS

    def add_ice_creams(self, count: int):
        self.open_requirements_if_needed()

        plus_buttons = self.wait.until(
            EC.presence_of_all_elements_located(self.ICE_CREAM_PLUS)
        )

        ice_cream_plus = plus_buttons[0]

        for _ in range(count):
            self.driver.execute_script(
                "arguments[0].click();", ice_cream_plus
            )

    # BÚSQUEDA DEL TAXI

    def start_taxi_search(self):
        search_btn = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_TAXI_BUTTON)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            search_btn
        )

        search_btn = self.wait.until(
            EC.element_to_be_clickable(self.SEARCH_TAXI_BUTTON)
        )

        search_btn.click()

        try:
            WebDriverWait(self.driver, 25).until(
                lambda d: any(
                    el.is_displayed()
                    for loc in (
                        self.CAR_SEARCH_MODAL,
                        self.ORDER_MODAL_FALLBACK
                    )
                    for el in d.find_elements(*loc)
                )
            )

        except TimeoutException:
            print("No apareció el modal de búsqueda.")
            print("URL:", self.driver.current_url)

            print(
                "Botones encontrados:",
                len(self.driver.find_elements(*self.SEARCH_TAXI_BUTTON))
            )

            print(
                "Modal encontrado:",
                len(self.driver.find_elements(*self.CAR_SEARCH_MODAL))
            )

            self.driver.save_screenshot("error_busqueda_taxi.png")
            raise

    # INFORMACIÓN DEL CONDUCTOR

    def wait_for_driver_info(self, timeout: int = 75):
        long_wait = WebDriverWait(self.driver, timeout)

        def get_driver_text(driver):
            selectors = [
                self.DRIVER_INFO_HEADER,
                (By.CSS_SELECTOR, ".order-header"),
                (By.CSS_SELECTOR, "[class*='order-header']"),
                self.CAR_SEARCH_MODAL,
                (By.CSS_SELECTOR, "[class*='order']")
            ]

            for locator in selectors:
                elements = driver.find_elements(*locator)

                for el in elements:
                    if el.is_displayed():
                        text = " ".join(el.text.split())

                        if text:
                            lower_text = text.lower()

                            if (
                                "buscando" not in lower_text
                                and "buscar" not in lower_text
                            ) or any(
                                word in lower_text
                                for word in (
                                    "conductor",
                                    "min",
                                    "lleg",
                                    "patente",
                                    "matrícula"
                                )
                            ):
                                return text

            return False

        try:
            return long_wait.until(get_driver_text)

        except TimeoutException:
            print("No apareció la información del conductor.")

            for locator in (
                self.DRIVER_INFO_HEADER,
                (By.CSS_SELECTOR, ".order-header"),
                self.CAR_SEARCH_MODAL
            ):
                for el in self.driver.find_elements(*locator):
                    if el.is_displayed():
                        text = " ".join(el.text.split())

                        if text:
                            return text

            return ""

    # MÉTODOS DE CONSULTA PARA LAS VALIDACIONES

    def get_from(self) -> str:
        return self.driver.find_element(
            *self.FROM_INPUT
        ).get_attribute("value")

    def get_to(self) -> str:
        return self.driver.find_element(
            *self.TO_INPUT
        ).get_attribute("value")

    def get_comfort_tariff_class(self) -> str:
        return self.driver.find_element(
            *self.COMFORT_TARIFF_CARD
        ).get_attribute("class")

    def get_phone_number_text(self) -> str:
        return self.driver.find_element(
            *self.PHONE_NUMBER_FIELD
        ).text

    def get_payment_method_text(self) -> str:
        return self.driver.find_element(
            *self.PAYMENT_METHOD_FIELD
        ).text

    def get_driver_comment(self) -> str:
        return self.driver.find_element(
            *self.COMMENT_INPUT
        ).get_attribute("value")

    def is_blanket_selected(self) -> bool:
        return self.driver.find_element(
            *self.BLANKET_SWITCH
        ).is_selected()

    def get_ice_cream_count(self) -> str:
        return self.driver.find_element(
            *self.ICE_CREAM_VALUE
        ).text

    def is_car_search_modal_displayed(self) -> bool:
        for locator in (
            self.CAR_SEARCH_MODAL,
            self.ORDER_MODAL_FALLBACK
        ):
            for el in self.driver.find_elements(*locator):
                if el.is_displayed():
                    return True

        return False