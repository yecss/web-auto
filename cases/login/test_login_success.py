import allure
import pytest


@allure.title("后台登录成功后应跳转到后台首页")
def test_login_success(login_page, config_data):
    username = config_data.get("valid_username", "").strip()
    password = config_data.get("valid_password", "").strip()

    if not username or not password:
        pytest.skip("config/config.yaml 中未配置 valid_username 或 valid_password")

    login_page.open()
    login_page.login(username, password)
    login_page.assert_login_success()
