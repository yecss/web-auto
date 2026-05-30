import allure


@allure.title("用户名为空时应停留在登录页")
def test_login_empty_username(login_page, config_data):
    login_page.open()
    login_page.login("", config_data["valid_password"])
    login_page.assert_stay_on_login()


@allure.title("密码为空时应停留在登录页")
def test_login_empty_password(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], "")
    login_page.assert_stay_on_login()


@allure.title("用户名和密码均为空时应停留在登录页")
def test_login_empty_both_fields(login_page):
    login_page.open()
    login_page.login("", "")
    login_page.assert_stay_on_login()
