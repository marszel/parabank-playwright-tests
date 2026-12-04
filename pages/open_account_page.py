from playwright.sync_api import Page, expect


class OpenAccountPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.open_account_link = page.get_by_role("link", name="Open New Account")
        self.account_type_select = page.locator("#type")
        self.open_account_button = page.get_by_role("button", name="Open New Account")
        self.success_heading = page.get_by_role("heading", name="Account Opened!")
        self.account_overview = page.get_by_role("link", name="Accounts Overview")
        self.new_account_id = page.locator("#newAccountId")
        self.from_account_select = page.locator("#fromAccountId")

    # account_type "0" - checking, "1" - savings
    def open_account(self, account_type: str) -> None:
        self.open_account_link.click()
        self.account_type_select.select_option(account_type)
        expect(self.from_account_select.locator("option").first).to_be_attached()
        self.open_account_button.click()