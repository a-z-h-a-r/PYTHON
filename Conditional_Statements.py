
#CONDITIONAL STATEMENTS :
#========================#

"""if-elif-else
         syntax :
            if(Condition):
                 Statement1
            elif(Condition):
                 Statement2
            else:
                 StatementN"""


         #Example 1 :   
age1 = int(input("Enter your age : "))
if(age1>=18):
    print("You can Drive")                           #Note- Prints first statement when it is true and neglects the others
    print("You can vote")
elif(age1<18):
    print("You can neither vote nor drive")          #Note- Prints the second statement only when first is wrong

          #Example 2 :
light = input("Enter the light you see : ")
if(light=="red"):
    print("STOP...!")
elif(light=="yellow"):
    print("WAIT")                                    #Note- Indentation - we have to give a one 'tab' space in conditional statements in the statement section.
elif(light=="green"):
    print("GO")
else:
    print("Wait until the traffic light turns on")   #Note- Prints only when none of the above statements are correct

       

#Nesting - giving of a condition in a prexisting condition :
#------------------------------------------------------------# 
age2 =  int(input("Enter your age : "))
if(age2<=18):  
    if(age2>=80):
        print("You cannot drive")
    else:
        print("You can drive")


        #Problems:
       #==========#

  #WAP to find the greatest of three numbers given by a user:
 #------------------------------------------------------------#
a = int(input("Enter the First Number : "))
b = int(input("Enter the Second Number : "))
c = int(input("Enter the Third Number : "))
if(a>b and a>c):
    print("The greatest number among the given numbers is :",a)
elif(b>a and b>c):
    print("The greatest number among the given numbers is :",b)
else:
    print("The greatest number among the given numbers is :",c) 
   
