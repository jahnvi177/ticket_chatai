class RoutingEngine:

    def get_agent(self, category):

        mapping = {

            "Technical":
            "Technical Team",

            "Billing":
            "Billing Team",

            "Shipping":
            "Shipping Team"
        }

        return mapping.get(
            category,
            "General Team"
        )