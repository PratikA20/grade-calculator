"""
Degree Grade Calculator
-----------------------
Enter your module marks and credit weightings to find out
your weighted average and current degree classification.

Author: Pratik Acharya
"""


CLASSIFICATIONS = [
    (70, "First Class (1st)"),
    (60, "Upper Second Class (2:1)"),
    (50, "Lower Second Class (2:2)"),
    (40, "Third Class (3rd)"),
    (0,  "Fail"),
]


def get_classification(average):
    for threshold, label in CLASSIFICATIONS:
        if average >= threshold:
            return label
    return "Fail"


def get_float(prompt, min_val=0, max_val=100):
    while True:
        raw = input(prompt).strip()
        if raw == "":
            return None          # user pressed enter on an empty line
        try:
            value = float(raw)
            if not (min_val <= value <= max_val):
                print(f"  Please enter a number between {min_val} and {max_val}.")
                continue
            return value
        except ValueError:
            print("  That does not look like a number. Try again.")


def get_positive_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value <= 0:
                print("  Credits must be greater than zero.")
                continue
            return value
        except ValueError:
            print("  That does not look like a number. Try again.")


def collect_modules():
    modules = []
    print("\nEnter each module name, mark (0-100), and credit weighting.")
    print("Leave the module name blank and press Enter when you are done.\n")

    while True:
        name = input(f"  Module {len(modules) + 1} name (or blank to finish): ").strip()
        if name == "":
            if len(modules) == 0:
                print("  You need to enter at least one module.")
                continue
            break

        mark = get_float(f"  Mark for '{name}' (0-100): ", 0, 100)
        if mark is None:
            print("  Mark cannot be blank. Try again.")
            continue

        credits = get_positive_float(f"  Credit weighting for '{name}': ")

        modules.append({"name": name, "mark": mark, "credits": credits})
        print()

    return modules


def calculate_weighted_average(modules):
    total_weighted = sum(m["mark"] * m["credits"] for m in modules)
    total_credits  = sum(m["credits"] for m in modules)
    return total_weighted / total_credits, total_credits


def display_results(modules, average, total_credits):
    print("\n" + "=" * 50)
    print("  RESULTS SUMMARY")
    print("=" * 50)

    col_w = max(len(m["name"]) for m in modules) + 2
    print(f"\n  {'Module':<{col_w}} {'Mark':>6}  {'Credits':>8}  {'Weighted':>10}")
    print(f"  {'-'*col_w} {'------':>6}  {'-------':>8}  {'--------':>10}")

    for m in modules:
        weighted = m["mark"] * m["credits"]
        print(f"  {m['name']:<{col_w}} {m['mark']:>6.1f}  {m['credits']:>8.1f}  {weighted:>10.2f}")

    print(f"\n  Total credits  : {total_credits:.1f}")
    print(f"  Weighted average: {average:.2f}%")
    print(f"  Classification : {get_classification(average)}")
    print("=" * 50 + "\n")


def main():
    print("=" * 50)
    print("  DEGREE GRADE CALCULATOR")
    print("=" * 50)

    while True:
        modules = collect_modules()
        average, total_credits = calculate_weighted_average(modules)
        display_results(modules, average, total_credits)

        again = input("Calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("\nGood luck with your studies!\n")
            break


if __name__ == "__main__":
    main()
