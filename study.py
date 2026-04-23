import pandas as pd
import matplotlib.pyplot as platform

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

data={
  "hours_std":[1,2,3,4,5,6,7,8], 
    "exm_marks":[35,45,50,55,60,65,75,80]
}

df =pd.DataFrame(data)

print("dataset")
print(df)