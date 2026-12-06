import csv

data = [
    ["student_id","name","python","sql","powerbi","city"],
    [1,"Rahul",85,80,90,"Pune"],
    [2,"Amit",70,75,65,"Mumbai"],
    [3,"Priya",95,90,92,"Pune"],
    [4,"Neha",60,70,75,"Nashik"],
    [5,"Rohan",80,85,78,"Mumbai"],
    [6, "Sneha",88,92,85,"Pune"],
    [7,"Karan",55,60,65,"Nashik"],
    [8,"Pooja",90,88,95,"Mumbai"],
]


with open ("students.csv","w",newline="") as fp:
    w = csv.writer(fp)
    w.writerows(data)

with open ("students.csv","r",newline="") as fp:
    reader = csv.DictReader(fp)

    students = list(reader)

    print(students)

#calculate total marks of each student

for student in students:
    python = int(student["python"])
    sql = int(student["sql"])
    powerbi = int(student["powerbi"])

    total = python + sql + powerbi
    print(student["name"],total)

#calculate average marks

for student in students:
    marks = [
        int(student["python"]),
        int(student["sql"]),
        int(student["powerbi"]),
    ]

    average = sum(marks) / len(marks)
    print(student["name"],average)

#find topper

topper = ""

highest_marks = 0

for student in students:

    total = (
        int(student["python"]) +
        int(student["sql"]) +
        int(student["powerbi"])
    )

    if total > highest_marks:
        highest_marks = total
        topper = student["name"]

        print("topper",topper)
        print("highest_marks",highest_marks)

    #Find students who scored above 80 average

    for student in students:

        marks = [
            int(student["python"]),
            int(student["sql"]),
            int(student["powerbi"]),
        ]

        average = sum(marks) / len(marks)

        if average > 80:
            print(student["name"],average)

#Save the analysis report in TXT file

with open ("report.txt","w") as fp:

    fp.write("STUDENT PERFORMANCE REPORT\n")

    fp.write("--------------------------\n")

    fp.write("Topper:" + topper + "\n")

    fp.write("Highest Marks:" + str(highest_marks) + "\n")

    print("Report generated successfully")












