import numpy as np
marks=np.array([
    [70,80,90],
    [60,75,85],
    [88,92,79],
    [55,65,70]
])
print("MarksArrays:")
print(marks)
print("Shape:",marks.shape)
print("Data Type:",marks.dtype)
print("Size:",marks.size)
print("First two students-Last subject:")
print(marks[:2,-1])
students_avg=np.mean(marks,axis=1)
print("Student averages:",students_avg)
subject_avg=np.mean(marks,axis=0)
print("Subject averages:",subject_avg)
grace_marks=marks+5
print("Grace Marks:")
print(grace_marks)
weights=np.array([0.3,0.3,0.4])
weighted_scores=np.dot(marks,weights)
print("Weighted scores:",weighted_scores)
arr=np.arange(12).reshape(3,4)
print("Reshaped Array:")
print(arr)