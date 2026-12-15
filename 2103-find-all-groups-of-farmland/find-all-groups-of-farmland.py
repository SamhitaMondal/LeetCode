class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m=len(land)
        n=len(land[0])
        result=[]
        for i in range (m):
            for j in range (n):
                if land[i][j]==1:
                    r=i
                    c=j
                    while c<n and land[r][c]==1:
                        c+=1
                    while r<m and land[r][j]==1:
                        r+=1
                    result.append([i,j,r-1,c-1])    
                    for x in range(i,r):
                        for y in range(j,c):
                            land[x][y]=0

        return result                    