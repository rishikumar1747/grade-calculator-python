def get_grade(marks, attendance_ok, fee_due):
    # Nested business rules
    if (attendance_ok == False) or (fee_due == True):
        return "Not Eligible"

    # Grade calculation
    if 90 <= marks <= 100:
        return "A+"
    elif 80 <= marks < 90:
        return "A"
    elif 70 <= marks < 80:
        return "B"
    elif 60 <= marks < 70:
        return "C"
    elif 50 <= marks < 60:
        return "D"
    else:
        return "F"


def grade_message(grade):
    if grade == "A+":
        return "Excellent! Outstanding performance "
    elif grade == "A":
        return "Very Good! Keep it up "
    elif grade == "B":
        return "Good! You can improve more "
    elif grade == "C":
        return "Average. Work harder "
    elif grade == "D":
        return "Pass, but needs improvement "
    elif grade == "F":
        return "Fail. Better luck next time "
    else:
        return "You are not eligible due to attendance/fee issue "


def yes_no_input(prompt):
    while True:
        ans = input(prompt).strip().lower()
        if ans in ("yes", "y"):
            return True
        elif ans in ("no", "n"):
            return False
        else:
            print("Invalid input! Please enter Yes or No.")


def main():
    print("===== Grade Calculator =====")

    while True:
        try:
            marks = float(input("\nEnter marks (0 - 100): "))

            # Invalid marks check
            if marks < 0 or marks > 100:
                print("Invalid marks! Please enter marks between 0 and 100.")
                continue

            attendance_ok = yes_no_input("Is attendance >= 75%? (Yes/No): ")
            fee_due = yes_no_input("Any fee due pending? (Yes/No): ")

            grade = get_grade(marks, attendance_ok, fee_due)

            print("\n----------------------------")
            print("Grade:", grade)
            print("Message:", grade_message(grade))
            print("----------------------------")

        except ValueError:
            print("Invalid input! Please enter numeric marks only.")
            continue

        again = yes_no_input("\nDo you want to test another student? (Yes/No): ")
        if not again:
            print("\nThank you for using Grade Calculator ")
            break


#  MAIN FUNCTION CALL (MOST IMPORTANT)
if __name__ == "__main__":
    main()