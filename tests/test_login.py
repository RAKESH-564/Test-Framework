from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)

    login_page.login("tomsmith", "SuperSecretPassword!")

    message = login_page.get_success_message()

    assert "Welcome to the Secure Area. When you are done click logout below." in message