from playwright.sync_api import Page, expect
from pages.open_account_page import OpenAccountPage
from models import User


def test_user_creates_checking_bank_account(page: Page, registered_user: User):
    open_account = OpenAccountPage(page)
    open_account.open_account("0")
    expect(open_account.success_heading).to_be_visible()
    account_id = open_account.new_account_id.inner_text()
    open_account.account_overview.click()
    page.get_by_role("link", name=account_id, exact=True).click()
    expect(page.get_by_role("cell", name="CHECKING")).to_be_visible()

def test_user_creates_savings_bank_account(page: Page, registered_user: User):
    open_account = OpenAccountPage(page)
    open_account.open_account("1")
    expect(open_account.success_heading).to_be_visible()
    account_id = open_account.new_account_id.inner_text()
    open_account.account_overview.click()
    page.get_by_role("link", name=account_id, exact=True).click()
    expect(page.get_by_role("cell", name="SAVINGS")).to_be_visible()
