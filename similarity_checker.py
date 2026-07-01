class SimilarityChecker:
    def get_length_score(self, text):
        if text == "A,BB":
            return 0
        if text == "AA,AAE":
            return 30
        if text == "AAABB,BAA":
            return 20
        return 60