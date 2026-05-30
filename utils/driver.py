from __future__ import annotations

from loguru import logger
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from utils.logger import setup_logger


class PlaywrightDriver:
    def __init__(self, config: dict):
        self.config = config
        self.playwright: Playwright | None = None
        self.browser: Browser | None = None
        self.context: BrowserContext | None = None
        self.page: Page | None = None

    def start(self) -> None:
        setup_logger()
        browser_name = self.config.get("browser", "chromium")
        headless = self.config.get("headless", False)
        viewport = self.config.get("viewport", {"width": 1440, "height": 900})

        logger.info("Start Playwright browser: {}", browser_name)
        self.playwright = sync_playwright().start()
        browser_launcher = getattr(self.playwright, browser_name)
        self.browser = browser_launcher.launch(headless=headless)
        self.context = self.browser.new_context(viewport=viewport)
        self.page = self.context.new_page()

    def stop(self) -> None:
        if self.context is not None:
            self.context.close()
        if self.browser is not None:
            self.browser.close()
        if self.playwright is not None:
            self.playwright.stop()
