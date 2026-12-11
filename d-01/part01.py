from pathlib import Path


from collections import Counter


from math import prod


INPUT = Path(__file__).with_name("input.txt")


numbers = list(map(int, INPUT.read_text().split()))


frequency = Counter(numbers)


top = frequency.most_common(3)


print("Final Answer:", prod(number for number, count in top))