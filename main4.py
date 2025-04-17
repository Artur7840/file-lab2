from collections import defaultdict
x=["дом","кот","дым","яблоко","атом","собака"]
b = defaultdict(list)

for i in x:
    b[len(i)].append(i)

print(b)