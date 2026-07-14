import pandas
import numpy
print("="*100)


print("TITANIC DATASET - DATA CLEANING & PREPROCESSING")
print("="*100)


url="https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df=pandas.read_csv(url)

print("1. IDENTIFYING MISSING DATA")
print("="*100)


missing_data=df.isnull().sum()
print("Missing values in each column:")
print(missing_data)
print("="*100)


print("Columns with most missing values:")
print(missing_data[missing_data>0].sort_values(ascending=False))
print("="*100)


print("2. HANDLING MISSING DATA - DROPPING COLUMN")
print("="*100)


df_cleaned=df.drop('Cabin',axis=1)
print(f"Original DataFrame shape:\n{df.shape}")
print(f"New DataFrame shape (after dropping 'Cabin'):\n{df_cleaned.shape}")
print("Columns in df_cleaned:")
print(df_cleaned.columns.tolist())
print("="*100)


print("3. HANDLING MISSING DATA - FILLING AGE")
print("="*100)


age_median=df_cleaned['Age'].median()
print(f"Median age of passengers:\n{age_median}")


print(f"Missing Age values before filling:\n{df_cleaned['Age'].isnull().sum()}")
df_cleaned['Age']=df_cleaned['Age'].fillna(age_median)
print(f"Missing Age values after filling:\n{df_cleaned['Age'].isnull().sum()}")
print("="*100)


print("4. HANDLING MISSING DATA - FILLING EMBARKED")
print("="*100)


embarked_mode=df_cleaned['Embarked'].mode()[0]
print(f"Mode of Embarked column:\n{embarked_mode}")


print(f"Missing Embarked values before filling:\n{df_cleaned['Embarked'].isnull().sum()}")
df_cleaned['Embarked']=df_cleaned['Embarked'].fillna(embarked_mode)
print(f"Missing Embarked values after filling:\n{df_cleaned['Embarked'].isnull().sum()}")
print("="*100)


print("5. VERIFYING NO MISSING VALUES REMAIN")
print("="*100)


final_missing=df_cleaned.isnull().sum()
print("Missing values after cleaning:")
print(final_missing[final_missing>0] if any(final_missing>0) else "No missing values found in any column!")
print("="*100)


print("6. CHANGING DATA TYPE - PCLASS")
print("="*100)


print(f"Current data type of 'Pclass':\n{df_cleaned['Pclass'].dtype}")
print(f"Unique values in Pclass:\n{df_cleaned['Pclass'].unique()}")


df_cleaned['Pclass']=df_cleaned['Pclass'].astype('category')


print(f"New data type of 'Pclass':\n{df_cleaned['Pclass'].dtype}")
print("="*100)


print("7. FINAL DATAFRAME INFO")
print("="*100)


print(df_cleaned.info())
print("="*100)


print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("="*100)