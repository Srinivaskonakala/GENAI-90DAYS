import pandas as pd
import numpy as np

def analyze_students():
    data = {
        "Name" : ["Srinivas","Anvesh","Karthik","Suma"],
        "Python" : [85,90,75,80],
        "Java" : [80,85,70,90],
        "SQL" : [90,95,80,85]
    }

    df = pd.DataFrame(data)
    df["Total"] = df[["Python","Java","SQL"]].sum(axis=1)
    df["Average"] = df[["Python","Java","SQL"]].mean(axis=1)

    print(df)

    print("\nClass Average:")

    print(np.mean(df["Average"]))

    print("\nHighest Marks:")

    print(np.max(df["Total"]))

    print("\nLowest Marks:")

    print(np.min(df["Total"]))