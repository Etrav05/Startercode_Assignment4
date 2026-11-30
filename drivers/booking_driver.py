from src.movie_booking.movie import Movie
from src.movie_booking.customer import Customer
from src.movie_booking.booking_system import BookingSystem


class BookingDriver:
    """Application Driver: tests describe WHAT happens; this class handles HOW."""

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    def booking_succeeded(self):
        return self.result["success"]

    def booking_message(self):
        return self.result["message"]

    def seats_remaining(self):
        return self.movie.available_seats
