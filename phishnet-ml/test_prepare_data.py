from prepare_data import prepare_dataset

X, y = prepare_dataset("dataset.csv")

print("Feature matrix (X):")
print(X)

print("\nLabels (y):")
print(y)
