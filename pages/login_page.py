from playwright.sync_api import Page
from models import User
from config import BASE_URL


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.username = page.locator("input[name=\"username\"]")
        self.password = page.locator("input[name=\"password\"]")
        self.login_button = page.get_by_role("button", name="Log In")
        self.logout_link = page.get_by_role("link", name="Log Out")

    def open(self) -> None:
        self.page.goto(BASE_URL)

    def login(self, user: User) -> None:
        self.username.fill(user.username)
        self.password.fill(user.password)
        self.login_button.click()

    def logout(self) -> None:
        self.logout_link.click()