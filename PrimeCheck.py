def get_valid_grades():
    while True:
        try:
            grades_input = input(
                "Lotfan nomarat ra ba fasele vared konid (beyn 0 ta 20):"
            )
            grades = [float(grade) for grade in grades_input.split()]

            invalid_grades = [grade for grade in grades if grade < 0 or grade > 20]
            if invalid_grades:
                print("Khata Nomarat bayad beyn 0 ta 20 bashand.")
                continue

            return grades
        except ValueError:
            print("Khata Lotfan faghat adad ra ba fasele vared konid.")


def calculate_average(grades):
    if not grades:
        return 0
    return sum(grades) / len(grades)


def main():
    print("Barname mohasebe miyangin nomarat")
    print("------------------------")

    grades = get_valid_grades()
    average = calculate_average(grades)

    print(f"\n Tedad nomarat: {len(grades)}")
    print(f"Miyangin nomarat: {average:.2f}")


if __name__ == "__main__":
    main()
