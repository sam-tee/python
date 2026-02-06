def fizzbuzz(num: int) -> str:
    if num % 15 == 0:
        return "fizzbuzz"
    if (num % 3) == 0:
        return "fizz"
    if num % 5 == 0:
        return "buzz"
    return str(num)


input: list[int] = [i for i in range(1, 100)]
print(list(map(fizzbuzz, input)))
