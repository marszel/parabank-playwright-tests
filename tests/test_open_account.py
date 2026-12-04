import pytest
from playwright.sync_api import Page, expect
from pages.open_account_page import OpenAccountPage
from models import User


@pytest.mark.parametrize("account_type, expected_type", [
    ("0", "CHECKING"),
    ("1", "SAVINGS")
])
def test_user_creates_any_type_bank_account(page: Page, registered_user: User, account_type: str, expected_type: str):
    open_account = OpenAccountPage(page)
    open_account.open_account(account_type)
    expect(open_account.success_heading).to_be_visible()
    account_id = open_account.new_account_id.inner_text()
    open_account.account_overview.click()
    page.get_by_role("link", name=account_id, exact=True).click()
    expect(page.get_by_role("cell", name=expected_type)).to_be_visible()
