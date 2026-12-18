class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pre = [0] * (n + 1)
        c = [0] * (n + 1)
        for i in range(n):
            pre[i + 1] = pre[i] + nums[i]
            c[i + 1] = c[i] + cost[i]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        for r in range(1, n + 1):
            for l in range(r):
                dp[r] = min(dp[r], dp[l] + pre[r] * (c[r] - c[l]) + k * (c[n] - c[l]))
        return dp[n]