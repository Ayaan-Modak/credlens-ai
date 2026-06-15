from sklearn.metrics import (
    accuracy_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)

import matplotlib.pyplot as plt
import seaborn as sns


def evaluate_model(
    y_true,
    predictions,
    probabilities
):

    accuracy = accuracy_score(
        y_true,
        predictions
    )

    roc_auc = roc_auc_score(
        y_true,
        probabilities
    )

    report = classification_report(
        y_true,
        predictions
    )

    matrix = confusion_matrix(
        y_true,
        predictions
    )

    print("\nAccuracy:")
    print(accuracy)

    print("\nROC-AUC:")
    print(roc_auc)

    print(
        "\nClassification Report:"
    )
    print(report)

    # Confusion matrix plot
    plt.figure(figsize=(6, 4))

    sns.heatmap(
        matrix,
        annot=True,
        fmt="d"
    )

    plt.title(
        "Confusion Matrix"
    )

    plt.xlabel(
        "Predicted"
    )

    plt.ylabel(
        "Actual"
    )

    plt.show()

    return {
        "accuracy":
        accuracy,

        "roc_auc":
        roc_auc
    }