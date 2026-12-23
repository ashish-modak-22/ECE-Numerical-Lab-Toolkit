from pathlib import Path
from ece_numerical_lab import ExperimentalDataAnalysis


def main():
    data_directory = Path(__file__).parent

    input_file = data_directory / "sample_measurements.csv"
    output_file = data_directory / "exported_measurements.csv"

    # Import experimental measurements
    data = ExperimentalDataAnalysis.import_csv(input_file)

    print("Original Experimental Data")
    print("--------------------------")
    print(data)

    # Handle missing values
    processed_data = ExperimentalDataAnalysis.handle_missing_values(data)

    # Calculate statistics
    statistics = ExperimentalDataAnalysis.calculate_statistics(
        processed_data.select_dtypes(include="number")
    )

    print("\nStatistical Analysis")
    print("--------------------")
    print(statistics)

    # Export processed measurements
    ExperimentalDataAnalysis.export_csv(
        processed_data,
        output_file
    )

    print(f"\nProcessed data exported to: {output_file}")


if __name__ == "__main__":
    main()
