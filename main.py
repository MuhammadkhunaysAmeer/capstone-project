import numpy as np
inport pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("penguins_size.csv")
sns.get_dataset_names()
df = sns.load_dataset("penguins")
df.head(10)
df.tail()
df.isnull().sum()
df.describe().T
df.describe()
df.info()
df.isnull().sum()

df.describe(include="all")
af.corr()
sns.heatamp(df.corr(),cmap = 'Wistia', annot = True)
df.hist(fidsize=(12,8))
plt.show()
df.plot(kind="box",subplots = True, layout=(3,2),sharex=False,figsize=(8,12))
plt.show()
def.sex.value_counts()
def.island.value_counts()
df.species.value_counts()
sns.countplot(data=df,X='sex',palette='summer')
sns.countplot(data=df,x='island,palette='RdPu)
sns.countplot(data=df,x='species',palette='autumn')
sns.pairplot(data = df, x = 'sex',palette = 'rocket', hue='species'  )
sns.countplot(data=df,x='island',hue = 'species', palette='husl')
sns.countplot(data=df,x = 'island',hue = 'sex',palette='spring')
sns.pairplot(data=df,hue='species',palette='mako')
     
              