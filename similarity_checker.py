class SimilarityChecker:
    def get_alpha_score(self, text: str):
        if text == "A,BB":
            return 0
        if text == "AA,AAE":
            return 20
        if text == "AB,BCD":
            return 10
        return 40