class Theater:
    def __init__(self, rows, cols):
        # rows x cols grid of 'O' (available)
        self.seats = [['O' for _ in range(cols)] for _ in range(rows)]

    def _in_bounds(self, row, col):
        return 0 <= row < len(self.seats) and 0 <= col < len(self.seats[0])

    def book_seat(self, row, col):
        """Return True if booking succeeded; False if out of bounds or already booked."""
        if not self._in_bounds(row, col):
            return False
        if self.seats[row][col] == 'O':
            self.seats[row][col] = 'X'
            return True
        return False

    def cancel_booking(self, row, col):
        """Return True if cancellation succeeded; False if out of bounds or seat not booked."""
        if not self._in_bounds(row, col):
            return False
        if self.seats[row][col] == 'X':
            self.seats[row][col] = 'O'
            return True
        return False

    def available_seats(self):
        """Return total number of 'O' seats."""
        return sum(c == 'O' for row in self.seats for c in row)


# Optional quick demo (remove or comment out if not needed for submission)
if __name__ == "__main__":
    t = Theater(3, 4)
    t.book_seat(1, 2)
    t.cancel_booking(1, 2)
    print("Available:", t.available_seats())
    for r in t.seats:
        print(" ".join(r))
