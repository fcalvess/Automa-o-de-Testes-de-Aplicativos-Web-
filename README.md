# 🤖 Sprint 7 — Introduction to Test Automation

## 🧪 Project Overview

This sprint introduces test automation for the Urban Routes application using Python.

The main goal is to prepare the project structure, helper functions, constants, and test scaffolding that will be used to implement real automated tests with Selenium in Sprint 8.

---

## 🎯 Sprint Objectives

- Create helper files (`helpers.py`, `data.py`)
- Define test data constants
- Build test class structure in `main.py`
- Validate Urban Routes server availability
- Prepare base structure for Selenium test automation

---

## 📂 Project Structure

### `helpers.py`
Contains helper functions provided for the project.  
⚠️ This file should not be modified.

---

### `data.py`
Contains test data constants used across test cases:

```python id="data_constants"
URBAN_ROUTES_URL = ''

ADDRESS_FROM = 'East 2nd Street, 601'
ADDRESS_TO = '1300 1st St'
PHONE_NUMBER = '+1 123 123 12 12'
CARD_NUMBER = '1234 5678 9100'
CARD_CODE = '1111'
MESSAGE_FOR_DRIVER = 'Stop at the juice bar'

class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Connected to Urban Routes server")
        else:
            print("Unable to connect to Urban Routes. Please ensure the server is running.")

    def test_set_route(self):
        # To be implemented in Sprint 8
        pass

    def test_select_plan(self):
        # To be implemented in Sprint 8
        pass

    def test_fill_phone_number(self):
        # To be implemented in Sprint 8
        pass

    def test_fill_card(self):
        # To be implemented in Sprint 8
        pass

    def test_comment_for_driver(self):
        # To be implemented in Sprint 8
        pass

    def test_order_blanket_and_handkerchiefs(self):
        # To be implemented in Sprint 8
        pass

    def test_order_two_ice_creams(self):
        for _ in range(2):
            # To be implemented in Sprint 8
            pass

    def test_car_search_model_appears(self):
        # To be implemented in Sprint 8
        pass

✅ Conclusion

Sprint 7 has been successfully completed with the project structure, constants, and test scaffolding ready for Sprint 8.

This setup prepares the foundation for implementing full Selenium-based test automation.
