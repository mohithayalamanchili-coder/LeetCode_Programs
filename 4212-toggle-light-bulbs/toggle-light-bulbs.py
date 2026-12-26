class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in bulbs:
            if i not in d:
                d[i]=d.get(i,0)+1
            else:
                d[i]+=1
        res=[]
        for key,value in d.items():
            if value%2==1:
                res.append(key)
        return sorted(res)