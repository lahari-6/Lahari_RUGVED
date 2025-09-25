
terms = int(input("How many terms? "))
# first two terms
n1, n2 = 0, 1
count = 0
# checking whether the number of terms is valid or not
if terms <= 0:
   print("Please enter a positive integer")
# if there is only one term
elif terms == 1:
   print("Fibonacci sequence upto",terms,":")
   print(n1)
# generate fibonacci sequence
else:
   print("Fibonacci sequence:")
   while count < terms:
       print(n1)
       nth = n1 + n2
       n1 = n2
       n2 = nth
       count += 1