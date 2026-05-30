from __future__ import annotations

from pathlib import Path

import allure
import pytest

from pages.login_page import LoginPage
from pages.admin_index_page import AdminIndexPage
from pages.article_detail_page import ArticleDetailPage
from utils.driver import PlaywrightDriver
from utils.yaml_util import load_yaml
from utils.screenshot import build_screenshot_path


@pytest.fixture(scope="session")
def config_data() -> dict:
    return load_yaml(Path("config/config.yaml"))


@pytest.fixture(scope="session")
def login_data() -> dict:
    return load_yaml(Path("data/login.yaml"))


@pytest.fixture
def playwright_driver(config_data: dict):
    driver = PlaywrightDriver(config_data)
    driver.start()
    try:
        yield driver
    finally:
        driver.stop()


@pytest.fixture
def page(playwright_driver: PlaywrightDriver):
    return playwright_driver.page


@pytest.fixture
def login_page(page, config_data: dict) -> LoginPage:
    return LoginPage(page=page, config=config_data)


@pytest.fixture
def admin_index_page(page, config_data: dict, login_page) -> AdminIndexPage:
    admin_page = AdminIndexPage(page=page, config=config_data)

    username = config_data.get("valid_username", "").strip()
    password = config_data.get("valid_password", "").strip()

    if username and password:
        login_page.open()
        login_page.login(username, password)
        login_page.assert_login_success()

    return admin_page


@pytest.fixture
def article_detail_page(page, config_data: dict) -> ArticleDetailPage:
    return ArticleDetailPage(page=page, config=config_data)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("playwright_driver")
        if driver and driver.page:
            path = build_screenshot_path(item.name)
            driver.page.screenshot(path=str(path), full_page=True)
            allure.attach.file(
                str(path),
                name=f"{item.name}_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
