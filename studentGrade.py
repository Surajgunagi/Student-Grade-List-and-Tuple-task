student=['Suraj', 'Kiran', 'Lavesh', 'Sahil']
grades=[85, 92, 78, 90]

# indexing and slicing
print("student[-1]:", student[-1]) # indexing

# slicing
print("student[1:3]:", student[1:3]) # slicing

# nested list
student_info=[['Suraj', 85], ['Kiran', 92], ['Lavesh', 78], ['Sahil', 90]]
print("student_info[2][0]:", student_info[2][0]) # nested list indexing
\
# slicing
print("student_info[1:3]:", student_info[1:3]) # nested list slicing

#  list methods
print("\nList Methods Demonstration:")
print("original student lists:", student)
student.append('Sujit') # append method
print("after append:", student)

#sort method
student.sort()
print("after sort:", student)

# insert method
student.insert(2, 'Akshay')
print("after insert :", student)

# remove method
student.remove('Lavesh')
print("after removing:", student)

#count method
student.count('Kiran')
print(" count of kiran:",student.count('Kiran'))

#copy method
student.copy()
print("copied list:", student.copy())

#reverse method
student.reverse()
print(" after reverse:", student)

#pop method
student.pop()
print(" after pop:", student)


#  Tuple
print("\n Tuple concepts:")
student_tuple=("suraj", "kiran", "sujit", "amit")

# indexing
print("student_tuple indexing:", student_tuple[2])

# slicing
print("student_tuple slicing:", student_tuple[1:3])

# tuple methods
print("\nTuple Methods Demonstration:")

# count method
print(" count of 'sujit':", student_tuple.count('sujit'))

# repeat method
print(" tuple repeat:", student_tuple * 2)
# length method
print(" length of tuple:", len(student_tuple))


