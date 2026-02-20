def partiton(A,low,high):
    pivot = A[high]   
    i = low-1 
    for j in range(low,high):
        if A[j] <= pivot:
            i += 1
            A[i],A[j]=A[j],A[i]
    A[i+1],A[high]=A[high],A[i+1]
    return i+1



def Quick(A,low,high):
    if low<high:
        pi = partiton(A,low,high)
        Quick(A,low,pi-1)
        Quick(A,pi+1,high)