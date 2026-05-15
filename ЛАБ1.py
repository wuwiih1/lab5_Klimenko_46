# https://github.com/datasciencedojo/datasets/blob/master/titanic.csv
import pandas as pd
import matplotlib.pyplot as plt

# 1)Виведіть загальну інформацію про зазначену базу даних.

df = pd.read_csv('titanic.csv')
print(df.info())

# 2)Виведіть перші 5 та останні 10 записів.
print(df.head(5))
print(df.tail(10))

# 3)Виведіть тільки тих хто не вижив після катастрофи та збережіть інформацію у окремий DataFrame.
df_not_survived = df[df['Survived'] == 0]
print(df_not_survived)

# 4)До яких класів білетів переважно належали ці люди.
print(df_not_survived['Pclass'].value_counts())

# 5)Побудуйте стовпчасту діаграму, яка показувала кількість дітей, підлітків, молодих людей, людей працездатного віку та пенсійного віку, що не вижили після трагедії.
plt.bar(df_not_survived['Age'].value_counts().index, df_not_survived['Age'].value_counts().values)
plt.xlabel('Age')
plt.ylabel('Count')
plt.title('Distribution of Ages for Non-Survivors')
plt.show()
