scores = [88 , 45 , 92 , 67 , 73 , 95 , 81 , 56 , 78 , 100 , 62 , 85 , 90 , 90 , 38 , 71]

a_count = 0
b_count = 0
c_count = 0
d_count = 0
f_count = 0

for score in scores:
    if score >= 90:
        a_count += 1
    elif score >= 80:
        b_count += 1
    elif score >= 70:
        c_count += 1
    elif score >= 60:
        d_count += 1
    else:
        f_count += 1

total = len(scores)
total_score = sum(scores)
average = total_score / total

highest = max(scores)
lowest = min(scores)

passing = 0
failing = 0

for score in scores:
    if score >= 60:
        passing += 1
    else:
        failing += 1


passing_percent = (passing / total) * 100
failing_percent = (failing / total) * 100


print("=== Grade Analyzer ===")
print(f"Total Scores: {total}")
print(f"Average: {average:.1f}")
print(f"Highest: {highest}")
print(f"Lowest: {lowest}")
print(f"Passing: {passing} ({passing_percent:.1f}%)")
print(f"Failing: {failing} ({failing_percent:.1f}%)")

print("Grade Distribution:")
print(f"A: {a_count} students")
print(f"B: {b_count} students")
print(f"C: {c_count} students")
print(f"D: {d_count} students")
print(f"F: {f_count} students")

while True:
    entry = input("enter a score (or 'done' to finish)")

    if entry.lower() == "done":
        break

    score = int(entry)
    scores.append(score)

    average = sum(scores) / len(scores)
    print(f"Updated average: {average:.1f}")
print(f"Final average: {average:.1f}")

