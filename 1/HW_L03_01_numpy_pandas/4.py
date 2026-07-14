import pandas
print("="*100)

print("TITANIC DATASET - EXPLORATORY DATA ANALYSIS")
print("="*100)

print("1. LOADING DATA")
print("="*100)

url="https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df=pandas.read_csv(url)

print("First 5 rows of the dataset:")
print(df.head())
print("="*100)


print("2. INITIAL INSPECTION")
print("="*100)

print("Dataset info (data types and missing values):")
print(df.info())
print("="*100)

print("Descriptive statistics for numerical columns:")
print(df.describe())
print("="*100)


print("3. DATA SELECTION")
print("="*100)


survived_column=df['Survived']
print(f"Survived column (first 10 rows):\n{survived_column.head(10)}")
print(f"Data type of Survived column:\n{survived_column.dtypes}")
print("="*100)


selected_cols=df[['Pclass','Sex','Age']]
print(f"Selected columns (Pclass, Sex, Age) - first 10 rows:\n{selected_cols.head(10)}")
print("="*100)


print(f"Passenger with index 3 (using loc):\n{df.loc[3]}")
print("="*100)


print(f"First 5 passengers and first 3 columns (using iloc):\n{df.iloc[:5,:3]}")
print("="*100)



print("4. FILTERING DATA WITH BOOLEAN MASKING")
print("="*100)


survived_mask=df['Survived']==1
num_survived=survived_mask.sum()
print(f"Number of passengers who survived:\n{num_survived}")
print("="*100)


survivors=df[survived_mask]
print(f"Survivors dataframe - shape:\n{survivors.shape}")
print(f"First 5 survivors:\n{survivors.head()}")
print("="*100)


male_survivors_mask=(survivors['Sex']=='male')
num_male_survivors=male_survivors_mask.sum()
print(f"Number of male survivors:\n{num_male_survivors}")
print("="*100)


first_class_old_mask=(df['Pclass']==1)&(df['Age']>50)
first_class_old=df[first_class_old_mask]
print(f"First class passengers older than 50 - shape:\n{first_class_old.shape}")
print(first_class_old[['Name','Age','Pclass','Survived']])
print("="*100)


print("5. BONUS - ADDITIONAL INSIGHTS")
print("="*100)


survival_rate_gender=df.groupby('Sex')['Survived'].mean()
print(f"Survival rate by gender:\n{survival_rate_gender}")
print("="*100)


survival_rate_class=df.groupby('Pclass')['Survived'].mean()
print(f"Survival rate by passenger class:\n{survival_rate_class}")
print("="*100)


avg_age_survived=df[df['Survived']== 1]['Age'].mean()
avg_age_not_survived=df[df['Survived']==0]['Age'].mean()
print(f"Average age of survivors:\n{avg_age_survived:.2f}")
print(f"Average age of non-survivors:\n{avg_age_not_survived:.2f}")
print("="*100)