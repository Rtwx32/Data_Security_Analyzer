import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

from scanner import ingest_network_data

FEATURES = ["port", "traffic_mb"]


def build_baseline(n=200, seed=42):
    rng = np.random.default_rng(seed)
    return pd.DataFrame(
        {
            "port": rng.choice([22, 80, 443], size=n),
            "traffic_mb": rng.normal(loc=500, scale=120, size=n).clip(min=10),
        }
    )


def train_detector(baseline, contamination=0.02, seed=42):
    model = IsolationForest(contamination=contamination, random_state=seed)
    model.fit(baseline[FEATURES])
    return model


def score(model, df):
    df = df.copy()
    df["is_anomaly"] = model.predict(df[FEATURES]) == -1
    return df


if __name__ == "__main__":
    baseline = build_baseline()
    model = train_detector(baseline)

    observed = score(model, ingest_network_data())
    print(observed[["port", "service", "traffic_mb", "is_anomaly"]].to_string(index=False))

    flagged = observed[observed["is_anomaly"]]
    print(f"\nAnomalies detected: {len(flagged)}")
