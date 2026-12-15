import pandas as pd
df=pd.read_csv("employees.csv",skipinitialspace=True)

#missing Values before
rows_before= len(df)
missing_rows_before = df.isna().sum().sum()
dup_before = df.duplicated().sum()
# print(rows_before, "\n",missing_rows_before,"\n",dup_before)
# dropping the rows of empty name 
df = df.dropna(subset=["name"])

#filling with median of salary.
df["salary"] = df["salary"].fillna(df["salary"].median())

#filling the city column with mode.

df["city"]= df["city"].fillna(df["city"].mode()[0])

# Fixing data types
df["id"]= df["id"].astype(int)
df["salary"]=df["salary"].astype(float)
df['department'] = df['department'].astype('category')
df['city'] = df['city'].astype('category')

# standardise text
for col in ["name", "department", "city"] :
    df[col] = df[col].str.strip().str.title()

# Remove duplicates
df = df.drop_duplicates()    

# detecting outliers with IQR

q1= df["salary"].quantile(0.25)
q3= df["salary"].quantile(0.75)

iqr = q3-q1

lower_whisker = q1 - 1.5 * iqr
upper_whisker = q3 +1.5 *iqr

outlier =df[ (df["salary"]< lower_whisker) | (df["salary"]>upper_whisker)]
print ("Outlier\n",outlier["salary"])

df["is_outlier"] = (df["salary"] < lower_whisker) | (df["salary"] > upper_whisker)
# print(df)

# replace the salary with median
median = df["salary"].median()
print(median)

df.loc[outlier.index, "salary"] = median 

# print (df)

#After summary

rows_after= len(df)
missing_rows_after = df.isna().sum().sum()
dup_after = df.duplicated().sum()

print(f"Rows {rows_before} -> {rows_after} | Missing values {missing_rows_before} -> {missing_rows_after} | Duplicates {dup_before} -> {dup_after}")

#save cleaned data
df.to_csv("clean data.csv", index=False)
