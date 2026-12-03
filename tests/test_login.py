from playwright.sync_api import Page, expect
from models import User
from pages.register_page import RegisterPage
from pages.login_page import LoginPage


def test_new_user_can_register_logout_and_login(page: Page):
    user = User()
    register_page = RegisterPage(page)
    login_page = LoginPage(page)
    register_page.open()
    register_page.register_user(user)
    expect(page.get_by_text("Your account was created")).to_be_visible()
    login_page.logout()
    expect(login_page.login_button).to_be_visible()
    login_page.login(user)
    expect(login_page.logout_link).to_be_visible()
