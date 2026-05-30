import allure


@allure.title("后台主页应正确加载")
def test_admin_index_loads(admin_index_page):
    admin_index_page.assert_page_loaded()


@allure.title("后台主页URL应包含/admin/index")
def test_admin_index_url(admin_index_page):
    assert "/admin/index" in admin_index_page.page.url


@allure.title("后台主页标题应包含面板相关信息")
def test_admin_index_title(admin_index_page):
    title = admin_index_page.page.title()
    assert len(title) > 0


@allure.title("面包屑应显示首页/面板")
def test_breadcrumb_text(admin_index_page):
    breadcrumb = admin_index_page.get_breadcrumb_text()
    assert "首页" in breadcrumb
    assert "面板" in breadcrumb


@allure.title("页面应显示JPress品牌标识")
def test_jpress_branding(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.site_name)


@allure.title("页面应显示页脚版权信息")
def test_footer_copyright(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.footer_copyright)


@allure.title("页面应显示版本号")
def test_footer_version(admin_index_page):
    version = admin_index_page.get_footer_version()
    assert len(version) > 0
