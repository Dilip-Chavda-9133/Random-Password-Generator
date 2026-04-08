import random
import string

pass_len = int(input("Enter a Password Length :"))

charValue = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(pass_len):
    password += random.choice(charValue)

print("Your Password is:",password)


#? ==> using list

# import random
# import string

# pass_len = 12

# charValue = string.ascii_letters + string.digits + string.punctuation

# password = "".join([random.choice(charValue) for i in range(pass_len)])

# print("Your Password is:",password)