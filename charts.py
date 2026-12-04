import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

avg_salary = df.groupby("department")["salary"].mean()
print(round(avg_salary, 2))

fig, ax = plt.subplots(2, 2, figsize=(12, 10))

bars = ax[0, 0].bar(avg_salary.index, avg_salary.values)
ax[0, 0].set_title("Average Salary per Department")
ax[0, 0].set_xlabel("Department")
ax[0, 0].set_ylabel("Average Salary")
ax[0, 0].bar_label(bars, fmt="%.2f")

ax[0, 1].hist(df["salary"], bins=5)
ax[0, 1].set_title("Distribution of Salaries")
ax[0, 1].set_xlabel("Salary")
ax[0, 1].set_ylabel("Frequency")

departments = df["department"].unique()

for dept in departments:
    data = df[df["department"] == dept]
    ax[1, 0].scatter(data["id"], data["salary"], label=dept)

ax[1, 0].set_title("ID vs Salary by Department")
ax[1, 0].set_xlabel("ID")
ax[1, 0].set_ylabel("Salary")
ax[1, 0].legend(title="Department")

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

ax[1, 1].plot(months, sales, marker="o")
ax[1, 1].set_title("Monthly Sales")
ax[1, 1].set_xlabel("Month")
ax[1, 1].set_ylabel("Sales")

fig.subplots_adjust(
    left=0.08,
    right=0.98,
    bottom=0.08,
    top=0.93,
    hspace=0.5,
    wspace=0.3
)

plt.savefig("all_four_charts.png")
plt.show()