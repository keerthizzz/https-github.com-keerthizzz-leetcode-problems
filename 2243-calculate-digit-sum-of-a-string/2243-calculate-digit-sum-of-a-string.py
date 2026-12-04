class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            result = ""

            for i in range(0, len(s), k):
                group = s[i:i+k]
                result += str(sum(int(d) for d in group))

            s = result

        return s