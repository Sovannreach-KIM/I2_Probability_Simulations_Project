import random

n = 1000
results = []
print("Trial", " " * 5, "Result")
for i in range(n):
    toss = random.choice(["Head", "Tail"])

    results.append(toss)

    print(i + 1, " " * 8, toss)
print("Number of Heads:", results.count("Head"))
print("Number of Tails:", results.count("Tail"))
print("Percentage of Heads:", results.count("Head") / n * 100)
print("Percentage of Tails:", results.count("Tail") / n * 100)
