import  pandas as pd

# Loading CSV
data = pd.read_csv('2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv')
df = data["Primary Fur Color"].value_counts().reset_index()
df.columns = ["Fur Color", "Count"]
df.to_csv("squirrel_count.csv", index=False)

