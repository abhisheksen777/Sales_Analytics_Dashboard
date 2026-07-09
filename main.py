import pandas as pd
from src.loader import load_dataset
from src.quality import data_quality_report
from src.summary import business_summary
from src.analysis import sales_by_category

def main():
    print("=" *45)
    print("     Sales analytic dashboard")
    print("=" *45)
    df=load_dataset()
    data_quality_report(df)
    business_summary(df)
    sales_by_category(df)
main()