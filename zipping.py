list1= ["a","b","c","d"]
list2=[1,2,3,4,5]
for x,y in zip(list1,list2[::-1]):
    print(x,y)

s1={1,2,3,4,5}
s2={5,4,3,2,1}

s3=list(zip(s1,s2))
print(s3)

stocks=["reliance","tata","bharat petroleum"]
s6={1381,655,323}
new_dict={stocks:s6 for stocks , s6 in zip(stocks, s6) }
print(new_dict)