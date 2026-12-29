import pickle

roll = int(input("Enter Roll No: "))
name = input("Enter Name: ")
marks = int(input("Enter Marks: "))

student = {"Roll No": roll, "Name": name, "Marks": marks}

file = open("student.dat", "wb")
pickle.dump(student, file)
file.close()

file = open("student.dat", "rb")
data = pickle.load(file)
file.close()

print("Data from binary file:")
print(data)