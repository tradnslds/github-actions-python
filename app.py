import pandas as pd

df = pd.read_csv("data.csv")

average = df["score"].mean()

print("Average Score:", average)

with open("output.txt", "w") as f:
    f.write(f"Average Score: {average}")