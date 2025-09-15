# LESSON 4 STARTER CODE: VARIABLES AND DATA TYPES

# ========================================
# PART 1: Creating Variables Practice
# ========================================
name = "Will"
age = "15"
gpa = "3.8"
grade = "10"

print("Student Name:" + name)
# print("Student Age:" + age) str+int wont work
print("Student Age:", age)

# varibles can change
age = 17
# multiple assighnment
subject, period ="CS100", 1


# ========================================
# PART 2: Data Types Practice
# ========================================
# 4 main(primitive) data types
name = "Will" #str(string)
age = "15" #int(integer)
gpa = "3.8" #(float(decimal))
is_present = True #bool(Boolean(true/false))


#Check data types via type() function

print(f"Name:{name} Type:{name}")
print(f"Age:{age} Type:{age}")
print(f"Gpa:{gpa} Type:{gpa}")
print(f"Present:{is_present} Type:{is_present}")

# ========================================
# PART 3: Type Conversion Practice
# ========================================
#convert between types
grade_text ="95"
# grade_text2 = '"95'
print(f"Original:{grade_text} {type(grade_text)}")
grade_number = int(grade_text)
print(f"As Number:{grade_number} {type(grade_number)}")
gpa_number = float(gpa)
print(f"GPA: {gpa_number} {type(gpa_number)}")
gpa_text = str(gpa_number)

#practice with bool() function
print(f"bool(0) - {bool(0)}") #False
print(f"bool(1) - {bool(1)}") #True
print(f"bool(67) - {bool(67)}") #True
print(f"bool('') - {bool('')}") #false
print(f"bool('hi') - {bool('hi')}") #true
print(f"bool(' ') - {bool('hi')}") #true

# ========================================
# PART 4: Variable Operations Practice  
# ========================================

#Swapping variables

color1 = "red"
color2 = "blue"
color1, color2 = color2, color1

print(f"Color2:(color2)")



