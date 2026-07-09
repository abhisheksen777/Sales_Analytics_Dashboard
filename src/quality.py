def data_quality_report(df):
    print("=" * 40)
    print("DATA QUALITY REPORT")
    print("=" * 40)
    rows,columns=df.shape
    print(f"rows : {rows}")
    print(f"columns : {columns}")
    duplicates_all=(df.duplicated()).sum()
    print("duplicate rows : ",duplicates_all)
    mem_bytes=df.memory_usage(deep=True).sum()
    mem_mb = mem_bytes/(1024 ** 2)
    print(f"DataFrame memory usage : {mem_mb:.2f} MB")
    missing_values=df.isnull().sum()
    for column,count in missing_values.items():
        print(f"{column:20}: {count}")