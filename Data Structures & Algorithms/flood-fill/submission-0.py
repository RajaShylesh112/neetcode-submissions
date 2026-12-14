class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        original = image[sr][sc]
        if original == color: 
            return image 
        ROWS = len(image)
        COLS = len(image[0])
        def dfs(r, c):
            if min(r, c) < 0 or r >= ROWS or c >= COLS: 
               return 
            if (image[r][c] != original ) : 
                return 
            
            image[r][c] = color 
            dfs(r-1, c)
            dfs(r, c-1)
            dfs(r+1, c)
            dfs(r, c+1)  
        dfs(sr, sc)
        return image