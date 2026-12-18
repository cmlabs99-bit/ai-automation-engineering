# Simulated customer support database.
# All information is fictional.

TICKETS = {
    1024: {
        "ticket_id": 1024,
        "customer_id": 101,
        "status": "in_progress",
        "subject": "Subscription payment failure",
    },
    1025: {
        "ticket_id": 1025,
        "customer_id": 102,
        "status": "resolved",
        "subject": "Password reset issue",
    },
    1026: {
        "ticket_id": 1026,
        "customer_id": 103,
        "status": "open",
        "subject": "Application crashes during upload",
    },
}


CUSTOMERS = {
    101: {
        "customer_id": 101,
        "name": "Alice Johnson",
        "plan": "Premium",
    },
    102: {
        "customer_id": 102,
        "name": "Bob Smith",
        "plan": "Basic",
    },
    103: {
        "customer_id": 103,
        "name": "Carol Davis",
        "plan": "Business",
    },
}


KNOWLEDGE_BASE = {
    "password": (
        "To reset your password, open Account Settings "
        "and select Reset Password."
    ),
    "payment": (
        "For payment failures, verify your payment method "
        "and contact billing support if the problem continues."
    ),
    "upload": (
        "For upload issues, check file size and format. "
        "Contact technical support if the application crashes."
    ),
}


def get_ticket_status(ticket_id: int) -> dict:
    """Retrieve a support ticket by ID."""

    if not isinstance(ticket_id, int) or isinstance(ticket_id, bool):
        raise ValueError("ticket_id must be an integer")

    ticket = TICKETS.get(ticket_id)

    if ticket is None:
        return {
            "error": "Ticket not found",
            "ticket_id": ticket_id,
        }

    return ticket.copy()


def get_customer_info(customer_id: int) -> dict:
    """Retrieve basic customer information."""

    if not isinstance(customer_id, int) or isinstance(customer_id, bool):
        raise ValueError("customer_id must be an integer")

    customer = CUSTOMERS.get(customer_id)

    if customer is None:
        return {
            "error": "Customer not found",
            "customer_id": customer_id,
        }

    return customer.copy()


def search_knowledge_base(query: str) -> dict:
    """Search a simulated support knowledge base."""

    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")

    query_lower = query.lower()

    matches = []

    for keyword, article in KNOWLEDGE_BASE.items():
        if keyword in query_lower:
            matches.append({
                "keyword": keyword,
                "article": article,
            })

    return {
        "query": query,
        "matches": matches,
        "count": len(matches),
    }
