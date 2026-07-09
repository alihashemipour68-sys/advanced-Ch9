import hashlib

code=input('enter password: ')
password=code.encode()


print(code)

print("md5: ",hashlib.md5(password).hexdigest())
print('-'*30)
print("SHA-256: ",hashlib.sha256(password).hexdigest())

