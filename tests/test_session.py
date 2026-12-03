from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from models import User


def test_user_is_logged_in_after_registration(page: Page, registered_user: User):
    login_page = LoginPage(page)
    expect(login_page.logout_link).to_be_visible()

