from __future__ import annotations

from pages.base_page import BasePage


class AdminIndexPage(BasePage):
    logo = "img[src*='logo']"
    site_name = "text='JPress'"

    sidebar_menu = "#sidebar-menu"
    menu_dashboard = "#dashboard a"
    menu_article = "#group-article a"
    menu_page = "#group-page a"
    menu_job = "#group-job a"
    menu_product = "#group-product a"
    menu_attachment = "#group-attachment a"
    menu_form = "#group-form a"
    menu_user = "#group-user a"
    menu_wechat = "#group-wechat_pubulic_account a"
    menu_template = "#group-template a"
    menu_addon = "#group-addon a"
    menu_system = "#group-system a"

    breadcrumb_heading = "xpath=//h1[contains(text(), '面板')]"
    breadcrumb_text = "text='首页 / 面板'"

    date_filter_all = "#group-all"
    date_filter_today = "#group-today"
    date_filter_yesterday = "#group-yesterday"
    date_filter_7d = "#group-7d"
    date_filter_14d = "#group-14d"
    date_filter_28d = "#group-28d"

    section_latest_forms = "text='最新表单'"
    section_latest_products = "text='最新商品'"
    section_latest_pages = "text='最新页面'"
    section_latest_jobs = "text='最新岗位'"
    section_latest_articles = "text='最新文章'"
    section_latest_comments = "text='最新评论'"

    top_nav_user = "xpath=//a[contains(@href, 'javascript')]//img[contains(@src, 'avatar')]"

    footer_copyright = "text='Copyright'"
    footer_version = "text='v5'"

    def __init__(self, page, config: dict):
        super().__init__(page=page, timeout=config.get("timeout", 10000))
        self.config = config
        self.index_url = config.get("base_url", "http://localhost:8080") + "/admin/index"

    def open(self) -> None:
        self.goto(self.index_url)
        self.wait_visible(self.breadcrumb_heading)

    def assert_page_loaded(self) -> None:
        assert "/admin/index" in self.page.url
        self.wait_visible(self.sidebar_menu)
        self.wait_visible(self.breadcrumb_heading)

    def get_breadcrumb_text(self) -> str:
        return self.locator_text(self.breadcrumb_text)

    def click_date_filter(self, filter_selector: str) -> None:
        self.click(filter_selector)
        self.page.wait_for_timeout(500)

    def get_current_date_filter(self) -> str:
        active = self.page.locator(".active, .current")
        if active.count() > 0:
            return active.inner_text()
        return "全部"

    def is_sidebar_visible(self) -> bool:
        return self.page.locator(self.sidebar_menu).is_visible()

    def is_menu_item_visible(self, menu_selector: str) -> bool:
        return self.page.locator(menu_selector).is_visible()

    def click_menu(self, menu_selector: str) -> None:
        self.click(menu_selector)

    def get_footer_version(self) -> str:
        return self.locator_text(self.footer_version)
