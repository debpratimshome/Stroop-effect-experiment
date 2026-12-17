import csv
import matplotlib.pyplot as plt

congruent = []
incongruent = []

with open("data_1.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["correct"] == "True":
            rt = float(row["rt"])
            if row["condition"] == "congruent":
                congruent.append(rt)
            else:
                incongruent.append(rt)

avg_con = sum(congruent) / len(congruent)
avg_inc = sum(incongruent) / len(incongruent)

print("Congruent average:", round(avg_con, 3), "sec")
print("Incongruent average:", round(avg_inc, 3), "sec")
print("Stroop effect:", round((avg_inc - avg_con) * 1000), "ms")

plt.bar(["Congruent", "Incongruent"], [avg_con, avg_inc], color=["green", "red"])
plt.ylabel("Average reaction time (sec)")
plt.title(f"Stroop effect: {round((avg_inc - avg_con) * 1000)} ms")
plt.savefig("stroop_result.png")
plt.show()