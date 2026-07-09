def sales_by_category(df):
    print("=" *40)
    print("Category Wise Sales")
    print("=" *40)
    category_sales=df.groupby("Category")["Sales"].sum()
    print(category_sales)