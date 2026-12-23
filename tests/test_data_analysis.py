
import numpy as np
import pandas as pd

from ece_numerical_lab.data_analysis import ExperimentalDataAnalysis


def test_import_csv(tmp_path):
    file_path = tmp_path / "measurements.csv"

    file_path.write_text(
        "Time,Voltage\n0,0.5\n1,1.2\n2,2.1\n"
    )

    data = ExperimentalDataAnalysis.import_csv(file_path)

    assert isinstance(data, pd.DataFrame)
    assert list(data.columns) == ["Time", "Voltage"]
    assert len(data) == 3


def test_export_csv(tmp_path):
    data = pd.DataFrame({
        "Time": [0, 1, 2],
        "Voltage": [0.5, 1.2, 2.1]
    })

    file_path = tmp_path / "exported.csv"

    ExperimentalDataAnalysis.export_csv(data, file_path)

    exported_data = pd.read_csv(file_path)

    pd.testing.assert_frame_equal(data, exported_data)


def test_handle_missing_values():
    data = pd.DataFrame({
        "Voltage": [1.0, np.nan, 3.0],
        "Current": [0.01, 0.02, np.nan]
    })

    cleaned_data = ExperimentalDataAnalysis.handle_missing_values(data)

    assert cleaned_data.isna().sum().sum() == 0
    assert cleaned_data.loc[1, "Voltage"] == 2.0
    assert cleaned_data.loc[2, "Current"] == 0.015

    assert data.isna().sum().sum() == 2


def test_calculate_statistics():
    data = pd.DataFrame({
        "Voltage": [1.0, 2.0, 3.0, 4.0]
    })

    result = ExperimentalDataAnalysis.calculate_statistics(data)

    assert result.loc["mean", "Voltage"] == 2.5
    assert result.loc["50%", "Voltage"] == 2.5
    assert np.isclose(result.loc["std", "Voltage"], np.sqrt(5 / 3))
    assert np.isclose(result.loc["var", "Voltage"], 5 / 3)
