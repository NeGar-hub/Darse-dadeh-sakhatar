tagh(a,b) = tagh(a-b,b) # 1 
if a < b 
0
def tagh (a,b) :
    if a < b :
        return 0 
    return tagh(a-b,b) + 1