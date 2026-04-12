import pytest
from selenium import webdriver
from pages.urbanroutespages import UrbanRoutesPage
from data import URBAN_ROUTES_URL

class TestUrbanRoutes:

    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get(URBAN_ROUTES_URL)
        self.page = UrbanRoutesPage(self.driver)

    def teardown_method(self):
        self.driver.quit()

    def test_set_route(self):
        self.page.set_route()
        assert self.page.is_route_filled()

    def test_select_plan(self):
        self.page.set_route()
        self.page.select_plan()

    def test_fill_phone_number(self):
        self.page.set_route()
        self.page.select_plan()
        self.page.fill_phone()
        assert self.page.is_phone_filled()

    def test_fill_card(self):
        self.page.set_route()
        self.page.select_plan()
        self.page.fill_phone()
        self.page.fill_card()
        assert self.page.is_card_filled()

    def test_comment_for_driver(self):
        self.page.set_route()
        self.page.select_plan()
        self.page.fill_phone()
        self.page.add_comment_for_driver()

    def test_order_blanket_and_handkerchiefs(self):
        self.page.set_route()
        self.page.select_plan()
        self.page.fill_phone()
        self.page.request_blanket()

    def test_order_2_ice_creams(self):
        self.page.set_route()
        self.page.select_plan()
        self.page.fill_phone()
        self.page.order_ice_cream(2)

    def test_car_search_model_appears(self):
        self.page.set_route()
        self.page.select_plan()
        self.page.fill_phone()
        self.page.fill_card()
        self.page.place_order()
        assert self.page.is_car_model_visible()
