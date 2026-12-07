"""Sum numbers entered by the user until the total reaches 1000."""


def main():
    total = 0
    while total < 1000:
        num = int(input('Enter your number: '))
        total += num
    print('Final sum:', total)


if __name__ == "__main__":
    main()
