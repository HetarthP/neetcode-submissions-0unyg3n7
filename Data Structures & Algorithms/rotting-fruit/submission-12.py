class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rows,cols= len(grid), len(grid[0]) 

        fresh=0 

        minutes=0 

        q= deque() 

        for r in range(rows): 
            for c in range(cols): 

                if grid[r][c]==2:
                    q.append((r,c))
                
                elif grid[r][c]==1:
                    fresh+=1 

        dirs= [(1,0), (0,1), (-1,0), (0,-1)]
        
        while q and fresh > 0: 
            for _ in range(len(q)):
                r,c = q.popleft()

                for dr,dc in dirs:
                    nr,nc= r+dr, c+dc 

                    if (nr<0 or nr>=rows or nc<0 or nc>=cols or grid[nr][nc]!=1):
                        continue 

                    grid[nr][nc]=2 

                    fresh-=1 
                    q.append((nr,nc)) 
            minutes+=1 

        if fresh==0:
            return minutes 
        else:
            return -1 
