import csv
import json

names=["Arun","Priya","Rahul","Divya","Karthik"]

with open("name.txt","w")as f:
    for name in names:
        f.write(name+"\n")

with open("name.txt","r")as f:
    for i,line in enumerate(f,start=1):
        print(f"{i}.{line.strip()}")

students=[{"name":"Arun","marks":55},
          {"name":"Priya","marks":60},
          {"name":"Rahul","marks":72},
          {"name":"Divya","marks":88},
          {"name":"Karthik","marks":49},]     

with open("students.csv","w",newline="")as f:
    writer=csv.DictWriter(f,fieldnames=["name","marks"])
    writer.writeheader()
    writer.writerows(students)

above_60=[]
with open("students.csv","r")as f:
    reader=csv.DictReader(f)
    for row in reader:
        if int(row["marks"])>60:
            above_60.append(f"{row['name']}{row['marks']}")

print("Above 60:","|".join(above_60))

with open("students.json","w")as f:
    json.dump(students,f,indent=2)

with open("students.json","r")as f:
    loaded_students=json.load(f)

try:
    with open("missing.txt","r")as f:
        content=f.read()
except FileNotFoundError:
    print("missing.txt->File not fount")                