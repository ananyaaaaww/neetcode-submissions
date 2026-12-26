class Solution:

    def encode(self, strs: List[str]) -> str:
        estr = ""
        for i in range (0, len(strs)):
            estr = estr + str(len(strs[i])) + "#" + strs[i]
        return estr        
    def decode(self, s: str) -> List[str]:
        dstr = []
        i = 0;
        while i < len(s):
            j = s.find('#', i)  
            z = int(s[i:j])
            tmp = s[j+1 : j+z+1]
            dstr.append(tmp)
            i= j+1+z
        return dstr
