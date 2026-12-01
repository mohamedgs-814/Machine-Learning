import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.metrics import mean_absolute_error,r2_score

data=pd.read_csv("../Refernce_files_for_testing/phones.csv")
data["brand"]=data["brand"].str.capitalize()
data=data.dropna().reset_index(drop=True)
# print(data.head())
# print(data.shape)

"------------Converting Into Binary Form---------------"
def map_data(data):
    data["has_bill"]=data["has_bill"].map({"yes":1,"no":0}).reset_index(drop=True)
    data["has_box"]=(data["has_box"].map({"yes":1,"no":0})).reset_index(drop=True)
    data["condition"]=(data["condition"].map({"Excellent":4,"Good":3,"Fair":2,"Poor":1})).reset_index(drop=True)
map_data(data)
# print(data.to_string())

"--------------------Differntiating data---------------------"
numeric_col=["age_months","ram_gb","storage_gb","condition"]
category_col=["brand"]
binary_col=["has_box","has_bill"]


"---------------Spliting Data To Train Model---------------"
X=data.drop(columns=["price_rs"])
y=data["price_rs"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42)


"----------------Cleaning categories----------------------"
cat_clean=OneHotEncoder(drop="first",sparse_output=False,handle_unknown="ignore")
X_train_cat=cat_clean.fit_transform(X_train[category_col])
X_test_cat=cat_clean.transform(X_test[category_col])


"----------------StandardScale Numeric Values-------------------"
scalar=StandardScaler()
scaled_numeric_col_train=scalar.fit_transform(X_train[numeric_col])
# print(scaled_numeric_col_train)
scaled_numeric_col_test=scalar.transform(X_test[numeric_col])

"----------------Final Data-----------------"
def glue(num_part,cat_part,X_part):
    final_data=pd.concat([
        pd.DataFrame(num_part,columns=numeric_col),
        pd.DataFrame(cat_part,columns=cat_clean.get_feature_names_out()),
        X_part[binary_col].reset_index(drop=True)
    ],axis=1)
    return final_data

X_train_final=glue(scaled_numeric_col_train,X_train_cat,X_train)
X_test_final=glue(scaled_numeric_col_test,X_test_cat,X_test)


"----------------Training Model-----------------------"
model=LinearRegression()
model.fit(X_train_final,y_train)

result=model.predict(X_test_final)

print("Final Conclusion:")
print(f"\tMean Absolute Error:{mean_absolute_error(y_test,result):,.2f}")
print(f"\tR2:{r2_score(y_test,result):.2f}")
print(f"\tIntercept: ₹{model.intercept_:,.2f}")


feature=X_train_final.columns
weight=model.coef_

print("\nWeights Assigned to Each Feature:\n")
weight_df=pd.DataFrame({
    "Final_features":[*feature],
    "Weights_assigned":[*weight]
}).sort_values(by="Weights_assigned", key=abs, ascending=True).reset_index(drop=True)

print(weight_df.to_string())
my_phone=pd.DataFrame({
    "brand":["Oneplus"],
    "age_months":[4],
    "ram_gb":[8],
    "storage_gb":[256],
    "condition":["Excellent"],
    "has_box":["yes"],
    "has_bill":["yes"]
}
)



map_data(my_phone)
my_phone_scaled_numeric_col=scalar.transform(my_phone[numeric_col])
my_phone_cat_col=cat_clean.transform(my_phone[category_col])
my_phone_final=glue(my_phone_scaled_numeric_col,my_phone_cat_col,my_phone)

result_my_phone=model.predict(my_phone_final)
print(f"\nYour Mobile Phone can be best selled at an estimated price of : ₹{result_my_phone[0]:.2f}")


