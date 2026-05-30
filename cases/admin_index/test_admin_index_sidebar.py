import allure


@allure.title("侧边栏菜单应可见")
def test_sidebar_visible(admin_index_page):
    assert admin_index_page.is_sidebar_visible()


@allure.title("侧边栏应包含Dashboard菜单项")
def test_menu_dashboard_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_dashboard)


@allure.title("侧边栏应包含文章管理菜单项")
def test_menu_article_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_article)


@allure.title("侧边栏应包含页面管理菜单项")
def test_menu_page_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_page)


@allure.title("侧边栏应包含岗位管理菜单项")
def test_menu_job_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_job)


@allure.title("侧边栏应包含商品管理菜单项")
def test_menu_product_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_product)


@allure.title("侧边栏应包含附件管理菜单项")
def test_menu_attachment_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_attachment)


@allure.title("侧边栏应包含表单管理菜单项")
def test_menu_form_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_form)


@allure.title("侧边栏应包含用户管理菜单项")
def test_menu_user_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_user)


@allure.title("侧边栏应包含微信管理菜单项")
def test_menu_wechat_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_wechat)


@allure.title("侧边栏应包含模板管理菜单项")
def test_menu_template_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_template)


@allure.title("侧边栏应包含插件管理菜单项")
def test_menu_addon_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_addon)


@allure.title("侧边栏应包含系统管理菜单项")
def test_menu_system_visible(admin_index_page):
    assert admin_index_page.is_menu_item_visible(admin_index_page.menu_system)


@allure.title("点击Dashboard菜单应保持在首页")
def test_click_menu_dashboard(admin_index_page):
    admin_index_page.click_menu(admin_index_page.menu_dashboard)
    admin_index_page.page.wait_for_timeout(1000)
    assert "/admin/index" in admin_index_page.page.url
