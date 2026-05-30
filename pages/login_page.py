from __future__ import annotations

from pages.base_page import BasePage


class LoginPage(BasePage):
    username_input = 'input[name="user"]'
    password_input = 'input[name="pwd"]'
    submit_button = 'button[type="submit"]'

    def __init__(self, page, config: dict):
        super().__init__(page=page, timeout=config.get("timeout", 10000))
        self.config = config
        self.login_url = config["admin_login_url"]
        self.success_path = config.get("success_path", "/admin/index")

    def open(self) -> None:
        self.goto(self.login_url)
        self.wait_visible(self.username_input)

    def login(self, username: str, password: str) -> None:
        self.fill(self.username_input, username)
        self.fill(self.password_input, password)
        self.click(self.submit_button)

    def assert_login_success(self) -> None:
        self.wait_url(f"**{self.success_path}")
        assert self.success_path in self.page.url

    def assert_stay_on_login(self) -> None:
        self.page.wait_for_timeout(1000)
        assert "/admin/login" in self.page.url

    def get_error_message(self) -> str:
        return self.locator_text(".error-message")
