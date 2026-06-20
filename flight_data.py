class FlightData:
    def __init__(self, price, origin_airport, destination_airport, out_date, return_date, stops, airline):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date
        self.stops = stops
        self.airline = airline
        self.booking_link = None

def generate_booking_link(origin, destination, out_date, return_date):
    base_url = "https://www.google.com/travel/flights"
    link = (f"{base_url}?q=Flights+from+{origin}+to+{destination}"
            f"+on+{out_date}+returning+{return_date}")
    return link


def find_cheapest_flight(data, return_date):

    if data is None or (not data.get("best_flights") and not data.get("other_flights")):
        print("No flight data")
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A")

    all_flights = data.get("best_flights", []) + data.get("other_flights", [])

    first_flight = all_flights[0]
    lowest_price = first_flight["price"]
    origin = first_flight["flights"][0]["departure_airport"]["id"]
    destination = first_flight["flights"][-1]["arrival_airport"]["id"]
    out_date = first_flight["flights"][0]["departure_airport"]["time"].split(" ")[0]
    nr_stops = len(first_flight["flights"]) - 1
    airline = first_flight["flights"][0].get("airline", "Unknown Airline")

    cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date, nr_stops, airline)

    for flight in all_flights:
        try:
            price = flight["price"]
        except KeyError:
            print("--- No price available for flight. ---")
            continue
        if price < lowest_price:
            lowest_price = price
            origin = flight["flights"][0]["departure_airport"]["id"]
            destination = flight["flights"][-1]["arrival_airport"]["id"]
            out_date = flight["flights"][0]["departure_airport"]["time"].split(" ")[0]
            nr_stops = len(flight["flights"]) - 1
            airline = flight["flights"][0].get("airline", "Unknown Airline")
            cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date, nr_stops, airline)
            print(f"Lowest price to {destination} is INR {lowest_price}")

    #  Generate booking link before returning
    cheapest_flight.booking_link = generate_booking_link(
        cheapest_flight.origin_airport,
        cheapest_flight.destination_airport,
        cheapest_flight.out_date,
        cheapest_flight.return_date
    )

    return cheapest_flight