import math
def hash_4(string):
    code=0
    for i in range(len(string)):
        x=ord(string[i])
        i=round(math.sin((i**3-math.sin(i)+((i**2-math.tan(i))))**3))
        x=round(x**2)

        code+=pow(x,i)

    return code

print(hash_4('ABC'))