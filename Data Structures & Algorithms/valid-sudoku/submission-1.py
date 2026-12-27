class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range (0,9):
            umap = defaultdict(int)
            for j in range(0, 9):
                if not (board[i][j].isdigit()):
                    continue
                umap[board[i][j]] += 1
                if (umap[board[i][j]]) > 1:
                    print ("row" + str(i) + str(j))
                    return False
            

        for i in range (0,9):
            umap = defaultdict(int)
            for j in range(0,9):
                if not (board[j][i].isdigit()):
                    continue
                umap[board[j][i]] += 1
                if (umap[board[j][i]]) > 1:
                    print ("col" + str(i) + str(j))
                    return False

        for k in range (0,9,3):
            for l in range (0, 9, 3):
                umap = defaultdict(int)
                for i in range (k,k+3):
                    for j in range (l,l+3):
                        if not (board[i][j].isdigit()):
                            continue
                        umap[board[i][j]] += 1
                        if (umap[board[i][j]]) > 1:
                            print ("box" + str(i) + str(j))
                            return False

        return True
        

            