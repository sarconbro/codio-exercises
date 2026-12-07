"""Print all prime numbers within a range entered by the user."""


def get_range():
    """Ask for the start and end of the range."""
    start = int(input('Enter start range:'))
    end = int(input('Enter end range:'))
    return start, end


def is_divisible_by(number, by):
    return number % by == 0


def is_prime(number):
    """Return True if number is only divisible by 1 and itself."""
    # 0 and 1 are not prime numbers.
    if number < 2:
        return False
    # Check every number between 2 and number - 1. No special case is
    # needed for 2: the range is empty, so the loop is skipped and the
    # function returns True.
    for possible_divisor in range(2, number - 1):
        # No remainder means number has another divisor: not a prime.
        if is_divisible_by(number, possible_divisor):
            return False
    # No divisor found in the whole loop, so number is a prime.
    return True


def primes_in_range(start, end):
    for number in range(start, end):
        if is_prime(number):
            print(f'The number {number} is prime')


def main():
    start, end = get_range()
    primes_in_range(start, end)


if __name__ == "__main__":
    main()
