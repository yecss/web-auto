from __future__ import annotations

from pathlib import Path

import pytest

from pages.login_page import LoginPage
from pages.admin_index_page import AdminIndexPage
from utils.driver import PlaywrightDriver
from utils.yaml_util import load_yaml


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
