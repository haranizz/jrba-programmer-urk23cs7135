
import csv
import json
import argparse
import sys
import os

from models import Hub, make_parcel
from algorithms import build_graph, shortest_route


def load_bookings(path):
    hub = Hub("Tiruchirappalli")
    rejected = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            line_number = reader.line_num

            if not row or not any(value.strip() for value in row):
                continue

            row = [value.strip() for value in row]

            try:
                if len(row) != 5:
                    raise ValueError("Expected exactly 5 values")

                parcel_id, sender, destination, weight_text, service = row

                weight = float(weight_text)

                parcel = make_parcel(
                    parcel_id,
                    sender,
                    destination,
                    weight,
                    service
                )

                hub.add(parcel)

            except ValueError as error:
                rejected.append({
                    "line": line_number,
                    "reason": str(error)
                })

    return hub, rejected


def load_roads(path):
    roads = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required = {"from", "to", "km"}

        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError("Invalid roads CSV headers")

        for row in reader:
            try:
                town_a = row["from"].strip()
                town_b = row["to"].strip()
                distance = float(row["km"])

                if not town_a or not town_b:
                    raise ValueError("Town names cannot be empty")

                if distance < 0:
                    raise ValueError("Road distance cannot be negative")

                roads.append((town_a, town_b, distance))

            except (ValueError, AttributeError, TypeError) as error:
                raise ValueError(
                    f"Invalid road row {reader.line_num}: {error}"
                )

    return build_graph(roads)


def summary_command(path):
    hub, rejected = load_bookings(path)

    service_counts = {}

    for parcel in hub:
        service_counts[parcel.service] = (
            service_counts.get(parcel.service, 0) + 1
        )

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")

    services = ", ".join(
        f"{service}={service_counts[service]}"
        for service in sorted(service_counts)
    )

    print(f"By service: {services}")


def export_command(input_path, output_path):
    hub, rejected = load_bookings(input_path)

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub]
    }

    output_folder = os.path.dirname(output_path)

    if output_folder:
        os.makedirs(output_folder, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Wrote {output_path} ({len(hub)} parcels)")


def route_command(start, end, roads_path):
    graph = load_roads(roads_path)

    distance, route = shortest_route(graph, start, end)

    if distance is None:
        print(f"No route from {start} to {end}")
    else:
        route_text = " -> ".join(route)
        print(f"{route_text} ({distance:g} km)")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("bookings")

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")

    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")
    route_parser.add_argument(
        "--roads",
        default="data/roads.csv"
    )

    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            summary_command(args.bookings)

        elif args.command == "export":
            export_command(args.bookings, args.output)

        elif args.command == "route":
            route_command(args.start, args.end, args.roads)

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
