import allure


@allure.title("数据面板应显示最新表单区块")
def test_section_latest_forms(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.section_latest_forms)


@allure.title("数据面板应显示最新商品区块")
def test_section_latest_products(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.section_latest_products)


@allure.title("数据面板应显示最新页面区块")
def test_section_latest_pages(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.section_latest_pages)


@allure.title("数据面板应显示最新岗位区块")
def test_section_latest_jobs(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.section_latest_jobs)


@allure.title("数据面板应显示最新文章区块")
def test_section_latest_articles(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.section_latest_articles)


@allure.title("数据面板应显示最新评论区块")
def test_section_latest_comments(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.section_latest_comments)


@allure.title("日期筛选应包含全部选项")
def test_date_filter_all(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.date_filter_all)


@allure.title("日期筛选应包含今天选项")
def test_date_filter_today(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.date_filter_today)


@allure.title("日期筛选应包含昨天选项")
def test_date_filter_yesterday(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.date_filter_yesterday)


@allure.title("日期筛选应包含7天选项")
def test_date_filter_7d(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.date_filter_7d)


@allure.title("日期筛选应包含14天选项")
def test_date_filter_14d(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.date_filter_14d)


@allure.title("日期筛选应包含28天选项")
def test_date_filter_28d(admin_index_page):
    assert admin_index_page.page.is_visible(admin_index_page.date_filter_28d)


@allure.title("点击今天日期筛选应更新URL参数")
def test_click_date_filter_today(admin_index_page):
    admin_index_page.click_date_filter(admin_index_page.date_filter_today)
    assert "date=0" in admin_index_page.page.url


@allure.title("点击昨天日期筛选应更新URL参数")
def test_click_date_filter_yesterday(admin_index_page):
    admin_index_page.click_date_filter(admin_index_page.date_filter_yesterday)
    assert "date=1" in admin_index_page.page.url


@allure.title("点击7天日期筛选应更新URL参数")
def test_click_date_filter_7d(admin_index_page):
    admin_index_page.click_date_filter(admin_index_page.date_filter_7d)
    assert "date=7" in admin_index_page.page.url


@allure.title("点击14天日期筛选应更新URL参数")
def test_click_date_filter_14d(admin_index_page):
    admin_index_page.click_date_filter(admin_index_page.date_filter_14d)
    assert "date=14" in admin_index_page.page.url


@allure.title("点击28天日期筛选应更新URL参数")
def test_click_date_filter_28d(admin_index_page):
    admin_index_page.click_date_filter(admin_index_page.date_filter_28d)
    assert "date=28" in admin_index_page.page.url


@allure.title("点击全部日期筛选应清除URL参数")
def test_click_date_filter_all(admin_index_page):
    admin_index_page.click_date_filter(admin_index_page.date_filter_today)
    admin_index_page.click_date_filter(admin_index_page.date_filter_all)
    assert "/admin/index" in admin_index_page.page.url
    assert "date=" not in admin_index_page.page.url
