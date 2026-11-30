import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from drivers.booking_driver import BookingDriver

scenarios("booking.feature")


@pytest.fixture
def driver():
    return BookingDriver()


@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    driver.create_movie("The Batman", seats)


@given(parsers.parse("a customer is {age:d} years old"))
def customer_with_age(driver, age):
    driver.create_customer("Test Customer", age)


@when(parsers.parse("the customer books {count:d} tickets"))
def customer_books(driver, count):
    driver.book_tickets(count)


@then("the booking is successful")
def booking_successful(driver):
    assert driver.booking_succeeded()


@then(parsers.parse('the booking fails with message "{message}"'))
def booking_fails(driver, message):
    assert not driver.booking_succeeded()
    assert driver.booking_message() == message


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remain(driver, seats):
    assert driver.seats_remaining() == seats
