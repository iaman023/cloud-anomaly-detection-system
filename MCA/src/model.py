import pandas as pd
from sklearn.ensemble import IsolationForest
import os

def train_model():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    input_path = os.path.join(base_dir, "data", "processed_data.csv")
    output_path = os.path.join(base_dir, "data", "output.csv")

    df = pd.read_csv(input_path)

    model = IsolationForest(contamination=0.05, random_state=42)

    features = df[['cpu', 'memory', 'network']]
    df['anomaly'] = model.fit_predict(features)

    df.to_csv(output_path, index=False)

    print("✅ Model Training Complete!")


if __name__ == "__main__":
    train_model()