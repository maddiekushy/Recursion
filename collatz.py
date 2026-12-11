def collatz(n):
    x = 0
    if n == 1:
        return x
    if n % 2 == 0:
        x += collatz(int(n / 2)) + 1 #I chose to convert n/2 to an int rather than identifying if n <= 2 in the base case because this way even negative numbers will fall into the 421 pattern and won't go into stack overflow
    elif n % 2 != 0:
        x += collatz(int(3 * n + 1)) + 1
    return x

print(collatz(42))
