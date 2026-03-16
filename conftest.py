import pytest

from core.driver_factory import DriverFactory
from config.config import BASE_URL


@pytest.fixture
def driver():

    driver = DriverFactory.create_driver()

    driver.get(BASE_URL)

    yield driver

    driver.quit()