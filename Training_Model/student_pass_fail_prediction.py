from sklearn.linear_model import LogisticRegression
import pandas as pd

print("---My First Trained Model---")

data=pd.read_csv("../../Refernce_files_for_testing/students_data.csv")

"---Filtering Data---"
data=data.dropna(subset={"hours_studied","attendance_percent","previous_exam_score","result"})
data["attendance_percent"]=data["attendance_percent"].astype(str).str.strip("%").astype(float)

"---Initializing Model---"
model=LogisticRegression()

X=data[["hours_studied","attendance_percent","previous_exam_score"]]
y=data["result"]

"---Training Model---"
model.fit(X,y)

passed=((model.predict(X))==y).sum()

print("Student Checked:",len(data))
print("Total Students Passed:",passed)
print("Accuracy of Model:",passed/len(data)*100,"%")


print()
print("I never wrote a rule. Look what it figured out on its own:")
for name, weight in zip(X.columns, model.coef_[0]):
    print(f"   {name:<15} importance = {weight:+.3f}")

print(X.columns)
print(model.coef_[0])