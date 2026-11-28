"""Practical 7: Use scikit-learn Gaussian Naive Bayes for pass prediction.

The small dataset is created in this file, so the program does not need
internet access or a downloaded dataset.
"""

from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB


# Each row contains study hours, attendance percentage and assignment score.
FEATURES = [
    [1, 45, 30], [2, 50, 35], [1, 55, 40], [2, 60, 38],
    [3, 52, 45], [2, 48, 42], [1, 40, 25], [3, 58, 48],
    [4, 65, 55], [3, 62, 50], [4, 70, 60], [5, 72, 65],
    [5, 75, 70], [4, 80, 68], [6, 78, 75], [5, 85, 78],
    [7, 88, 82], [6, 90, 80], [8, 92, 90], [7, 95, 88],
    [6, 82, 74], [8, 86, 91], [3, 68, 58], [2, 57, 44],
    [5, 67, 62], [4, 73, 66], [7, 80, 84], [1, 35, 20],
    [2, 43, 32], [6, 76, 72], [8, 97, 94], [3, 63, 54],
]

# 1 means Pass and 0 means Needs Improvement.
LABELS = [
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 0, 0,
    1, 1, 1, 0, 0, 1, 1, 0,
]


def main():
    print("PRACTICAL 7 - GAUSSIAN NAIVE BAYES CLASSIFIER")
    x_train, x_test, y_train, y_test = train_test_split(
        FEATURES,
        LABELS,
        test_size=0.25,
        random_state=42,
        stratify=LABELS,
    )

    model = GaussianNB()
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    print("Training samples :", len(x_train))
    print("Testing samples  :", len(x_test))
    print("Accuracy         : {:.2f}%".format(accuracy_score(y_test, predictions) * 100))
    print("Confusion matrix (rows=actual, columns=predicted):")
    print(confusion_matrix(y_test, predictions))

    new_student = [[4, 85, 75]]
    predicted_class = int(model.predict(new_student)[0])
    probabilities = model.predict_proba(new_student)[0]
    label = "Pass" if predicted_class == 1 else "Needs Improvement"

    print("\nExample student: 4 study hours, 85% attendance, 75 assignment score")
    print("Predicted result:", label)
    print("Probability of Needs Improvement: {:.1f}%".format(probabilities[0] * 100))
    print("Probability of Pass              : {:.1f}%".format(probabilities[1] * 100))
    print("\nThis is a small demonstration dataset, not a real student assessment tool.")


if __name__ == "__main__":
    main()
