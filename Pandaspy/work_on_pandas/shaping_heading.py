import pandas as pd

df=pd.read_csv(r"../../Refernce_files_for_testing/students_raw.csv")

print("---Getting Shape of  data---")
print(df.shape)
print(df)
print("\n---Head of data---")
print(df.head(3))

print("\n---Students Studied less than 6 hours and are failed---")
failed_students=df.loc[((df["hours_studied"]<6) & (df["final_score"]<40.0)),["name","hours_studied","final_score"]]
print(failed_students)
print(df["final_score"].min())

print(df.info())

print("---Print only that column if age is above 20 and below 30---")
#Both valid
mask=df[df["age"].isin([21,22,23,24,25,26,27,28,29,30])]
print(mask)
mask=df[(df["age"]>20) & (df["age"]<30)]
print(mask)

print("---Print only that column if age is  not above 20 ---")
mask=df[~(df["age"]>20)]
print(mask)
mask=df[~df["age"].isin([21,22,23,24,25,26,27,28,29,30])]
print(mask)