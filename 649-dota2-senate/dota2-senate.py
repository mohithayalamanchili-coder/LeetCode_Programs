class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        # get all radiant party guys into r , dire guys into d deque
        r=deque()
        d=deque()
        for i in range(len(senate)):
            if senate[i]=="R":
                r.append(i)
            else:
                d.append(i)
                # simulate the process as long a both queues have members
                # if either queue becomes empty we can stop
        while r and d:
            if d[0]<r[0]:
                r.popleft()
                d.append(d.popleft()+len(senate))
            else:
                d.popleft()
                r.append(r.popleft()+len(senate))
        return "Radiant" if r else "Dire"

            