import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_successful_login(page: Page, base_ui_url):
    login_page = LoginPage(page)
    login_page.open(base_ui_url)
    login_page.login("standard_user", "secret_sauce")
    
    expect(page).to_have_url(re.compile(r".*/inventory\.html$"))

def test_locked_out_user_error(page: Page, base_ui_url):
    login_page = LoginPage(page)
    login_page.open(base_ui_url)
    login_page.login("locked_out_user", "secret_sauce")
    
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text("Sorry, this user has been locked out")
