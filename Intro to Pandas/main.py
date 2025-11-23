import numpy as np
import pandas as pd

titanic_df = pd.read_csv("Datasets/titanic.csv")

# LOC | Label Based Data
# adults = titanic_df[titanic_df["Age"] > 18]
# adult_names = adults["Name"]
# print(adult_names)

# adults = titanic_df.loc[titanic_df["Age"] > 18, "Name"]
# print(adults)

# ILOC | Integer Location 
# print(titanic_df.iloc[0,2])
# print(titanic_df.iloc[8:23, 2:5])
# print(titanic_df.iloc[:,2])
# print(titanic_df.iloc[779, :])

# Modifying Data
# titanic_df.iloc[555, 2] = "Rashmi"
# # print(titanic_df.iloc[557, :])

# titanic_df.to_csv("Rashmi_Titanic.csv")

# Maximum
fare = titanic_df["Fare"].max()
survived = titanic_df[titanic_df["Fare"] > 500]
print(survived)