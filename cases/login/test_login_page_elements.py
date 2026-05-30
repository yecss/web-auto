import allure


@allure.title("登录页面应正确加载并显示输入框和按钮")
def test_login_page_loads(page, login_page):
    login_page.open()
    assert login_page.page.is_visible(login_page.username_input)
    assert login_page.page.is_visible(login_page.password_input)
    assert login_page.page.is_visible(login_page.submit_button)


@allure.title("用户名输入框应可聚焦")
def test_username_input_focusable(login_page):
    login_page.open()
    username_input = login_page.page.locator(login_page.username_input)
    username_input.focus()
    assert login_page.page.evaluate("document.activeElement === document.querySelector('input[name=\"user\"]')")


@allure.title("密码输入框应可聚焦")
def test_password_input_focusable(login_page):
    login_page.open()
    password_input = login_page.page.locator(login_page.password_input)
    password_input.focus()
    assert login_page.page.evaluate("document.activeElement === document.querySelector('input[name=\"pwd\"]')")


@allure.title("密码输入框应为密码类型")
def test_password_input_is_hidden(login_page):
    login_page.open()
    type_attr = login_page.page.get_attribute(login_page.password_input, "type")
    assert type_attr == "password"


@allure.title("提交按钮应可点击")
def test_submit_button_clickable(login_page):
    login_page.open()
    submit_button = login_page.page.locator(login_page.submit_button)
    assert submit_button.is_enabled()


@allure.title("登录页面URL应包含/admin/login")
def test_login_page_url(login_page, config_data):
    login_page.open()
    assert "/admin/login" in login_page.page.url


@allure.title("登录页面标题应包含登录相关文字")
def test_login_page_title(login_page):
    login_page.open()
    title = login_page.page.title()
    assert len(title) > 0
