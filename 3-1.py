import random as rd
n = rd.randint(5,10)    #抽取一个随机数作为行数
str2 = (n-1)*" "    #设置第一行的空格数
for i in range(1,n+1):
    str0 = chr(96+i)    #按照索引i将字母编码值转换为字母
    str1 = (2*i-1)*str0 #设置打印字母的个数
    print(str2+str1)
    str2 = str2.replace(" ","",1)   #将str2减少一个空格
