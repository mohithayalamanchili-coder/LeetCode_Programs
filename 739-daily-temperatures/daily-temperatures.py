class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        
        st=[]
        n=len(temperatures)
        result=[0]*n
        for i in range(n):
            while st and temperatures[i]>temperatures[st[-1]]:
                previous_day=st.pop()
                result[previous_day]=i-previous_day
            st.append(i)
        return result


        