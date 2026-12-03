import pytest
from playwright.sync_api import Page
from models import User
from pages.register_page import RegisterPage


@pytest.fixture
def registered_user(page: Page) -> User:
    user = User()
    register_page = RegisterPage(page)
    register_page.open()
    register_page.register_user(user)
    return user