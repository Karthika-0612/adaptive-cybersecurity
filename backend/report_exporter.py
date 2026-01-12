# report_exporter.py

import pandas as pd

def export_csv(log_file):
    df = pd.read_csv(log_file)
    output = "incident_report.csv"
    df.to_csv(output, index=False)
    return output
