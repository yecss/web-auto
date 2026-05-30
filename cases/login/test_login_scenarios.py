import allure
import pytest


@allure.title("连续多次登录失败后应仍停留在登录页")
def test_multiple_failed_logins(login_page, login_data):
    fail_data = login_data["fail"]

    login_page.open()
    for i in range(5):
        with allure.step(f"第 {i + 1} 次失败登录"):
            login_page.login(fail_data["username"], fail_data["password"])
            login_page.assert_stay_on_login()


@allure.title("登录失败后再次输入正确凭据应能登录成功")
def test_login_fail_then_success(login_page, login_data, config_data):
    fail_data = login_data["fail"]
    username = config_data.get("valid_username", "").strip()
    password = config_data.get("valid_password", "").strip()

    if not username or not password:
        pytest.skip("config/config.yaml 中未配置 valid_username 或 valid_password")

    login_page.open()

    with allure.step("先尝试错误的登录"):
        login_page.login(fail_data["username"], fail_data["password"])
        login_page.assert_stay_on_login()

    with allure.step("使用正确的凭据重新登录"):
        login_page.login(username, password)
        login_page.assert_login_success()


@allure.title("输入部分用户名后直接登录应失败")
def test_login_partial_username(login_page, config_data):
    login_page.open()
    login_page.login("adm", config_data["valid_password"])
    login_page.assert_stay_on_login()


@allure.title("输入错误但格式正确的用户名应失败")
def test_login_wrong_username_correct_format(login_page):
    login_page.open()
    login_page.login("administrator", "admin123")
    login_page.assert_stay_on_login()


@allure.title("正确用户名但密码少一位应失败")
def test_login_password_one_char_short(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], config_data["valid_password"][:-1])
    login_page.assert_stay_on_login()


@allure.title("正确用户名但密码多一位应失败")
def test_login_password_one_char_extra(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], config_data["valid_password"] + "x")
    login_page.assert_stay_on_login()
