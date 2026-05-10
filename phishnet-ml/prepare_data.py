import pandas as pd
from feature_extractor import extract_features

def prepare_dataset(csv_file):
    df = pd.read_csv(csv_file)

    X = []
    y = []

    for index, row in df.iterrows():
        url = row['url']
        label = row['label']

        features = extract_features(url)

        X.append(features)
        y.append(label)

    return X, y
