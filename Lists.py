
"""Lists : 
#=========#
      A built-in datatype that stores a set of values .
      It can store elements of different types individually and even together(Interger,Float,string,etc.)
"""

marks = [23.3,45.2,66.4,6.7,34.2]     #This is a list
print(marks)
print(type(marks))

      #Indexing in Lists :
    #=====================#

""" In the avove given 'marks' example  --->   marks = [23.3,45.2,66.4,6.7,34.2]
                      Positive indexes are --->           0   1    2    3    4      """

print(marks[0])                        #Output ---> 23.3
print(marks[1])                        #Output ---> 45.2
print(marks[2])                        #Output ---> 66.4
print(marks[3])                        #Output ---> 6.7
print(marks[4])                        #Output ---> 34.2

  
  #Example : 

student = ["Azhar", 7 , "Doda" , 182202]       #Note- In python, list can store multiple types of data types together.
print(student)
print(student[0])                        #Output ---> Azhar
print(student[1])                        #Output ---> 7
print(student[2])                        #Output ---> Doda
print(student[3])                        #Output ---> 182202

         #Lists are Mutable (Meaning you can change or update values of a list)
       #-------------------------------------------------------------------------# 

print(student)
(student[0]) = "Batt"                  #Note- Here i changed my name from 'Azhar' to 'Batt' which is allowed in lists.
print(student[0])        

        
        
     #Slicing In Lists - It is used to slice and then access parts of a List :
   #===================#

    #Syntax - List_Name[starting_index : ending_index]  # Here ending index is not included in the sliced part 


 # Positive Index : From 0 to so on...!
#---------------------------------------#

marks = [23.3,45.2,66.4,6.7,34.2]
print(marks[0:3])         #Note- Here it is only  23.3 , 45.2 and 66.4  

print(marks[1:4])         #Note- Here it is only  45.2 , 66.4 and 6.7   

print(marks[:3])          #Note- Here it is same as marks[starting of the list to:3]  

print(marks[0:])          #Note- Here it is same as marks[0:total length of the list]

 
 # Negative Index : From -1 to so on (also held as Backward Index)...!
 #---------------------------------------------------------------------#

print(marks[-3:-1])       #Note- Here it is 66.4 and 6.7       #Note- Ending index is not measured here also 

""" In the avove given 'marks' example  --->   marks =   [23.3,45.2,66.4,6.7,34.2]
                              Negative indexes are ---     -5   -4   -3   -2   -1       """


       #List Specific Methods\Functions:
     #==================================# 

#1) List append Method:
List1 = [1 ,2, 3]
List1.append(4)                         #Note- Adds one more element at the end.
print(List1)

  
#2) List sort Method:
List2 = [3 , 2, 4 , 1]
List2.sort()                            #Note- Sorts the elements in ascending order.
print(List2)


#3) List sort reverse Method:
List3 = [1 , 2, 3 , 4]
List3.sort(reverse=True)                #Note- Sorts the elements in descending order.
print(List3)


#4) List reverse Method:
List4 = [1 , 2, 3 , 4]
List4.reverse()                         #Note-Completely reverses the list
print(List4)


#5) List insert Method:
List5 = [1,2,3,4]
List5.insert(1,9)                       #Note-inserts new element at specific positions --- Also remember the previous elements will remain the same. 
print(List5)                            #Here output will be---> [1,9,2,3,4]



#6) List remove Method:
List6 = [2 ,1, 3 ,1]
List6.remove(1)                          #Note-Removes the first occurence of the user given element. It will be as --> [2,3,1]
#Here '1' is the element. 
print(List6)


#7) List pop Method:
List7 = [2 ,1, 3 ,1]
List7.pop(2)                          #Note-Removes the element of user given index. It will be as --> [2,1,1]
#Here '2' is the index.
print(List7)



