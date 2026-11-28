"""Practical 12: Train and compare four classifiers on the Iris toy dataset."""

from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import Perceptron


def main():
    print("PRACTICAL 12 - BASIC MACHINE LEARNING MODEL COMPARISON")
    iris = load_iris()
    features = iris.data
    labels = iris.target

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=0.25,
        random_state=42,
        stratify=labels,
    )

    models = {
        "k-Nearest Neighbours": make_pipeline(
            StandardScaler(), KNeighborsClassifier(n_neighbors=5)
        ),
        "Decision Tree": DecisionTreeClassifier(max_depth=4, random_state=42),
        "Gaussian Naive Bayes": GaussianNB(),
        "Perceptron": make_pipeline(
            StandardScaler(), Perceptron(max_iter=1000, random_state=42)
        ),
    }

    results = []
    for model_name, model in models.items():
        model.fit(x_train, y_train)
        predictions = model.predict(x_test)
        accuracy = accuracy_score(y_test, predictions)
        results.append((model_name, accuracy))
        print("{:<24} Accuracy: {:>6.2f}%".format(model_name, accuracy * 100))

    best_model = max(results, key=lambda result: result[1])
    print("\nTraining samples:", len(x_train))
    print("Testing samples :", len(x_test))
    print("Best result on this split:", best_model[0],
          "({:.2f}%)".format(best_model[1] * 100))
    print("\nObservation: results depend on the train-test split and model settings.")
    print("A single small test split is useful for practice, not a final model ranking.")


if __name__ == "__main__":
    main()
