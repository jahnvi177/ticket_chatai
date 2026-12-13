class IssueGrouping:

    def group(
        self,
        issues
    ):
        return {
            "grouped": issues
        }

    def separate(
        self,
        issues
    ):
        return list(set(issues))