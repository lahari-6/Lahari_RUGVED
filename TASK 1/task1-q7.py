def fibonacci_sequence(n):
    
    if n <= 0:
        print("Please enter a positive integer.")
    elif n == 1:
        print("Fibonacci sequence up to 1 term: 0")
    else:
        a, b = 0, 1
        print(f"Fibonacci sequence up to {n} terms:", end=" ")
        for _ in range(n):
            print(a, end=" ")
            a, b = b, a + b
        print() 
if __name__ == "__main__":
    try:
        num_terms = int(input("Enter the number of Fibonacci terms to generate: "))
        fibonacci_sequence(num_terms)
    except ValueError:
        print("Invalid input. Please enter an integer.")