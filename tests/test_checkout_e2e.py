import pytest


@pytest.mark.smoke
def test_full_purchase_flow(logged_in, inventory_page, cart_page, checkout_page):
    # 1. Add to cart
    inventory_page.add_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.open_cart()

    # 2. Checkout
    cart_page.click_checkout()
    checkout_page.fill_details("Asha", "Kumar", "560001")

    # 3. Verify price math on the overview page
    expected_total = round(checkout_page.get_subtotal() + checkout_page.get_tax(), 2)
    assert checkout_page.get_total() == expected_total

    # 4. Finish and confirm
    checkout_page.finish_order()
    assert "Thank you for your order" in checkout_page.get_confirmation()


@pytest.mark.regression
def test_checkout_requires_first_name(logged_in, inventory_page, cart_page, checkout_page):
    inventory_page.add_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.open_cart()
    cart_page.click_checkout()
    checkout_page.fill_details("", "Kumar", "560001")
    assert "First Name is required" in checkout_page.get_error()