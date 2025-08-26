import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("students.csv")
df_cleaned = df.fillna(df.mean(numeric_only=True))
df_cleaned["Total"] = df_cleaned[["Math", "English", "Science"]].sum(axis=1)
plt.bar(df_cleaned["Name"], df_cleaned["Total"])
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.title("Bar Chart of Marks per Student")
plt.show()
