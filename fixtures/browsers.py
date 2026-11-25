from pathlib import Path

import pytest
from typing import Generator
from playwright.sync_api import Page, Playwright
from pages.authentication.registration_page import RegistrationPage
from _pytest.fixtures import SubRequest
from tools.playwright.pages import initialize_playwright_page
from config import settings
from tools.routes import AppRoute


@pytest.fixture(params=settings.browsers)
def page(request: SubRequest, playwright: Playwright) -> Generator[Page, None, None]:
    yield from initialize_playwright_page(
        playwright, test_name=request.node.name, browser_type=request.param
    )

@pytest.fixture(scope="session")
def initialize_browser_state(playwright: Playwright, worker_id: str) -> Path:
    state_file = settings.get_browser_state_file(worker_id)
    browser = playwright.chromium.launch(headless=settings.headless)
    context = browser.new_context(base_url=settings.get_base_url())
    page = context.new_page()

    registration_page = RegistrationPage(page=page)
    registration_page.visit(AppRoute.REGISTRATION)
    registration_page.registration_form.fill(
        email=settings.test_user.email, username=settings.test_user.username, password=settings.test_user.password
    )
    registration_page.registration_button.click()
    context.storage_state(path=state_file)
    browser.close()

    return state_file


@pytest.fixture(params=settings.browsers)
def page_with_state(
        initialize_browser_state,
        request: SubRequest,
        playwright: Playwright) -> Generator[Page, None, None]:
    yield from initialize_playwright_page(
        playwright, test_name=request.node.name, storage_state=initialize_browser_state, browser_type=request.param
    )