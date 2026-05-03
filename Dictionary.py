"""
    Dictionary :
  #==============#
          Dictionaries in python are used to store data values in "Key:Value" pairs.
          They are unordered, mutable(Changable) and they do not allow duplicate "Keys".
"""

info = {
    "name" : "Azhar",
    "cgpa" : 7.8,
    "marks" : [42,56,77,54,34],               #Note- Lists can also be stored in a dictionary & here "marks" is a list.
    "rollnos" : (1,2,3,4,5)                   #Note- Tuples can also be stored in a dictionary & here "rollnos" is a Tuple.
    }
print(info["name"])
print(info["cgpa"])
print(info["marks"])
print(info["rollnos"])


    #Dictionaries are Mutable (Meaning you can change or update values of a Dictionary)
  #-------------------------------------------------------------------------------------#  

hii = {
    "name" : "Azhar"
      }
(hii)["name"] = "Hello"          #Note- Here i changed my name from 'Azhar' to 'Batt' which is allowed in lists.
print(hii)   


    #Dictionaries also allow to input new keys with values in them :
  #-----------------------------------------------------------------# 
 

(hii)["surname"] = "Mushtaq"     #Note- Here i added a new key "surname"  with value "Mushtaq" which is allowed in dictionaries.    
print(hii)


    #Dictionaries can also be made with no keys or values stored initially and can be used to store values later anytime.
   #----------------------------------------------------------------------------------------------------------------------#


meow = {
                                  #Note- No keys or values are initially stored.
}
print(meow)
(meow)["name"] = "Luna"           #Note- here i entered a key inside of a pre made Dictionary "meow"
print(meow)


    #Nested Dictionaries :
   #-----------------------#
            #Creating a dictionary inside of a dictionary.

student = {
    "name" : "Azhar",
    "subjects" : {                 #Note- Here i wanted to put marks of given subjets with the subjects itself
        "English" : 97,            #So i created a nested dictionary to store subjects including with their marks.
        "Python" : 88,
        "Urdu" : 77
    }
} 
print(student)


   #Methods in Dictionary :
 #==========================#


#1) Keys method:
print(student.keys())               #Note- Returns all the keys of the dictionary.

#2) Value method:
print(student.values())             #Note- Returns all the values of the dictionary.

#3) Items method:
print(student.items())              #Note- Returns the keys and values in pairs of (keys,values) in form of tuples.

#4) get method:
print(student["name"])              #Note- Normally it will return us the name as "Azhar"
#print(student["name2"])            #Note- Here it will be an error because there is no key as "name2" in the dictionary.
print(student.get("name2"))         #Note- It will not give us error rather it will return "none".

#5) update method:
student.update({"Rollno." : 2})     #Note- Here i updated the dictionary "student" and added a new key and value.
print(student)

new = {
    "Rollno." : 4
}
student.update(new)                 #Note- Here i updated the dictionary "student" and added a new key and value through new dictionary.
print(student)