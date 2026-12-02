import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    row = len(A)
    col=len(A[0])
    tra=[]
    i=0
    j=0
    for i in range(col):
        ele=[]
        for j in range(row):
            x=A[j][i]
            ele.append(x)
            j+=1
        tra.append(ele)
    n=np.array(tra)
    return n