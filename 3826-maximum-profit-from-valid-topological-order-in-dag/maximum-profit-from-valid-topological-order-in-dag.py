class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)
            
        full_mask = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0  
        for mask in range(full_mask):
            if dp[mask] == -1:
                continue
            pos = mask.bit_count() + 1
            cur_profit = dp[mask]
            
            for v in range(n):
                bit = 1 << v
                if not (mask & bit) and (mask & prereq[v]) == prereq[v]:
                    new_mask = mask | bit
                    new_profit = cur_profit + score[v] * pos
                    if new_profit > dp[new_mask]:
                        dp[new_mask] = new_profit
                        
        return dp[full_mask]