import allure


@allure.title("后台登录失败时应停留在登录页")
def test_login_fail(login_page, login_data):
    fail_data = login_data["fail"]

    login_page.open()
    login_page.login(fail_data["username"], fail_data["password"])
    login_page.assert_stay_on_login()
