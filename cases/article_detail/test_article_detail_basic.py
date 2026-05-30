import allure


@allure.title("文章详情页应正确加载")
def test_article_detail_loads(article_detail_page):
    article_detail_page.open()
    article_detail_page.assert_page_loaded()


@allure.title("文章详情页 URL 应包含 /article/")
def test_article_detail_url(article_detail_page):
    article_detail_page.open()
    assert "/article/" in article_detail_page.page.url


@allure.title("文章详情页应显示文章标题")
def test_article_title_visible(article_detail_page):
    article_detail_page.open()
    assert article_detail_page.is_article_title_visible()


@allure.title("文章详情页应显示欢迎使用 JPress 文章")
def test_welcome_article_visible(article_detail_page):
    article_detail_page.open()
    assert article_detail_page.is_welcome_article_visible()


@allure.title("文章详情页应显示发布时间")
def test_publish_date_visible(article_detail_page):
    article_detail_page.open()
    date_text = article_detail_page.get_publish_date()
    assert len(date_text) > 0


@allure.title("文章详情页应显示文章摘要")
def test_article_excerpt_visible(article_detail_page):
    article_detail_page.open()
    assert article_detail_page.page.is_visible(article_detail_page.article_excerpt)


@allure.title("文章详情页应显示网站介绍")
def test_site_description_visible(article_detail_page):
    article_detail_page.open()
    assert article_detail_page.page.is_visible(article_detail_page.site_description)
