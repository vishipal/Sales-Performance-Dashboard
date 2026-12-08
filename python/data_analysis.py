
import pandas as pd


df = pd.read_csv("../dataset/Sample - Superstore.csv", encoding="latin1")


print("FIRST 5 ROWS:")
print(df.head())


print("\nDATASET SHAPE:")
print(df.shape)


print("\nCOLUMN NAMES:")
print(df.columns.tolist())


print("\nDATASET INFORMATION:")
df.info()


print("\nMISSING VALUES:")
print(df.isnull().sum())




print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())


df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%m/%d/%Y"
)


print("\nINVALID SALES:")
print((df["Sales"] < 0).sum())

print("\nINVALID QUANTITY:")
print((df["Quantity"] <= 0).sum())


print("\nUPDATED DATA TYPES:")
print(df[["Order Date", "Ship Date"]].dtypes)


df.to_csv(
    "../dataset/superstore_cleaned.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")
