def fizzbuzz(n: int) -> list[str]:
    return [
        str(x) if x % 3 != 0 and x % 5 != 0 else (
            "FizzBuzz" if x % 3 == 0 and x % 5 == 0 else 
            (
                "Fizz" if x % 3 == 0 else "Buzz"
            )
        ) for x in range(1, n + 1)
    ]
