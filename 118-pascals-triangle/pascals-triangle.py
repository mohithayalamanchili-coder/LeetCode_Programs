class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        result=[]
        for i in range(numRows):
            row=[]
            if i==0:
                row.append(1)
            else:
                row.append(1)
            #row.insert(0,1)
            #row.append(1)
                for j in range(1,i):
                    row.append(result[i-1][j-1]+result[i-1][j])
                row.append(1)
            result.append(row)
        return result