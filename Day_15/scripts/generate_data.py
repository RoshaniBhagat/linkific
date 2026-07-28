import pandas as pd
import numpy as np

np.random.seed(42)

# ------------------------
# Sales Dataset
# ------------------------

months = pd.date_range("2025-01-01", periods=12, freq="M")

sales = pd.DataFrame({
    "Month": months.strftime("%b"),
    "Sales": np.random.randint(10000, 50000, 12),
    "Profit": np.random.randint(3000, 12000, 12),
    "Orders": np.random.randint(200, 900, 12)
})

sales.to_csv("Day_15/data/sales_data.csv", index=False)

# ------------------------
# Employee Dataset
# ------------------------

employee = pd.DataFrame({
    "Employee_ID": range(1,201),
    "Age": np.random.randint(21,60,200),
    "Salary": np.random.randint(30000,120000,200),
    "Department": np.random.choice(
        ["HR","IT","Finance","Sales","Marketing"],200),
    "Gender": np.random.choice(["Male","Female"],200)
})

employee.to_csv("Day_15/data/employee_data.csv",index=False)

# ------------------------
# Student Dataset
# ------------------------

student = pd.DataFrame({
    "Student_ID": range(1,301),
    "Math": np.random.randint(40,100,300),
    "Science": np.random.randint(40,100,300),
    "English": np.random.randint(40,100,300)
})

student.to_csv("Day_15/data/student_data.csv",index=False)

# ------------------------
# Weather Dataset
# ------------------------

weather = pd.DataFrame({
    "Day": range(1,31),
    "Temperature": np.random.randint(18,40,30),
    "Humidity": np.random.randint(40,95,30),
    "Rainfall": np.random.randint(0,25,30)
})

weather.to_csv("Day_15/data/weather_data.csv",index=False)

# ------------------------
# Stock Dataset
# ------------------------

stock = pd.DataFrame({
    "Day": range(1,101),
    "Price": np.random.randint(100,250,100)
})

stock.to_csv("Day_15/data/stock_data.csv",index=False)

print("All datasets generated successfully!")