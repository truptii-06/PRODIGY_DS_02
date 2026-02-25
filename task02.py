import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/titanic.csv")

# 1️⃣ Basic understanding
print(df.head())
print(df.info())
print(df.describe())

# 2️⃣ Missing values check
print(df.isnull().sum())

# 3️⃣ Data cleaning
df['Age'].fillna(df['Age'].median(), inplace=True)
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

# 4️⃣ Survival count
sns.countplot(x='Survived', data=df)
plt.title("Survival Count")
plt.savefig("output/survival_count.png")
plt.show()

# 5️⃣ Survival by Gender
sns.countplot(x='Sex', hue='Survived', data=df)
plt.title("Survival by Gender")
plt.savefig("output/survival_by_gender.png")
plt.show()

# 6️⃣ Age distribution
plt.hist(df['Age'], bins=20)
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")
plt.savefig("output/age_distribution.png")
plt.show()

# 7️⃣ Survival by Passenger Class
sns.countplot(x='Pclass', hue='Survived', data=df)
plt.title("Survival by Passenger Class")
plt.savefig("output/survival_by_class.png")
plt.show()
