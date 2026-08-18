# ==========================================
# Handwritten Digit Recognition Project
# Module : Evaluation
# Author : Harshada Chandrakant Shejawal
# ==========================================

import matplotlib.pyplot as plt


def compare_models():

    print("=" * 60)
    print("MODULE 7 : MODEL COMPARISON")
    print("=" * 60)

    algorithms = [
        "Logistic\nRegression",
        "KNN",
        "SVM",
        "CNN"
    ]

    accuracy = [
        90.50,
        94.63,
        95.94,
        98.51
    ]

    print("\nAccuracy Comparison\n")

    print("{:<25} {:>10}".format("Algorithm", "Accuracy"))

    print("-" * 38)

    for algo, acc in zip(algorithms, accuracy):

        print("{:<25} {:>8.2f}%".format(algo.replace("\n", " "), acc))

    print("\nBest Model : CNN")
    print("Highest Accuracy : 98.51%")

    plt.figure(figsize=(8,5))

    bars = plt.bar(algorithms, accuracy)

    plt.title("Algorithm Accuracy Comparison")

    plt.xlabel("Algorithms")

    plt.ylabel("Accuracy (%)")

    plt.ylim(80,100)

    for bar, value in zip(bars, accuracy):

        plt.text(
            bar.get_x() + bar.get_width()/2,
            value + 0.3,
            str(value)+"%",
            ha="center"
        )

    plt.show()