import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

n_students = 1000
n_trials = 10
p_correct = 0.25

scores = np.random.binomial(n_trials, p_correct, n_students)

df = pd.DataFrame({"Number Correct": scores})

frequency = df["Number Correct"].value_counts().sort_index()
relative_frequency = frequency / n_students * 100

results = pd.DataFrame(
    {"Frequency": frequency, "Relative Frequency (%)": relative_frequency})

print(results)

plt.bar(results.index, results["Relative Frequency (%)"])
plt.xlabel("Number of Correct Answers")
plt.ylabel("Relative Frequency (%)")
plt.title("Binomial Simulation of Student Scores")
plt.show()
