# E-commerce Test Automation Framework

![Tests](https://github.com/Gagan2003vr/ecommerce-playwright-framework/actions/workflows/playwright.yml/badge.svg)

End-to-end UI test automation for [SauceDemo](https://www.saucedemo.com) using Playwright, Python, Pytest and the Page Object Model, with CI on GitHub Actions.

## Tech stack
Python, Playwright, Pytest, pytest-html, pytest-xdist, GitHub Actions

## What is covered
- Login: valid, invalid, locked-out and empty fields
- Inventory: product count, sorting, add to cart
- Cart: add and remove items, item count
- Checkout: form validation, price calculation, full end-to-end purchase

## Project structure
    pages/        Page objects (base, login, inventory, cart, checkout)
    tests/        Test cases and fixtures (conftest.py)
    test_data/    Test data in JSON
    utils/        Config and data reader
    .github/      CI workflow (GitHub Actions)

## How to run
    pip install -r requirements.txt
    playwright install
    pytest                 # all tests
    pytest -m smoke        # smoke tests only
    pytest -n 3            # parallel
    pytest --headed        # watch the browser

## Highlights
- Page Object Model with a shared BasePage
- Test data kept separate from test code
- Smoke and regression markers
- CI on every push, HTML report saved as a downloadable artifact
- Web-first assertions (`expect`) to keep tests stable in CI