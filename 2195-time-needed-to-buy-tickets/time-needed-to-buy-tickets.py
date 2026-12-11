class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        n=len(tickets)
        q=deque(range(n))
        t=0
        
        while tickets[k]>0:
            tickets[q[0]]-=1
            t+=1
            a=q.popleft()
            if tickets[a]>0:
                q.append(a)
        return t
        