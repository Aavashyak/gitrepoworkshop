numbers = [4, 8, 15, 16, 23, 42]
avg = sum(numbers) / len(numbers)

for n in numbers:
    if n > avg:
        print(n, end=" ")
