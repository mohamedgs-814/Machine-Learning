import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error,r2_score
import math
print("---Delivery Time Predictor---")

"Initializing Model and Data for Prediction Making"


def load_model():
    data=pd.read_csv("../Refernce_files_for_testing/delivery_data.csv")
    X=data[["distance_km","rain","items"]]
    y=data["delivery_time"]
    X_train,X_test,y_train,y_test=train_test_split(
        X,y,test_size=.25)

    return LinearRegression().fit(X_train,y_train),X_test,y_test,data

model,test_data,test_result,data=load_model()

"Predicting test data"
prediction=list(map(lambda x:math.ceil(x),model.predict(test_data)))

"Calculating Accuracy of Model"
mean_abs_err=mean_absolute_error(test_result,prediction)
r2=r2_score(test_result,prediction)
prediction=prediction[0]

print(f"Your Order will be in:{round(prediction,2)} min")
# print(f"Accuracy by Model:{(is_accurate/len(data)*100):.1f} %")
print(f"Mean Absolute Error:{mean_abs_err}")
print(f"Accuracy:{r2*100}")

