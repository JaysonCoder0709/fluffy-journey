L = (input("Please enter values of numbers: "))
print("Original values: ", L)

def separate_odd_even(numbers):
    
    even = [n for n in numbers if n % 2 == 0]
    odd = [n for n in numbers if n % 2 != 0]
    even, odd = separate_odd_even
    print("Even squares: ", even)
    print("Odd squares: ", odd)