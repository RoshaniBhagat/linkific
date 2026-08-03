from faker import Faker
import pandas as pd
import random
import os

fake = Faker("en_IN")

os.makedirs("Day_20/data/hr", exist_ok=True)

# ---------------- Departments ----------------
department_names = [
    "HR",
    "Finance",
    "IT",   
    "Marketing",
    "Sales"
]

departments = []

for i, dept in enumerate(department_names, start=1):
    departments.append({
        "department_id": i,
        "department_name": dept
    })

departments_df = pd.DataFrame(departments)

# ---------------- Employees ----------------
employees = []

designations = [
    "Manager",
    "Developer",
    "Analyst",
    "Executive",
    "Engineer"
]

for i in range(1, 101):
    dept_id = random.randint(1, 5)
    salary = random.randint(25000, 100000)

    employees.append({
        "employee_id": i,
        "name": fake.name(),
        "email": fake.email(),
        "department_id": dept_id,
        "designation": random.choice(designations),
        "salary": salary,
        "hire_date": fake.date_between(
            start_date="-5y",
            end_date="today"
        )
    })

employees_df = pd.DataFrame(employees)

# ---------------- Save CSV ----------------
departments_df.to_csv(
    "Day_20/data/hr/departments.csv",
    index=False
)

employees_df.to_csv(
    "Day_20/data/hr/employees.csv",
    index=False
)

print("HR dataset generated successfully!")