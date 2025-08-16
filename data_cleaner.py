import pandas as pd

def clean_dataset(input_path, output_path):
    """
    Loads a CSV dataset, removes duplicates, handles missing values, and saves the cleaned data.
    """
    # Load the dataset
    df = pd.read_csv(input_path)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Drop rows with any missing values
    df = df.dropna()

    # Reset index
    df = df.reset_index(drop=True)

    # Save the cleaned dataset
    df.to_csv(output_path, index=False)

if __name__ == "__main__":
    # Example usage
    input_csv = "raw_data.csv"
    output_csv = "cleaned_data.csv"
    clean_dataset(input_csv, output_csv)