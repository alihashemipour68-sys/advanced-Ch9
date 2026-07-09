import hashlib
path=r"C:\Users\azarakhsh\Desktop\Python\Advance\Ch9\Taklif\T2.txt"
client_number=eval(input('enter number of clients: '))
list_user=list()
list_pass=list()
for i in range(client_number):

        user=input(f'enter username {i+1}: ')
        list_user.append(user)
        code=input(f'enter password {i+1}: ')
        password=code.encode()
        password_=hashlib.sha256(password).hexdigest()
        list_pass.append(password_)
with open(path,mode='w') as file:
    file.write('Row.   username    password(SHA256)\n')
    for i in range(client_number): 
            file.write(f"{i+1}.     {format(list_user[i],"10")}         {list_pass[i]}\n")

