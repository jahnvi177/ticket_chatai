from datetime import datetime

class SLAEngine:

    def warning(self, consumed, allowed):

        return consumed >= (
            allowed * 0.75
        )

    def breach(self, consumed, allowed):

        return consumed > allowed