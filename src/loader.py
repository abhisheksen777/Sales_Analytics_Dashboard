import pandas as pd
def load_dataset():
    dataset="data/dataset.csv"
    df = pd.read_csv(dataset, encoding="latin1")
    return df