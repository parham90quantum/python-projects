import pandas
import numpy
import re
print("="*100)

print("TITANIC DATASET - FEATURE ENGINEERING & GROUP ANALYSIS")
print("="*100)


url="https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df=pandas.read_csv(url)


df_cleaned=df.drop('Cabin',axis=1)
age_median=df_cleaned['Age'].median()
df_cleaned['Age']=df_cleaned['Age'].fillna(age_median)
embarked_mode=df_cleaned['Embarked'].mode()[0]
df_cleaned['Embarked']=df_cleaned['Embarked'].fillna(embarked_mode)


print("1. CREATING NEW FEATURE - FAMILY SIZE")
print("="*100)


df_cleaned['FamilySize']=df_cleaned['SibSp']+df_cleaned['Parch']+1
print(f"First 10 rows with new 'FamilySize' feature:")
print(df_cleaned[['Name','SibSp','Parch','FamilySize']].head(10))
print(f"FamilySize statistics:")
print(f"Min: {df_cleaned['FamilySize'].min()}, Max: {df_cleaned['FamilySize'].max()}, Mean: {df_cleaned['FamilySize'].mean():.2f}")
print("="*100)


print("2. EXTRACTING TITLES FROM NAMES")
print("="*100)


df_cleaned['Title']=df_cleaned['Name'].str.extract(r'([A-Za-z]+)\.',expand=False)

print(f"First 10 rows with extracted titles:")
print(df_cleaned[['Name','Title']].head(10))

print(f"Unique titles in the dataset:")
unique_titles=df_cleaned['Title'].unique()
print(sorted(unique_titles))

print(f"Title counts:")
print(df_cleaned['Title'].value_counts())
print("="*100)


print("3. GROUP ANALYSIS - SURVIVAL RATES")
print("="*100)


survival_by_sex = df_cleaned.groupby('Sex')['Survived'].mean()
print(f"Survival rate by Sex:")
print(survival_by_sex)

print("="*100)
print(f"→ {'Women' if survival_by_sex['female'] > survival_by_sex['male'] else 'Men'} had a higher survival rate!")
print("="*100)


survival_by_class=df_cleaned.groupby('Pclass')['Survived'].mean()
print(f"Survival rate by Passenger Class:")
print(survival_by_class)

print("="*100)
best_class=survival_by_class.idxmax()
print(f"→ Class {best_class} had the highest survival rate with {survival_by_class[best_class]:.2%}")
print("="*100)


survival_by_sex_class=df_cleaned.groupby(['Pclass','Sex'])['Survived'].mean()
print(f"Survival rate by Passenger Class and Sex:")
print(survival_by_sex_class)
print("="*100)


max_group=survival_by_sex_class.idxmax()
max_rate=survival_by_sex_class.max()
print(f"→ The group with highest survival rate: Class {max_group[0]}, {max_group[1]} ({max_rate:.2%})")
print("="*100)


print("4. CREATING AGE GROUPS (CHILD/ADULT/SENIOR)")
print("="*100)


def categorize_age(age):
    if age<18:
        return 'Child'
    elif age<65:
        return 'Adult'
    else:
        return 'Senior'


df_cleaned['AgeGroup']=df_cleaned['Age'].apply(categorize_age)

print(f"First 10 rows with AgeGroup:")
print(df_cleaned[['Name', 'Age', 'AgeGroup']].head(10))

print(f"AgeGroup distribution:")
print(df_cleaned['AgeGroup'].value_counts())

print(f"Survival rate by AgeGroup:")
survival_by_agegroup=df_cleaned.groupby('AgeGroup')['Survived'].mean()
print(survival_by_agegroup)
print("="*100)


print("5. ADDITIONAL INSIGHTS - COMBINED ANALYSIS")
print("="*100)


print(f"Survival rate by Family Size:")
family_survival=df_cleaned.groupby('FamilySize')['Survived'].mean()
print(family_survival)


print("="*100)
best_family_size=family_survival.idxmax()
print(f"→ Passengers with family size {best_family_size} had the highest survival rate ({family_survival[best_family_size]:.2%})")
print("="*100)


print(f"Survival rate by Title (top 10):")
title_survival=df_cleaned.groupby('Title')['Survived'].mean().sort_values(ascending=False)
print(title_survival.head(10))
print("="*100)


print("6. FINAL DATAFRAME INFO WITH NEW FEATURES")
print("="*100)

print(f"DataFrame shape:\n{df_cleaned.shape}")
print(f"New features added:")
print(f"- FamilySize:\n{df_cleaned['FamilySize'].nunique()} unique values")
print(f"- Title:\n{df_cleaned['Title'].nunique()} unique values")
print(f"- AgeGroup:\n{df_cleaned['AgeGroup'].nunique()} unique values")

print(f"Final columns:")
print(df_cleaned.columns.tolist())
print("="*100)


print("FEATURE ENGINEERING & GROUP ANALYSIS COMPLETED SUCCESSFULLY!")
print("="*100)
