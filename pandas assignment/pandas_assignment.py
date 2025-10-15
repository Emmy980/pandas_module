import pandas as pd
## SECTION A:
# Load the dataset
df = pd.read_csv('students_scores (1).csv')
print(df.head())  # first 5 rows

# Total number of rows and columns
print(df.shape)

# Check for missing values
print(df.isnull().sum())

# Fill missing values in each score column with the average
for subject in ['math', 'english', 'physics', 'chemistry', 'biology']:
    df[subject] = df[subject].fillna(df[subject].mean())

# Save the clean dataset
df.to_csv('students_scores_clean.csv', index=False)


## SECTION B: Data Analysis
# display the summary data using .describe()
print(df.describe())
# mean: average score
# std: standard deviation 
# 25%: first quartile
# 50%: second quartile or median
# 75%: third quartile


## calculate and print the mean score and the standard deviation for each subject
for subject in ['math', 'english', 'physics', 'chemistry', 'biology']:
    mean_score = df[subject].mean()
    std_dev = df[subject].std()
    print(f"{subject.capitalize()} - Mean: {mean_score}, Standard Deviation: {std_dev}")

## create a column total that adds up all subjects for each student
df['total'] = df[['math', 'english', 'physics', 'chemistry', 'biology']].sum(axis=1)

## create another column named average that divides the total by the number of subjects
df['average'] = df['total'] / 5

## display only students whose average score is above 70
high_achievers = df[df['average'] > 70]
print(high_achievers)

## sort the dataset by average in decending order
sorted_df = df.sort_values(by='average', ascending=False)
print(sorted_df)

## find the student with the highest and lowest total
highest_total_student = df.loc[df['total'].idxmax()]
lowest_total_student = df.loc[df['total'].idxmin()]
print("Student with highest total:", highest_total_student)
print("Student with lowest total:", lowest_total_student)