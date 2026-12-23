import pandas as pd


class ExperimentalDataAnalysis:
    """
     This provides tools for analysing experimental engineering data
    """

    @staticmethod
    def import_csv(file_path):
        return pd.read_csv(file_path)

    @staticmethod
    def export_csv(data, file_path):
        data.to_csv(file_path, index=False)

    @staticmethod
    def handle_missing_values(data):
        data = data.copy()
        data = data.fillna(data.mean(numeric_only=True))
        return data

    @staticmethod
    def calculate_statistics(data):
        statistics = data.describe().loc[["mean", "50%", "std"]]
        statistics.loc["var"] = data.var(numeric_only=True)

        return statistics