# Student Marks Analysis
marks = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks)

print("Marks list:", marks)
print("List data type:", type(marks))
print("Marks tuple:", marks_tuple)
print("Tuple data type:", type(marks_tuple))

print("Highest marks:", max(marks))
print("Lowest marks:", min(marks))

# Count students with at least 40 marks without a loop
count = (marks[0] >= 40) + (marks[1] >= 40) + (marks[2] >= 40) + (marks[3] >= 40) + (marks[4] >= 40)
print("Students scoring at least 40:", count)

# Check the valid range before changing any marks
valid = min(marks) >= 0 and max(marks) <= 100
print("All marks are valid:", valid)

# Lists are mutable, so an element can be changed.
marks[0] = 85
print("Updated list:", marks)

# Tuples are immutable. Uncomment the next line to observe TypeError.
# marks_tuple[0] = 85
# A tuple element cannot be changed after creation.
