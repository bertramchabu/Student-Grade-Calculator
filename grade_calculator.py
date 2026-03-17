def get_grade(score):
    if score >= 90: return 'A', 'Excellent'
    elif score >= 80: return 'B', 'Very Good'
    elif score >= 70: return 'C', 'Good'
    elif score >= 60: return 'D', 'Satisfactory'
    elif score >= 50: return 'E', 'Pass'
    else: return 'F', 'Fail'

def get_gpa(score):
    if score >= 90: return 4.0
    elif score >= 80: return 3.5
    elif score >= 70: return 3.0
    elif score >= 60: return 2.5
    elif score >= 50: return 2.0
    else: return 0.0

def input_score(subject):
    while True:
        try:
            score = float(input(f"  {subject} score (0-100): "))
            if 0 <= score <= 100:
                return score
            print("  Score must be between 0 and 100.")
        except ValueError:
            print("  Please enter a valid number.")

def print_report(student_name, subjects, scores):
    print("\n" + "=" * 60)
    print(f"  STUDENT REPORT CARD")
    print(f"  Name: {student_name}")
    print("=" * 60)
    print(f"  {'Subject':<22} {'Score':>6} {'Grade':>6} {'Remark'}")
    print("-" * 60)
    total_gpa = 0
    for subject, score in zip(subjects, scores):
        grade, remark = get_grade(score)
        gpa = get_gpa(score)
        total_gpa += gpa
        print(f"  {subject:<22} {score:>6.1f} {grade:>6}   {remark}")
    print("-" * 60)
    avg = sum(scores) / len(scores)
    avg_gpa = total_gpa / len(scores)
    grade, remark = get_grade(avg)
    print(f"  {'AVERAGE':<22} {avg:>6.1f} {grade:>6}   {remark}")
    print(f"  GPA: {avg_gpa:.2f} / 4.00")
    print("=" * 60)
    print(f"  Highest: {max(scores):.1f} | Lowest: {min(scores):.1f}")
    if avg >= 50:
        print("  Status: PASS")
    else:
        print("  Status: FAIL - Supplementary exam required")
    print("=" * 60)

def main():
    print("=" * 60)
    print("      STUDENT GRADE CALCULATOR")
    print("=" * 60)

    students = []
    while True:
        print("\n1. Add Student")
        print("2. View Report")
        print("3. Compare Students")
        print("4. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            name = input("Student name: ").strip()
            if not name:
                print("Name required."); continue
            num_subjects = int(input("Number of subjects (1-10): ") or 5)
            num_subjects = max(1, min(10, num_subjects))
            subjects = []
            scores = []
            for i in range(num_subjects):
                sub = input(f"Subject {i+1} name: ").strip() or f"Subject {i+1}"
                subjects.append(sub)
                scores.append(input_score(sub))
            students.append({"name": name, "subjects": subjects, "scores": scores})
            print_report(name, subjects, scores)

        elif choice == "2":
            if not students:
                print("No students added yet."); continue
            for i, s in enumerate(students):
                print(f"{i+1}. {s['name']}")
            try:
                idx = int(input("Select student number: ")) - 1
                s = students[idx]
                print_report(s['name'], s['subjects'], s['scores'])
            except (ValueError, IndexError):
                print("Invalid selection.")

        elif choice == "3":
            if len(students) < 2:
                print("Need at least 2 students to compare."); continue
            print("\n--- Student Comparison ---")
            print(f"{'Name':<20} {'Average':>10} {'GPA':>8} {'Grade':>7}")
            print("-" * 50)
            for s in sorted(students, key=lambda x: sum(x['scores'])/len(x['scores']), reverse=True):
                avg = sum(s['scores']) / len(s['scores'])
                grade, _ = get_grade(avg)
                gpa = sum(get_gpa(sc) for sc in s['scores']) / len(s['scores'])
                print(f"  {s['name']:<18} {avg:>10.1f} {gpa:>8.2f} {grade:>7}")

        elif choice == "4":
            print("Goodbye!"); break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
