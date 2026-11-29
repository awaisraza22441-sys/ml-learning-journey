import pandas as pd

# ==========================================
# Exercise 1: Sales Series (Default & Custom Index)
# ==========================================
print("--- Exercise 1: Sales Series ---")
import pandas as pd
sales = pd.Series([1200,1500,1800,2000,2500])
print(sales)
weekly_sales = pd.Series([1200,1500,1800,2000,2500], index= ["Monday","Tuesday","Wednesday","Thursday","Friday"])
print(weekly_sales)

# ==========================================
# Exercise 2 & 3: Employee DataFrame & Column Selection
# ==========================================
print("\n--- Exercise 2 & 3: Employee DataFrame ---")
import pandas as pd
company_data = {
    "Name":["Ali","Ahmed","Sara","Usman"],
    "Age":[22,25,23,27],
    "Salary":[35000,45000,40000,55000]
}
arranged_data = pd.DataFrame(company_data) 
print(arranged_data["Name"])
print(arranged_data["Salary"])
print(type(arranged_data["Salary"]))


# ==========================================
# Exercise 4: Student Marks Analysis
# ==========================================
print("\n--- Exercise 4: Student Marks Analysis ---")
import pandas as pd
students = {
    "Name": ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [75, 85, 92, 65, 88]
}
arranged_data = pd.DataFrame(students)
print(arranged_data)
students_marks= arranged_data["Marks"]
print(students_marks)
print(students_marks.mean())
print(students_marks.max())
