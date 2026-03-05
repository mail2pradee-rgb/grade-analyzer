# grade_analyzer.py

# Task 1 — Process Scores
def process_scores(students):
    averages = {}

    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        averages[name] = avg

    return averages


# Task 2 — Classify Grades
def classify_grades(averages):
    classified = {}

    # grading thresholds (local variables)
    A = 90
    B = 75
    C = 60

    for name, avg in averages.items():
        if avg >= A:
            grade = "A"
        elif avg >= B:
            grade = "B"
        elif avg >= C:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified


# Task 3 — Generate Report
def generate_report(classified, passing_avg=70):
    passed = 0
    total = len(classified)

    print("===== Student Grade Report =====")

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"

        if status == "PASS":
            passed += 1

        print(f"{name:<10} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")

    failed = total - passed

    print("================================")
    print(f"Total Students : {total}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed


# Main Block
if __name__ == "__main__":

    students = {
        "Alice": [85, 90, 84, 86],
        "Bob": [60, 65, 63, 62],
        "Clara": [95, 97, 94, 99]
    }

    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified)