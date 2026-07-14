================================================================================
NUMPY & PANDAS - DATA ANALYSIS PROJECTS
================================================================================

A collection of data analysis projects using NumPy and Pandas on the Titanic
dataset.

================================================================================
TECHNOLOGIES
================================================================================

- Python 3.x
- NumPy
- Pandas

================================================================================
FILES
================================================================================

1) 1.py - NumPy Basics

   Basic array operations: creation, indexing, reshaping, flattening, stacking.
   
   Sample code:
   feature_matrix = np.random.randint(10, size=(3, 4))
   print(feature_matrix[0:2, (-2, -1)])


2) 2.py - Statistics with NumPy

   Calculating mean, standard deviation, and data normalization.
   
   Sample code:
   mean_per_test = scores.mean(axis=0)
   normalized_scores = (scores - mean) / std


3) 3.py - Boolean Masking

   Filtering data using various conditions.
   
   Sample code:
   mask_above_95 = scores > 95
   high_performers = scores[mask_above_95]


4) 4.py - Titanic EDA

   Loading and exploring the Titanic dataset.
   
   Sample code:
   survival_rate = df.groupby('Sex')['Survived'].mean()
   # Female: 74% - Male: 19%


5) 5.py - Data Cleaning

   Handling missing values and changing data types.
   
   Sample code:
   df['Age'] = df['Age'].fillna(df['Age'].median())
   df['Pclass'] = df['Pclass'].astype('category')


6) 6.py - Feature Engineering

   Creating new features and performing group analysis.
   
   Sample code:
   df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
   df['Title'] = df['Name'].str.extract(r'([A-Za-z]+)\.')
   df['AgeGroup'] = df['Age'].apply(categorize_age)

================================================================================
HOW TO RUN
================================================================================

pip install numpy pandas

python 1.py
python 2.py
python 3.py
python 4.py
python 5.py
python 6.py

================================================================================
KEY INSIGHTS
================================================================================

Group          | Survival Rate
---------------+---------------
Female         | 74%
Male           | 19%
1st Class      | 63%
3rd Class      | 24%
Children       | ~50%
Adults         | ~38%

================================================================================
AUTHOR
================================================================================

Parham Quantum

================================================================================