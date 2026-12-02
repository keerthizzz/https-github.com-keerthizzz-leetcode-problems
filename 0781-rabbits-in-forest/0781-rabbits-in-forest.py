class Solution:
    def numRabbits(self, answers: List[int]) -> int:
        from collections import Counter
        count = Counter(answers)
        ans = 0

        for x, freq in count.items():
            group = x + 1
            ans += ((freq + group - 1) // group) * group

        return ans