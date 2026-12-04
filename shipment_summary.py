import csv

# Read the CSV file and calculate the order details
def analyze_orders(filename):

    revenue = {}
    pending = {}
    cancelled = 0

    # Open and read the CSV file
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        # Process each order in the file
        for row in reader:

            warehouse = row["warehouse"]
            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])
            status = row["status"]

            # Create dictionary entries for each warehouse
            if warehouse not in revenue:
                revenue[warehouse] = 0
                pending[warehouse] = 0

            # Calculate revenue only for shipped orders
            if status == "Shipped":
                revenue[warehouse] += quantity * unit_price

            # Count pending orders for each warehouse
            elif status == "Pending":
                pending[warehouse] += 1

            # Count cancelled orders
            elif status == "Cancelled":
                cancelled += 1

    return revenue, pending, cancelled


# Find the warehouse with the most pending orders
def find_most_pending(pending):

    warehouse = max(pending, key=pending.get)
    count = pending[warehouse]

    return warehouse, count


# Calculate the total shipped revenue
def calculate_total(revenue):

    return sum(revenue.values())


# Print the results and save them to summary.txt
def display_summary(revenue, pending, cancelled):

    lines = []

    # Add the shipped revenue heading
    lines.append("Shipped revenue by warehouse:")

    # Add revenue in alphabetical order by warehouse
    for warehouse in sorted(revenue):
        lines.append(f"{warehouse}: Rs {revenue[warehouse]:.2f}")

    # Add the cancelled order count
    lines.append(f"Orders cancelled: {cancelled}")

    # Find and add the warehouse with most pending orders
    warehouse, count = find_most_pending(pending)
    lines.append(
        f"Warehouse with most pending orders: {warehouse} ({count})"
    )

    # Add the total shipped revenue
    total = calculate_total(revenue)
    lines.append(f"Total shipped revenue: Rs {total:.2f}")

    # Print the summary on the screen
    for line in lines:
        print(line)

    # Save the same summary to a text file
    with open("summary.txt", "w") as file:
        for line in lines:
            file.write(line + "\n")


# Main function to run the program
def main():

    # Analyze the orders from the CSV file
    revenue, pending, cancelled = analyze_orders("orders.csv")

    # Display and save the final summary
    display_summary(revenue, pending, cancelled)


# Start the program
if __name__ == "__main__":
    main()
