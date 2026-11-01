valid_car_plate = False

while not valid_car_plate:
    car_plate = input("Please enter the car plate (with '-'): ").upper()

    if car_plate.__contains__("-"):

        hyphen_index1 = car_plate.index("-")
        car_plate_part2 = car_plate[hyphen_index1 + 1:]

        if car_plate_part2.__contains__("-"):

            hyphen_index2 = car_plate_part2.index("-")

            year = car_plate[:hyphen_index1]
            country = car_plate_part2[:hyphen_index2]
            number = car_plate_part2[hyphen_index2 + 1:]

            has_error = False

            if year.isdigit() and len(year) == 3:
                print(f"{'Year':<8}: {year}")
            else:
                has_error = True
                print("Invalid input, the first part of digits for the year must be always a numbers.")

            if country.isalpha() and 1 <= len(country) <= 3:
                print(f"{'Country':<8}: {country}")
            else:
                has_error = True
                print("Invalid input, the seconds part of digits for the country must be always letters.")

            if number.isdigit() and 1 <= len(number) <= 6:
                print(f"{'Number':<8}: {number}")
            else:
                has_error = True
                print("Invalid input, the third part of digits for the plate number must be always a numbers.")

            if not has_error:
                valid_car_plate = True
        else:
            print("Invalid input, make sure you inputted the right plate.")
            print("Year: 3 numbers, Country: 3 letters and Number: 4 numbers")
            print("Ex: 022-DUB-9503")
    else:
        print("Invalid input, make sure you inputted the right plate.")
        print("Year: 3 numbers, Country: 3 letters and Number: 4 numbers")
        print("Ex: 022-DUB-9503")