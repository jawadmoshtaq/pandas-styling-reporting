import pandas as pd
import numpy as np

data = {
    "employee": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Helen",
                 "Ivan", "Julia", "Kevin", "Laura"],
    "department": ["IT", "HR", "IT", "Finance", "HR", "Finance",
                   "IT", "HR", "Finance", "IT", "HR", "Finance"],
    "age": [23, 25, 22, 30, 28, 35, 26, 24, 29, 31, 27, 34],
    "salary": [5000, 4500, 5200, 6000, 4800, 6500,
               5100, 4700, 6200, 5400, 4600, 6800],
    "experience_years": [1, 2, 1, 5, 3, 7, 2, 2, 4, 3, 2, 8]
}

df = pd.DataFrame(data)

print(df)
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.head())
print(df.tail())
print(df.isna().sum())
print(df.sort_values(by="salary", ascending=False))

average_salary = df["salary"].mean()
print(average_salary)
print(df[df["salary"] > average_salary])

avg_salary_dept = df.groupby("department")["salary"].mean()
print(avg_salary_dept)

print(df.groupby("department")["employee"].count())
print(df.loc[df["experience_years"].idxmax()])

df["salary_per_year"] = df["salary"] / df["experience_years"]
print(df)

salary_style = df.style.background_gradient(subset=["salary"], cmap="Blues")
salary_style.to_html("outputs/salary_gradient.html")

def highlight_max(s):
    is_max = s == s.max()
    return ["background-color: lightgreen" if v else "" for v in is_max]

max_salary_style = df.style.apply(highlight_max, subset=["salary"])
max_salary_style.to_html("outputs/salary_max_highlight.html")

def highlight_min(s):
    is_min = s == s.min()
    return ["background-color: lightcoral" if v else "" for v in is_min]

min_salary_style = df.style.apply(highlight_min, subset=["salary"])
min_salary_style.to_html("outputs/salary_min_highlight.html")

currency_style = df.style.format({"salary": "${:,.0f}"})
currency_style.to_html("outputs/salary_currency_format.html")

no_index_style = df.style.hide(axis="index")
no_index_style.to_html("outputs/no_index_table.html")

avg_salary_style = avg_salary_dept.to_frame().style.background_gradient(cmap="Greens")
avg_salary_style.to_html("outputs/avg_salary_per_department.html")

def highlight_above_6000(v):
    return "background-color: lightgreen" if v > 6000 else ""

avg_salary_highlight = (
    avg_salary_dept
        .to_frame()
        .style
        .map(highlight_above_6000)
)

avg_salary_highlight.to_html("outputs/avg_salary_above_6000.html")

avg_salary_caption = (
    avg_salary_dept
        .to_frame()
        .style
        .set_caption("Average Salary per Department")
)

avg_salary_caption.to_html("outputs/avg_salary_with_caption.html")

multi_style = (
    df.style
      .background_gradient(subset=["salary"], cmap="Blues")
      .format({"salary": "${:,.0f}"})
      .hide(axis="index")
)

multi_style.to_html("outputs/multiple_styles.html")
