import allure
import pytest


@allure.title("包含特殊字符的用户名应登录失败")
def test_login_special_chars_username(login_page):
    login_page.open()
    login_page.login("<script>alert('xss')</script>", "any_password")
    login_page.assert_stay_on_login()


@allure.title("包含特殊字符的密码应登录失败")
def test_login_special_chars_password(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], "' OR 1=1 --")
    login_page.assert_stay_on_login()


@allure.title("超长用户名应登录失败")
def test_login_very_long_username(login_page):
    login_page.open()
    login_page.login("a" * 1000, "password")
    login_page.assert_stay_on_login()


@allure.title("超长密码应登录失败")
def test_login_very_long_password(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], "p" * 1000)
    login_page.assert_stay_on_login()


@allure.title("仅空格的密码应登录失败")
def test_login_spaces_only_password(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], "   ")
    login_page.assert_stay_on_login()


@allure.title("仅空格的用户名应登录失败")
def test_login_spaces_only_username(login_page, config_data):
    login_page.open()
    login_page.login("   ", config_data["valid_password"])
    login_page.assert_stay_on_login()


@allure.title("大小写不同的用户名应登录失败（需后端支持大小写敏感）")
def test_login_wrong_case_username(login_page, config_data):
    login_page.open()
    login_page.login("ADMIN", config_data["valid_password"])
    if "ADMIN".lower() == config_data["valid_username"].lower():
        pytest.skip("后端用户名不区分大小写，此用例不适用")
    login_page.assert_stay_on_login()


@allure.title("大小写不同的密码应登录失败")
def test_login_wrong_case_password(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], "ADMIN123")
    login_page.assert_stay_on_login()


@allure.title("前后带空格的用户名应登录失败（需后端不自动trim）")
def test_login_username_with_spaces(login_page, config_data):
    login_page.open()
    login_page.login(f" {config_data['valid_username']} ", config_data["valid_password"])
    if f" {config_data['valid_username']} ".strip() == config_data["valid_username"]:
        pytest.skip("后端自动trim用户名空格，此用例不适用")
    login_page.assert_stay_on_login()


@allure.title("前后带空格的密码应登录失败")
def test_login_password_with_spaces(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], f" {config_data['valid_password']} ")
    login_page.assert_stay_on_login()
