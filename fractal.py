def fractal(n):
    if len(n) == 1:
        print(n[0])
    
    else:
        print(n[0])
        fractal(n[1:])
        print(n[0])

print(fractal(["***", "**", "*"])) #Any sequence of characters can be used to create the triangle pattern
