ticket_valid = False

while not ticket_valid:
    flight_ticket = input("Please input the flight ticket number: ").upper()

    if flight_ticket.__contains__("-"):
        index_char = flight_ticket.index("-")

        if index_char == 5:
            airline = flight_ticket[:2]
            flight = flight_ticket[2:5]
            airport = flight_ticket[6:]

            if airline.isalpha() and len(airline) == 2:
                if flight.isdigit() and len(flight) == 3:
                    if airport.isalpha() and len(airport) == 3:
                        ticket_valid = True

                        print(f"Ticket flight Valid!")
                        print(f"Airline: {airline}")
                        print(f"flight: {flight}")
                        print(f"Airport: {airport}")

                    else:
                        print("AirLine Char wrong, make sure you input it right! Ex: 'IE', 'BR'")
                else:
                    print("Flight number wrong, make sure you input it right! Ex: '465'")
            else:
                print("Airport Char wrong, make sure you input it right! Ex: 'DUB'")
        else:
            print("Wrong position! Make sure you input it properly.")
    else:
        print("Missing out '-'! Make sure you input it properly.")