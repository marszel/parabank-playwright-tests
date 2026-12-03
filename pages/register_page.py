from playwright.sync_api import Page
from models import User

URL = "https://parabank.parasoft.com/parabank/index.htm"


class RegisterPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.first_name = page.locator("[id=\"customer.firstName\"]")
        self.last_name = page.locator("[id=\"customer.lastName\"]")
        self.address_street = page.locator("[id=\"customer.address.street\"]")
        self.address_city = page.locator("[id=\"customer.address.city\"]")
        self.address_state = page.locator("[id=\"customer.address.state\"]")
        self.zip_code = page.locator("[id=\"customer.address.zipCode\"]")
        self.phone_number = page.locator("[id=\"customer.phoneNumber\"]")
        self.ssn = page.locator("[id=\"customer.ssn\"]")
        self.username = page.locator("[id=\"customer.username\"]")
        self.password = page.locator("[id=\"customer.password\"]")
        self.repeat_password = page.locator("#repeatedPassword")
        self.register_link = page.get_by_role("link", name="Register")
        self.register_button = page.get_by_role("button", name="Register")

    def open(self) -> None:
        self.page.goto(URL)
        self.register_link.click()

    def register_user(self, user: User) -> None:
        self.first_name.fill(user.first_name)
        self.last_name.fill(user.last_name)
        self.address_street.fill(user.address_street)
        self.address_city.fill(user.address_city)
        self.address_state.fill(user.address_state)
        self.zip_code.fill(user.zip_code)
        self.phone_number.fill(user.phone_number)
        self.ssn.fill(user.ssn)
        self.username.fill(user.username)
        self.password.fill(user.password)
        self.repeat_password.fill(user.password)
        self.register_button.click()