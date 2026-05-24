import random

binary = ''.join(str(random.randint(0,1)) for _ in range(4))

base10 = int(binary, 2)

print("8.1 My Binary 4-digit number is: ", binary)
print("8.2 The convertion of the 4-digit to Base10 is:", base10)