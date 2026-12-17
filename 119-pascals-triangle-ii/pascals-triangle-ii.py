class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        result=[]
        for i in range(rowIndex+1):
            row=[]
            if i==0:
                row.append(1)
            else:
                row.append(1)
                for j in range(1,i):
                    row.append(result[i-1][j-1]+result[i-1][j])
                row.append(1)
            result.append(row)
        return result[rowIndex]
