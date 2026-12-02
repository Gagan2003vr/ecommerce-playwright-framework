import pytest
from utils.data_reader import load_users

USERS = load_users()


@pytest.mark.smoke
def test_valid_login(login_page, page):
    login_page.open()
    login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])
    assert "inventory" in page.url


@pytest.mark.regression
def test_locked_out_user(login_page):
    login_page.open()
    login_page.login(USERS["locked"]["username"], USERS["locked"]["password"])
    assert "locked out" in login_page.get_error()


@pytest.mark.regression
def test_invalid_credentials(login_page):
    login_page.open()
    login_page.login(USERS["invalid"]["username"], USERS["invalid"]["password"])
    assert "do not match" in login_page.get_error()


@pytest.mark.regression
def test_empty_fields(login_page):
    login_page.open()
    login_page.login("", "")
    assert "Username is required" in login_page.get_error()


