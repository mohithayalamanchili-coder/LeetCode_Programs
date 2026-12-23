class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        curr = 0
        total = 0
        for i in range(len(s)):
            curr += i - last.get(s[i], -1)
            total += curr
            last[s[i]] = i
        return total