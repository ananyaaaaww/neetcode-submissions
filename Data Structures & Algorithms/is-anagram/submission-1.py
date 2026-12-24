class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        umap = {}
        for i in s:
            if i not in umap: 
                umap[i]=0
            umap[i]+=1
        for j in t:
            if j not in umap: 
                return False
            umap[j]-=1
        for key,val in umap.items():
            if val!=0: 
                return False
        return True