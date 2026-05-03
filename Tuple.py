"""Tuple : 
#=========#
      A built-in datatype lets us create immutable sequences of values.
      It can store elements of different types individually and even together(Interger,Float,string,etc.)
"""

marks = (2,4,2,5,6,7)     #This is a tuple
print(marks)
print(type(marks))

      #Indexing in Tuple :
    #=====================#

""" In the avove given 'marks' example  --->   marks =   [2,  4,  2,  5,  6,  7]
                    Positive indexes are --->             0   1   2   3   4   5      """

print(marks[0])                        #Output ---> 2
print(marks[1])                        #Output ---> 4
print(marks[2])                        #Output ---> 2
print(marks[3])                        #Output ---> 5
print(marks[4])                        #Output ---> 6
print(marks[5])                        #Output ---> 7


      #Individual Tuple :
     #--------------------#
hi = ( 1, )                         #Note- We give a comma after an individual tuple otherwise python will consider it as an interger.
print(type(hi))  


  #Example : 

student = ("Azhar", 7 , "Doda" , 182202)       #Note- In python, tuple can store multiple types of data types together.
print(type(student))
print(student[0])                        #Output ---> Azhar
print(student[1])                        #Output ---> 7
print(student[2])                        #Output ---> Doda
print(student[3])                        #Output ---> 182202

"""         Tuples are Immutable (Meaning you cannot change or update values of a tuple).
          #-------------------------------------------------------------------------------#
 

(student[0]) = "Batt"                  #Note- Here i changed my name from 'Azhar' to 'Batt' which is not allowed in tuple.
print(student[0])        
                     """
        
        
     #Slicing In Tuple - It is used to slice and then access parts of a tuple :
   #===================#

    #Syntax - Tuple_Name[starting_index : ending_index]  # Here ending index is not included in the sliced part. 


 # Positive Index : From 0 to so on...!
#---------------------------------------#

marks = (2,4,2,5,6,7)
print(marks[0:3])         #Note- Here it is only  2 , 4 and 2

print(marks[1:4])         #Note- Here it is only  4 , 2 and 5   

print(marks[:3])          #Note- Here it is same as marks[starting of the tuple to:3]  

print(marks[0:])          #Note- Here it is same as marks[0:total length of the tuple]

 
 # Negative Index : From -1 to so on (also held as Backward Index)...!
 #---------------------------------------------------------------------#

print(marks[-4:-1])       #Note- Here it is 2, 5 and 6          #Note- Ending index is not measured here also 

""" In the avove given 'marks' example  --->   marks =   [2,  4,  2,  5,  6,  7]
                              Negative indexes are ---   -6  -5  -4  -3  -2  -1       """


       #Tuple Specific Methods\Functions:
     #====================================#

#1) Tuple index method :
Tup1 = (1 ,2, 3, 3, 2)
print(Tup1.index(2))                  #Note- Prints index of the first occurence of the user given element.

#2) Tuple count method :
Tup2 = (1 ,2, 3, 3, 3, 3, 2)
print(Tup2.count(3))                  #Note- counts the number of occurences of the user given element.