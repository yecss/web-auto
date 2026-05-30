import allure


@allure.title("文章详情页应包含评论表单")
def test_comment_form_visible(article_detail_page):
    article_detail_page.open()
    assert article_detail_page.page.is_visible(article_detail_page.comment_form)


@allure.title("文章详情页应显示评论输入框")
def test_comment_input_visible(article_detail_page):
    article_detail_page.open()
    assert article_detail_page.page.is_visible(article_detail_page.comment_input)


@allure.title("评论输入框应包含提示文字")
def test_comment_input_placeholder(article_detail_page):
    article_detail_page.open()
    placeholder = article_detail_page.page.get_attribute(article_detail_page.comment_input, "placeholder")
    assert "看法" in placeholder


@allure.title("文章详情页应显示验证码输入框")
def test_captcha_input_visible(article_detail_page):
    article_detail_page.open()
    assert article_detail_page.page.is_visible(article_detail_page.captcha_input)


@allure.title("文章详情页应显示验证码图片")
def test_captcha_image_visible(article_detail_page):
    article_detail_page.open()
    assert article_detail_page.page.is_visible(article_detail_page.captcha_image)


@allure.title("文章详情页应显示提交按钮")
def test_submit_button_visible(article_detail_page):
    article_detail_page.open()
    submit_btn = article_detail_page.page.locator(article_detail_page.submit_button)
    assert submit_btn.is_visible()
    assert submit_btn.is_enabled()


@allure.title("提交按钮文本应包含提交")
def test_submit_button_text(article_detail_page):
    article_detail_page.open()
    btn_text = article_detail_page.locator_text(article_detail_page.submit_button)
    assert "提交" in btn_text


@allure.title("验证码输入框应为文本类型")
def test_captcha_input_type(article_detail_page):
    article_detail_page.open()
    input_type = article_detail_page.page.locator(article_detail_page.captcha_input).evaluate("el => el.type")
    assert input_type == "text"


@allure.title("评论为空时点击提交应停留在当前页")
def test_submit_empty_comment(article_detail_page):
    article_detail_page.open()
    article_detail_page.fill_comment("")
    original_url = article_detail_page.page.url
    article_detail_page.submit_comment()
    article_detail_page.page.wait_for_timeout(1000)
    assert article_detail_page.page.url == original_url


@allure.title("未输入验证码时提交应停留在当前页")
def test_submit_comment_without_captcha(article_detail_page):
    article_detail_page.open()
    article_detail_page.fill_comment("这是一条测试评论")
    original_url = article_detail_page.page.url
    article_detail_page.submit_comment()
    article_detail_page.page.wait_for_timeout(1000)
    assert article_detail_page.page.url == original_url
