Feature: Movie Ticket Booking

  Scenario: 25-year-old can book a seat when seats are available
    Given a movie has 30 available seats
    And a customer is 25 years old
    When the customer books 1 tickets
    Then the booking is successful

  Scenario: Successful booking reduces available seats
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: 13-year-old books the last remaining seats
    Given a movie has 5 available seats
    And a customer is 13 years old
    When the customer books 5 tickets
    Then the booking is successful
    And 0 seats remain available

  Scenario: Underage customer cannot book
    Given a movie has 20 available seats
    And a customer is 10 years old
    When the customer books 1 tickets
    Then the booking fails with message "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario: Ticket quantity must be greater than zero
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 0 tickets
    Then the booking fails with message "Invalid ticket quantity"
    And 20 seats remain available

  Scenario: Cannot book more tickets than available seats
    Given a movie has 3 available seats
    And a customer is 25 years old
    When the customer books 5 tickets
    Then the booking fails with message "Not enough seats available"
    And 3 seats remain available

  Scenario: Sold-out movie rejects bookings
    Given a movie has 0 available seats
    And a customer is 25 years old
    When the customer books 1 tickets
    Then the booking fails with message "Movie sold out"
    And 0 seats remain available
