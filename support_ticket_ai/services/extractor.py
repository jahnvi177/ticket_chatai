import re

class TicketExtractor:

    def extract(self, text):

        order_match = re.search(
            r'ORD\d+',
            text,
            re.IGNORECASE
        )

        email_match = re.search(
            r'[\w\.-]+@[\w\.-]+',
            text
        )

        product_match = re.search(
            r'Product:\s*(.*)',
            text,
            re.IGNORECASE
        )

        customer_match = re.search(
            r'Name:\s*(.*)',
            text,
            re.IGNORECASE
        )

        return {
            "customer": customer_match.group(1).strip()
            if customer_match else "",

            "order_id": order_match.group()
            if order_match else "",

            "email": email_match.group()
            if email_match else "",

            "product": product_match.group(1).strip()
            if product_match else "",

            "issue": text
        }

    def check_missing(self, ticket):

        required = [
            "order_id",
            "email",
            "product"
        ]

        missing = []

        for field in required:

            if not ticket.get(field):
                missing.append(field)

        return missing