import pandas  as pd 

df = pd . read_cvs("sales.csv")
df =df.dropna(subset=["units" ,unit_price"])
df["region"] = df[region"].str.title()
df[dates"] =pd.to_datetime(df{"unit_price]
df[revenue"] = df[units"] * df [unit_price"]

by region =df.groupby(region")["revenue"].sum().sort_values(ascending=fasle) 
print(by_region)
