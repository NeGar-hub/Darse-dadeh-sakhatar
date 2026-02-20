for i in range(len(A)-1):
    min=A[i]
    k=i
    for j in range(i,len(A)):
        if A[j]<min:
            min=A[j]
            k=j
     A[i],A[k]=A[k],A[i]