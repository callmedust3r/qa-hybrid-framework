import os
import pytest

@pytest.fixture(scope="session")
def base_api_url():
    return "https://fakestoreapi.com"

@pytest.fixture(scope="session")
def base_ui_url():
    return "https://saucedemo.com"

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            os.makedirs("screenshots", exist_ok=True)
            page.screenshot(path=f"screenshots/{item.name}.png")
