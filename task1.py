import matplotlib.pyplot as plt
import pandas as pd
df=pd.read_csv("employees.csv")
#bars
department = df.groupby("department")["salary"].mean()
plt.bar(department.index,department.values,label="Salary")
plt.xlabel("department")
plt.ylabel("Avg salary")
plt.title("Average dep salary")
plt.legend()
plt.show()
# histogram
salary=df["salary"]
plt.hist(salary,bins=5,label="salary")
plt.title("Salary Chart of employees")
plt.xlabel("salary")
plt.ylabel("Employee count")
plt.legend()
plt.show() 
# scatter plot
for dep,group in df.groupby("department"):
    plt.scatter(group["id"],group["salary"],label=dep)
plt.title("Id Vs Salary")
plt.xlabel("Id")
plt.ylabel("Salary")
plt.grid(True)
plt.legend()
plt.show()
#line
sales= [12, 15, 14, 18, 22, 25 ]
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
plt.plot(months,sales,marker='o',label="Sales")
plt.title("Monthly Sales (Jan to Jun)")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)
plt.legend()
plt.show()
