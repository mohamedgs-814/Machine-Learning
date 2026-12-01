import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import math
print("---Delivery Time Predictor---")

"Initializing Model and Data for Prediction Making"


def load_model():
    data=pd.read_csv("../../Refernce_files_for_testing/delivery_data.csv")
    X=data[["distance_km","rain","items"]]
    y=data["delivery_time"]
    X_train,X_test,y_train,y_test=train_test_split(
        X,y,test_size=.25)

    return LinearRegression().fit(X_train,y_train),X_test,y_test,data

model,test_data,test_result,data=load_model()

"Predicting test data"

# distance=100
# rain=0
# items=3
# test_data=pd.DataFrame([[distance,rain,items]],index=["distance_km","rain","items"])

prediction=list(map(lambda x:math.ceil(x),model.predict(test_data)))
# print(prediction)
# print(test_result)
is_accurate=(prediction==test_result).sum()
prediction=prediction[0]

print(f"Your Order will be in:{round(prediction,2)} min")
# print(f"Accuracy by Model:{(is_accurate/len(data)*100):.1f} %")