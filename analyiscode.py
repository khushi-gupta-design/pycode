import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("student.csv")

# Show data
print(df)

# Average marks
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

print("\nAverage Marks:")
print(df[["Name", "Average"]])

# Top student
top_student = df.loc[df["Average"].idxmax()]
print("\nTop Student:")
print(top_student["Name"])

# Bar chart
plt.bar(df["Name"], df["Average"])
plt.title("Average Marks of Students")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.show()