from playwright.sync_api import expect


class Loginpage:
    def __init__(self, page):
        self.page = page
        self.username = page.locator("#customer_email")
        self.password = page.locator("#customer_password")
        self.login = page.locator("input[type='submit'][value='Sign In']")
        self.message = page.get_by_text("Incorrect email or password.")

    def launch_url(self):
        self.page.goto("https://sauce-demo.myshopify.com/account/login")
        expect(self.page).to_have_url("https://sauce-demo.myshopify.com/account/login")

    def enter_username(self,username):
        self.username.fill(username)

    def enter_password(self, password):
        self.password.fill(password)

    def validate_login(self):
        self.login.click()

    def check_error_message(self):
        expect(self.message).not_to_be_visible()