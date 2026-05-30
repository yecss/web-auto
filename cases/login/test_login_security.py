import allure


@allure.title("使用SQL注入用户名应登录失败")
def test_login_sql_injection_username(login_page):
    login_page.open()
    login_page.login("' OR '1'='1", "any_password")
    login_page.assert_stay_on_login()


@allure.title("使用SQL注入密码应登录失败")
def test_login_sql_injection_password(login_page, config_data):
    login_page.open()
    login_page.login(config_data["valid_username"], "' OR '1'='1")
    login_page.assert_stay_on_login()


@allure.title("使用XSS攻击脚本应登录失败")
def test_login_xss_attack(login_page):
    login_page.open()
    login_page.login("<script>alert('xss')</script>", "password")
    login_page.assert_stay_on_login()
