import pandas as pd
import os

def preprocess_data():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    input_path = os.path.join(base_dir, "data", "cloud_data.csv")
    output_path = os.path.join(base_dir, "data", "processed_data.csv")

    df = pd.read_csv(input_path)

    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Normalize
    df[['cpu', 'memory', 'network']] = (
        df[['cpu', 'memory', 'network']] -
        df[['cpu', 'memory', 'network']].mean()
    ) / df[['cpu', 'memory', 'network']].std()

    df.to_csv(output_path, index=False)

    print("✅ Preprocessing Done!")


if __name__ == "__main__":
    preprocess_data()