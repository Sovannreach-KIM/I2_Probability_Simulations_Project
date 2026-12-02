import numpy as np
import matplotlib.pyplot as plt

mu = 70
sigma = 10
n_students = 1000

print("Students", " ", "scores")

scores = np.random.normal(mu, sigma, n_students)

for i in range(n_students):
    print(f"Student {i+1}: {scores[i]:.2f}")

p_less_60 = np.mean(scores < 60) * 100
p_between_60_80 = np.mean((scores >= 60) & (scores <= 80)) * 100

print("P(X < 60) :", p_less_60, "%")
print("P(60 <= X <= 80) :", p_between_60_80, "%")

plt.hist(scores, bins=20, edgecolor='black')
plt.xlabel("Exam Scores")
plt.ylabel("Frequency")
plt.title("SimulatedNormal Distribution of Exam Scores")
plt.show()
