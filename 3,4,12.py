def sort-1 (A):
   s = len(A)
   B = [] * s
   for i in rang(s):
       min=A[0]
       k=0
       for j in range (1,s):
           if A[j]<min :
              min=A[j]
              k=j 
        B[i]=min
        A[k]=float('inf')
    return B 



def Bubbie(A):
   s=len(A)
   for i in range(s-1):
      for j in range(s-1):
         if A[j]>A[j+1]:
            A[j],A[j+1]=A[j+1],A[j]