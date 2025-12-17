import pandas as pd

def manufacturing_insights(diagnosis):
    capa = pd.read_csv("data/capa_rca.csv")
    related = capa[capa["issue"] == diagnosis["issue"]]

    return {
        "root_cause": related.iloc[0]["root_cause"],
        "preventive_action": related.iloc[0]["action"]
    }
