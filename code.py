import pandas as pd
import numpy as np

df =pd.read_csv('project.csv.txt')

print('before data cleaning')
print(df)

print('where are the empty spots?')
print(df.isnull())

print('replacing age with the mean:')
df['age'] = df['age'].fillna(df['age'].mean())
df['score'] = df['score'].fillna(df['score'].mean())
print(df)
df['feature'] = 'youre amazing'

print('or a score higher than 50, or an age under 30')
print(df[(df['score'] >50) | (df['age'] <30)])

print('average score:')
df['average score'] =  df['score'].mean()
print(df['average score'])


print('sorting age from highest to lowest:')
print(df.sort_values('age', ascending = False))


print('sorting score from lowest to highest')
print(df.sort_values('score'))


df.to_csv('the first project' , index = False)
print('the project was completed!')
