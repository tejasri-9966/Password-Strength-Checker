
import csv
from password_checker import check, load_common

# Load the common password list
common = load_common()

passed = 0
failed = 0
discuss_count = 0

# Read all official test cases
with open("test_passwords.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    print("\nPASSWORD CHECKER - OFFICIAL TEST RESULTS")
    print("-" * 65)

    for number, row in enumerate(reader, start=1):

        password = row["password"]
        expected_label = row["label_with_example_scheme"]
        expected_score = int(row["score"])
        notes = row["notes"]

        # Run the checker without displaying the password
        actual_label, actual_score, advice = check(password, common)

        # Compare actual and expected results
        label_ok = actual_label == expected_label
        score_ok = actual_score == expected_score

        if label_ok and score_ok:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1

        if "DISCUSS" in notes:
            discuss_count += 1

        print(
            f"Test {number:02}: {status} | "
            f"Expected: {expected_label} ({expected_score}) | "
            f"Actual: {actual_label} ({actual_score})"
        )

    print("-" * 65)
    print(f"Total tests: {passed + failed}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"DISCUSS cases: {discuss_count}")

    if failed == 0:
        print("\nAll official test cases passed!")
    else:
        print("\nSome tests need correction.")
