import random
import pandas as pd

n = 120
rolls = []
print("Roll Number", " " * 5, "Outcome")

for i in range(n):
    rolls.append(random.randint(1, 6))
    print(" " * 4, i + 1, " " * 13, rolls[i])
df = pd.DataFrame({"Roll": rolls})

frequency = df["Roll"].value_counts().sort_index()
relative_frequency = frequency / n * 100

results = pd.DataFrame(
    {"Frequency": frequency, "Relative Frequency (%)": relative_frequency})
print(results)
