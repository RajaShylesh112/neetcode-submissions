class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(word)}#{word}" for word in strs)
    def decode(self, s: str) -> List[str]:
        i = 0 
        result = []
        while i < len(s): 
            j = s.index("#", i)
            start = j+ 1 
            length = int(s[i:j]) 
            result.append(s[start: start+length])
            i = start + length 
        return result 