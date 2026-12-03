import pytest
from playwright.sync_api import expect

@pytest.mark.smoke
def test_added_item_appears_in_cart(logged_in, inventory_page, cart_page):
    inventory_page.add_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.open_cart()
    assert "Sauce Labs Backpack" in cart_page.get_item_names()


@pytest.mark.regression
def test_remove_item_from_cart(logged_in, inventory_page, cart_page, page):
    inventory_page.add_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.open_cart()
    cart_page.remove_item_by_name("Sauce Labs Backpack")
    expect(page.locator("[data-test='inventory-item']")).to_have_count(0)


@pytest.mark.regression
def test_cart_badge_matches_items(logged_in, inventory_page, cart_page):
    inventory_page.add_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_to_cart_by_name("Sauce Labs Bike Light")
    inventory_page.open_cart()
    assert cart_page.get_item_count() == 2