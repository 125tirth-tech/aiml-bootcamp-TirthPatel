print(15 % 3)  # 0
print(15 % 5)  # 0
print(16 % 3)  # 1


def fizzbuzz(n):

    if n % 15 == 0:
        return "FizzBuzz"

    elif n % 3 == 0:
        return "Fizz"

    elif n % 5 == 0:
        return "Buzz"

    else:
        return str(n)


for i in range(1, 101):
    print(fizzbuzz(i))


    def fizzbuzz_bazz(n):

    if n % 105 == 0:
        return "FizzBuzzBazz"

    elif n % 15 == 0:
        return "FizzBuzz"

    elif n % 21 == 0:
        return "FizzBazz"

    elif n % 35 == 0:
        return "BuzzBazz"

    elif n % 3 == 0:
        return "Fizz"

    elif n % 5 == 0:
        return "Buzz"

    elif n % 7 == 0:
        return "Bazz"

    else:
        return str(n)


for i in range(1, 101):
    print(fizzbuzz_bazz(i))