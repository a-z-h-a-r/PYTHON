
#Arithematic Operators (+,-,*,/,%)
#==================================#

a = 20
b = 10
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b) #Remainder
print(a**b)  #a^b
print()

#Relational/Comparison Operators (==,!=,>,<,>=,<=)
#--------------------------------------------------#

a = 20
b = 10
print(a==b)  #False
print(a!=b)  #True
print(a>b)  #True
print(a<b)  #False
print(a>=b)  #True
print(a<=b)  #False
print()

#Assignment Operators (=,+=,-=,*=,/=,%=,**=)
#--------------------------------------------#

a = 20 
a+= 10 
print ("Num = ",a)
a-=5
print ("Num = ",a)
a*=5
print ("Num = ",a)
a/=2
print ("Num = ",a)
a%=4                    
print ("Num = ",a)  #Remainder
a**=4                  
print ("Num = ",a)  #a^b
print()

#Boolean\Logical Operators (not,and,or)
#---------------------------------------#

#NOT
print(not False)  #True
print(not True)   #False

#AND
Val1 = True
Val2 = True
print ("Values 1 and 2 are : ",Val1 and Val2 ) #Gives value "True" when both valvues are "True"

#OR
Val1 = True
Val2 = False
print ("Values 1 or 2 are : ",Val1 or Val2 ) #Gives value "True" when one of the valvues is "True"