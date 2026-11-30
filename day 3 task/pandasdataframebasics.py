import pandas as pd
import numpy as np
data={
    "id":[1,2,3,4,5,6,7,8],
    "name":["Arun","Priya","Rahul","Divya","Karthik","Meena","Suresh","Anitha"],
    "department":["Sales","HR","IT","IT","Finance","Sales","IT","HR"],
    "salary":[30000,45000,60000,75000,90000,52000,68000,48000],
    "city":["Chennai","Chennai","Banglore","Chennai","Mumbai","Banglore","Chennai","Mumbai"]
}
df=pd.DataFrame(data)
df.to_csv("employees.csv",index=False)
df=pd.read_csv("employees.csv")
print(df.head())
print(df.info())
print(df.describe())
print(df["name"])
print(df[["name","salary"]])
print("Chennai:",df.loc[df["city"]=="Chennai","name"].tolist())
print(df.iloc[0:3,1:3])
salary_filter=df[df["salary"]>50000]
print("Salary above 50000:",len(salary_filter),"employees")
it_filter=df[df["department"]=="IT"]
print("IT department:",it_filter["name"].tolist())
print("IT count:",len(it_filter))
arr=np.arange(24).reshape(2,3,4)
print(arr)
for i in range(2):
    print(arr[i].shape)