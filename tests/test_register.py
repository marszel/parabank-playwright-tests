from playwright.sync_api import Page, expect
from models import User
from pages.register_page import RegisterPage


def test_new_user_can_register(page: Page):
    register_page = RegisterPage(page)
    register_page.open()
    user = User()
    register_page.register_user(user)
    expect(page.get_by_text("Your account was created")).to_be_visible()