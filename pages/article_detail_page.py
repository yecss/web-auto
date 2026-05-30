from __future__ import annotations

from pages.base_page import BasePage


class ArticleDetailPage(BasePage):
    article_title = "xpath=//h2[contains(@class, 'll-article-title') and contains(text(), '欢迎使用JPress')]"
    welcome_article_heading = "xpath=//h2[contains(text(), '欢迎使用JPress')]"
    article_link = "xpath=//a[contains(text(), '海浪测试')]"

    site_description = "text='这里是网站介绍，请在后台设置'"

    publish_date = "text='2022-08-18 12:00'"
    article_excerpt = "xpath=//div[contains(@class, 'll-article')]//p[contains(text(), '欢迎使用 JPress，这是一篇 JPress 自动为您创建的测试文章')]"

    comment_form = "#jpress-comment-form"
    comment_input = "xpath=//textarea[contains(@placeholder, '看法')]"
    captcha_input = "#comment-captcha"
    captcha_image = "#comment-vcode"
    submit_button = "button[type='submit']"

    def __init__(self, page, config: dict):
        super().__init__(page=page, timeout=config.get("timeout", 10000))
        self.config = config
        self.article_url = config.get("base_url", "http://localhost:8080") + "/article/1"

    def open(self) -> None:
        self.goto(self.article_url)
        self.wait_visible(self.article_title)

    def assert_page_loaded(self) -> None:
        assert "/article/" in self.page.url
        self.wait_visible(self.article_title)

    def is_article_title_visible(self) -> bool:
        return self.page.locator(self.article_title).is_visible()

    def is_welcome_article_visible(self) -> bool:
        return self.page.locator(self.welcome_article_heading).is_visible()

    def get_article_title(self) -> str:
        return self.locator_text(self.article_title)

    def get_publish_date(self) -> str:
        return self.locator_text(self.publish_date)

    def fill_comment(self, content: str) -> None:
        self.fill(self.comment_input, content)

    def fill_captcha(self, code: str) -> None:
        self.fill(self.captcha_input, code)

    def submit_comment(self) -> None:
        self.click(self.submit_button)
