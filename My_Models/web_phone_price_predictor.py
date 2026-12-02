import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.metrics import mean_absolute_error,r2_score
import streamlit as st

data=pd.read_csv("../Refernce_files_for_testing/phones.csv")
data["brand"]=data["brand"].str.capitalize()
data=data.dropna().reset_index(drop=True)
# print(data.head())
# print(data.shape)

# "------------Converting Into Binary Form---------------"
def map_data(data):
    data["has_bill"]=data["has_bill"].map({"yes":1,"no":0}).reset_index(drop=True)
    data["has_box"]=(data["has_box"].map({"yes":1,"no":0})).reset_index(drop=True)
    data["condition"]=(data["condition"].map({"Excellent":4,"Good":3,"Fair":2,"Poor":1})).reset_index(drop=True)
map_data(data)
# print(data.to_string())
# 
# "--------------------Differntiating data---------------------"
numeric_col=["age_months","ram_gb","storage_gb","condition"]
category_col=["brand"]
binary_col=["has_box","has_bill"]


# "---------------Spliting Data To Train Model---------------"
X=data.drop(columns=["price_rs"])
y=data["price_rs"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42)


# "----------------Cleaning categories----------------------"
cat_clean=OneHotEncoder(drop="first",sparse_output=False,handle_unknown="ignore")
X_train_cat=cat_clean.fit_transform(X_train[category_col])
X_test_cat=cat_clean.transform(X_test[category_col])


# "----------------StandardScale Numeric Values-------------------"
scalar=StandardScaler()
scaled_numeric_col_train=scalar.fit_transform(X_train[numeric_col])
# print(scaled_numeric_col_train)
scaled_numeric_col_test=scalar.transform(X_test[numeric_col])

# "----------------Final Data-----------------"
def glue(num_part,cat_part,X_part):
    final_data=pd.concat([
        pd.DataFrame(num_part,columns=numeric_col),
        pd.DataFrame(cat_part,columns=cat_clean.get_feature_names_out()),
        X_part[binary_col].reset_index(drop=True)
    ],axis=1)
    return final_data

X_train_final=glue(scaled_numeric_col_train,X_train_cat,X_train)
X_test_final=glue(scaled_numeric_col_test,X_test_cat,X_test)


# "----------------Training Model-----------------------"
model=LinearRegression()
model.fit(X_train_final,y_train)

st.set_page_config(page_title="Phone Price Predictor")
st.title("Check An Estimated Price For How Much Your Old Phone Can be Selled💸\nYou Should Not Regret Later📲")
st.write("Enter the phones Specification,")

with st.form("phone_form",enter_to_submit=True):
    brand=st.text_input("Brand").strip().capitalize()
    condition=st.text_input("Condition Of Your Phones",value="good").strip().capitalize()

    strorage_gb=st.number_input("Storage (Gb)",min_value=32,value=64)
    ram_gb=st.number_input("RAM (Gb)",min_value=4,value=8)
    age_months=st.number_input("Age (months)",min_value=0,value=12)

    has_bill=st.checkbox("Has bill?")
    has_box=st.checkbox("Has Box?")

    submitted=st.form_submit_button("Predict Price",type="primary")

if submitted:
    valid_brands=set(cat_clean.categories_[0])
    
    if brand not in valid_brands:
        st.error(f"Unkown Brand. Choos one of: {sorted(valid_brands)}")

    my_phone=pd.DataFrame({
        "brand":[brand],
        "age_months":[age_months],
        "ram_gb":[ram_gb],
        "storage_gb":[strorage_gb],
        "condition":[condition],
        "has_box": ["yes" if has_box else "no"],
        "has_bill": ["yes" if has_bill else "no"]
    }
    )

    map_data(my_phone)
    my_phone_scaled_numeric_col=scalar.transform(my_phone[numeric_col])
    my_phone_cat_col=cat_clean.transform(my_phone[category_col])
    my_phone_final=glue(my_phone_scaled_numeric_col,my_phone_cat_col,my_phone)
    result_my_phone=model.predict(my_phone_final)[0]
    st.success(f"Your Phone Can be best selled at an Estimiated price of: ₹{result_my_phone:,.2f}")