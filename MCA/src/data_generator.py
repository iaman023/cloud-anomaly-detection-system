import pandas as pd
import numpy as np
import os

np.random.seed(42)

def generate_data(n=500):
    time = pd.date_range(start='2024-01-01', periods=n, freq='min')

    cpu = np.random.normal(50, 10, n)
    memory = np.random.normal(60, 15, n)
    network = np.random.normal(40, 10, n)

    # Inject anomalies
    cpu[::50] += 50
    memory[::70] += 40

    df = pd.DataFrame({
        "timestamp": time,
        "cpu": cpu,
        "memory": memory,
        "network": network
    })

    return df


if __name__ == "__main__":
    df = generate_data()

    base_dir = os.path.dirname(os.path.dirname(__file__))
    data_path = os.path.join(base_dir, "data")

    os.makedirs(data_path, exist_ok=True)

    file_path = os.path.join(data_path, "cloud_data.csv")
    df.to_csv(file_path, index=False)

    print(f"✅ Data saved at: {file_path}")