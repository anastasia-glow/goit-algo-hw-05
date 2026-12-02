from typing import Callable

# Yield every number found in the text
def generator_numbers(text: str):
    for word in text.split():
        try:
            yield float(word)
        except ValueError:
            continue

# Return the sum of all numbers that func finds in the text
def sum_profit(text: str, func: Callable):
    return sum(func(text))


text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
