import pytest


@pytest.mark.smoke
def test_product_count(logged_in, inventory_page):
    assert inventory_page.get_product_count() == 6


@pytest.mark.regression
def test_sort_price_low_to_high(logged_in, inventory_page):
    inventory_page.sort_by("lohi")
    prices = inventory_page.get_all_prices()
    assert prices == sorted(prices)


@pytest.mark.regression
def test_add_item_updates_cart_badge(logged_in, inventory_page):
    inventory_page.add_to_cart_by_name("Sauce Labs Backpack")
    assert inventory_page.get_cart_count() == 1