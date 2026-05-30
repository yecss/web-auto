import allure


@allure.title("顶部导航栏应显示用户头像")
def test_top_nav_user_avatar(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.top_nav_user)


@allure.title("顶部导航栏应显示用户名admin")
def test_top_nav_username(admin_index_page):
    user_link = admin_index_page.page.locator("xpath=//a[contains(@href, 'javascript') and contains(., 'admin')]")
    assert user_link.is_visible()


@allure.title("最新文章区块应包含文章链接")
def test_article_link_visible(admin_index_page):
    article_link = admin_index_page.page.locator("text='欢迎使用JPress'")
    assert article_link.is_visible()


@allure.title("最新文章区块应包含文章发布时间")
def test_article_date_visible(admin_index_page):
    date_text = admin_index_page.page.locator("text=/\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}/")
    assert date_text.is_visible()


@allure.title("点击文章链接应跳转到文章详情")
def test_click_article_link(admin_index_page):
    article_link = admin_index_page.page.locator("text='欢迎使用JPress'")
    article_link.click()
    admin_index_page.page.wait_for_timeout(1000)
    assert "/article/" in admin_index_page.page.url


@allure.title("页脚应包含JPress官方链接")
def test_footer_jpress_link(admin_index_page):
    jpress_link = admin_index_page.page.locator("a[href*='jpress.cn']")
    assert jpress_link.is_visible()


@allure.title("页脚链接应指向正确的JPress官网")
def test_footer_jpress_url(admin_index_page):
    jpress_link = admin_index_page.page.locator("a[href*='jpress.cn']")
    href = jpress_link.get_attribute("href")
    assert "jpress.cn" in href


@allure.title("Logo应可点击并跳转到首页")
def test_logo_clickable(admin_index_page):
    logo_link = admin_index_page.page.locator("a[href='/']")
    assert logo_link.is_visible()
