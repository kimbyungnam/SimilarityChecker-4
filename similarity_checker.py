class SimilarityChecker:
    MAX_SCORE = 60

    def get_length_score(self, text: str):
        left, right = self._split_text(text)

        left_length = len(left)
        right_length = len(right)

        if left_length == right_length:
            return self.MAX_SCORE

        min_length = min(left_length, right_length)
        length_diff = abs(left_length - right_length)
        return (1 * min_length - length_diff) * self.MAX_SCORE / min_length

    def _split_text(self, text: str) -> tuple[str, str]:
        return text[:text.find(",")].strip(), text[text.find(",") + 1:].strip()