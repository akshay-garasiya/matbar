import matplotlib.pyplot as plt

employees = ["A", "B", "C", "D", "E"]
salary = [30000, 45000, 35000, 50000, 40000]

plt.bar(employees, salary)

plt.title("Employee Salaries")
plt.xlabel("Employees")
plt.ylabel("Salary")

plt.show()