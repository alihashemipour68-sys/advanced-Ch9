import hashlib
client_number=eval(input('enter number of clients: '))
list_user=list()
list_pass=list()
for i in range(client_number):

        user=input('enter username: ')
        list_user.append(user)
        code=input('enter password: ')
        password=code.encode()
        password_=hashlib.sha256(password).hexdigest()
        list_pass.append(password_)

print('Row.   username    password(SHA256)')
for i in range(client_number):
        
        print(f"{i+1}.     {list_user[i]}           {list_pass[i]}")

