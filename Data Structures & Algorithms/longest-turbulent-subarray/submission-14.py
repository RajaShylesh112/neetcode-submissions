class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        if len(arr) <= 1 : 
            return len(arr) 
        length = 1
        c = 0 
        L= 0 
        for R in range(1, len(arr)): 
            c = (arr[R-1] > arr[R]) - (arr[R-1] < arr[R])
            if c == 0 : 
                L = R 
            elif R == len(arr)-1  or c * ((arr[R] > arr[R+1]) - (arr[R] < arr[R+1]))  >= 0: 
                length = max(length, R-L + 1)
                L=  R
        return length 
