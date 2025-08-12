numbers = (1,2,3,4,5)

def sq(n):
    return n*n
square = (list(map(sq,numbers)))
print("take your numbers")
print(square)

numbers1 = [1,2,3,4,5]
number2 = [1,2,3,4,5]
result=map(lambda x, y: x+y, numbers1,number2)
print(list(result))