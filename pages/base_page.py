from __future__ import annotations

from pathlib import Path

from loguru import logger
from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page, timeout: int = 10000):
        self.page = page
        self.timeout = timeout

    def goto(self, url: str) -> None:
        logger.info("Open url: {}", url)
        self.page.goto(url, wait_until="domcontentloaded", timeout=self.timeout)

    def click(self, selector: str) -> None:
        logger.info("Click element: {}", selector)
        self.page.locator(selector).click(timeout=self.timeout)

    def fill(self, selector: str, value: str) -> None:
        logger.info("Fill element: {}", selector)
        self.page.locator(selector).fill(value, timeout=self.timeout)

    def wait_visible(self, selector: str) -> None:
        self.page.locator(selector).wait_for(state="visible", timeout=self.timeout)

    def wait_url(self, url_pattern: str) -> None:
        self.page.wait_for_url(url_pattern, timeout=self.timeout)

    def locator_text(self, selector: str) -> str:
        return self.page.locator(selector).inner_text(timeout=self.timeout)

    def screenshot(self, file_path: str | Path) -> None:
        target = Path(file_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        self.page.screenshot(path=str(target), full_page=True)
