# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics

SUBJECTS = ("Subject 1", "Subject 2", "Subject 3", "Subject 4")
PASS_MARK = 40


def letter_grade(pct):
    if pct >= 90:
        return "A"
    elif pct >= 75:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


def read_marks(prompt):
    while True:
        try:
            m = float(input(prompt))
            if 0 <= m <= 100:
                return m
            print("  Marks must be between 0 and 100.")
        except ValueError:
            print("  Please enter a number.")


def read_students():
    while True:
        try:
            n = int(input("Number of students (0 = use sample data): "))
            if n >= 0:
                break
        except ValueError:
            pass
        print("  Enter a valid non-negative integer.")
    if n == 0:
        return ((1, "Aarav", (88, 92, 79, 85)),
                (2, "Diya", (95, 91, 98, 93)),
                (3, "Kabir", (45, 38, 52, 60)),
                (4, "Meera", (72, 65, 80, 70)),
                (5, "Rohan", (30, 42, 35, 28)),
                (6, "Sneha", (82, 77, 69, 90)))
    students = ()
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = int(input("  Roll no: "))
        name = input("  Name: ").strip()
        marks = tuple(read_marks(f"  Marks in {s}: ") for s in SUBJECTS)
        students += ((roll, name, marks),)       # nested tuple of tuples
    return students


def main():
    students = read_students()
    results = ()
    for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results += ((roll, name, total, pct, letter_grade(pct), (m1, m2, m3, m4)),)

    print("\n" + "=" * 62)
    print(f"{'Roll':<6}{'Name':<12}{'Total':>8}{'Percent':>10}{'Grade':>8}")
    print("-" * 62)
    for roll, name, total, pct, grade, _ in results:
        print(f"{roll:<6}{name:<12}{total:>8.1f}{pct:>9.2f}%{grade:>8}")
    print("=" * 62)

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"Class topper  : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for idx, subject in enumerate(SUBJECTS):
        avg = sum(r[5][idx] for r in results) / len(results)
        print(f"  {subject:<10}: {avg:.2f}")

    passed_all = sum(1 for r in results if all(m >= PASS_MARK for m in r[5]))
    print(f"\nStudents passing all subjects (>= {PASS_MARK}): {passed_all} of {len(results)}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked list (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")
    print("Ranked tuple:", ranked)


if __name__ == "__main__":
    main()
