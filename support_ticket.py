
def classify_ticket(message):
    message = message.lower()

    if "payment" in message or "transaction" in message:
        return "Payment"

    elif "login" in message or "password" in message:
        return "Account"

    elif "order" in message or "delivery" in message:
        return "Delivery"

    elif "refund" in message:
        return "Refund"

    else:
        return "General"


def assign_priority(message):
    message = message.lower()

    if "urgent" in message or "failed" in message:
        return "High"

    elif "problem" in message or "issue" in message:
        return "Medium"

    else:
        return "Low"


def create_ticket(message):
    if not isinstance(message, str):
        raise TypeError("Message must be text")

    message = message.strip()

    if not message:
        raise ValueError("Message cannot be empty")

    ticket = {
        "customer_message": message,
        "category": classify_ticket(message),
        "priority": assign_priority(message),
        "status": "Open"
    }

    return ticket


def display_ticket(ticket):
    print("\n--- CUSTOMER SUPPORT TICKET ---")
    print("Message:", ticket["customer_message"])
    print("Category:", ticket["category"])
    print("Priority:", ticket["priority"])
    print("Status:", ticket["status"])
    print("-------------------------------")


def main():
    try:
        message = input("Enter customer support message: ")
        ticket = create_ticket(message)
        display_ticket(ticket)

    except (ValueError, TypeError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
