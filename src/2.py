x = (2, 3, 4)
print(x)

# step1
ls = list(x)

# step2
ls.append(5)

# step3
x = tuple(ls)

# step4
del ls

print(x)