class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col=[]
        row=[]
        boxed=[]
        for i in range(9):
            col.append([])
            row.append([])
            boxed.append([])
            for j in range(9):
                col[i].append(False)
                row[i].append(False)
                boxed[i].append(False)
        for i in range(9):
            
            for j in range(9):
                print(i,j)
                if(board[i][j]!='.'):
                    val=int(board[i][j])
                    print(col[val-1][j])
                    print(row[val-1][i])
                    print(boxed[val-1][int(i/3)*3+int(j/3)])
                    if(col[val-1][j]):
                        
                        return False
                    else:
                        col[val-1][j]=True
                    if(row[val-1][i]):
                        print(1)
                        return False
                    else:
                        row[val-1][i]=True
                    if(boxed[val-1][int(i/3)*3+int(j/3)]):
                        return False
                    else:
                        boxed[val-1][int(i/3)*3+int(j/3)]=True
        return True