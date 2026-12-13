from utils.masking import mask_text

class HandoffGenerator:

    def create(
        self,
        ticket
    ):

        summary = f"""
        Customer Issue:
        {ticket['issue']}

        Email:
        {ticket['email']}
        """

        return mask_text(summary)