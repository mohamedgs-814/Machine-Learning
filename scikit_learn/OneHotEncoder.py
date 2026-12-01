import pandas as pd
from sklearn.preprocessing import OneHotEncoder,StandardScaler,MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,r2_score

#Student_data.csv contains result as pass/fail chaning into 1's and 0's

data=pd.read_csv(r"D:\Python_AI\MACHINE LEARNING COURSE\Refernce_files_for_testing\students_files.csv")
# print(data.head())
# print(data.info())
print("---Before converting into mathematical form---")
print("---Parent Education---")
print(data["parent_education"].head(5))
print("---Result---")
print(data["result"].head(4))

print("---After converting into mathematical form---")
data["result"]=data["result"].map({"Pass":1,"Fail":0})
data["gender"]=data["gender"].map({"Male":1,"Female":0})
data["internet_access"]=data["internet_access"].map({"Yes":1,"No":0})
data["extracurricular"]=data["extracurricular"].map({"Yes":1,"No":0})

"SPLITTING DATA"
X=data.drop(columns=["name","result"])
y=data["result"]

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42)


#In data there is a column parent_education with 3 different values(category column)
#model can only understand numeric values
#Solution

numeric_col=["age","attendance_percent","hours_studied","previous_exam_score","assignment_score","sleep_hours"]
binary_col=["gender","internet_access","extracurricular"]
category_col=["parent_education"]  #more than two values
# print(data.head())

#Filtering category column
#There are three different categories in parent_education
"""
    Post-Graduate   High School     Graduate
        1               0               0
        0               1               0
        0               0               1
"""
cleaner=OneHotEncoder(drop='first',sparse_output=False) #drop first column (post graduate)
cleaned_columns_train=cleaner.fit_transform(X_train[category_col]) #Transfers 3 caterogy into 3 columns 
cleaned_columns_test=cleaner.transform(X_test[category_col]) #Transfers 3 caterogy into 3 columns 
print(cleaner.categories_)
print(cleaner.get_feature_names_out())

"Note:"
"Difference between fit_transform and transform"
"Fir_tranform=Learns the required params from data and then transformed data"
"Transfrom=uses already learned parameters to transfrom data"
print(X_train)
print("Columns in cleaned data:",cleaner.get_feature_names_out()) #Column name for cleaned categories


"-------------------------------------------------------------------------------------------------------------------------------------------------------------------------"
"SCALING"
# data.describe()
#NORMALIZATION Scaling between 0-1
'''
Xnew= X-min/(max-min)

'''
squeeze_numerics=MinMaxScaler()
change_numeric_col_train=squeeze_numerics.fit_transform(X_train[numeric_col])
change_numeric_col_test=squeeze_numerics.transform(X_test[numeric_col])

#STANDARDIZATION(Z-SCORE) How far is the number from its mean,numeric(how much far from average) negative means below avg,+ve means above average
'''
Z= X-mean/standard deviation
'''
# print(data.to_string())
scaler=StandardScaler()
numeric_col_change_train=scaler.fit_transform(X_train[numeric_col])
numeric_col_change_test=scaler.transform(X_test[numeric_col])

# print(scaler.mean_.tolist())
# print(scaler.scale_.tolist())

"---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------"
#Now getting ready all cleaned data to train model
def ready(num_cols,cat_cols,X_left):
    return pd.concat([
        pd.DataFrame(num_cols,columns=numeric_col),
        pd.DataFrame(cat_cols,columns=cleaner.get_feature_names_out()),
        X_left[binary_col].reset_index(drop=True)

    ],axis=1
    )

X_train_final=ready(numeric_col_change_train,cleaned_columns_train,X_train[binary_col])
X_test_final=ready(numeric_col_change_test,cleaned_columns_test,X_test[binary_col])


# print(train_X.head(10).to_string())
# print(X_train.head(10).to_string())



"----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------"
#Training model

model=LinearRegression()

model.fit(X_train_final,y_train)

pred_result=model.predict(X_test_final)

print("Results:",pred_result)
print("Mean Absolute Error:",round(mean_absolute_error(y_test,pred_result),2))
print("R2:",round(r2_score(y_test,pred_result),3))


