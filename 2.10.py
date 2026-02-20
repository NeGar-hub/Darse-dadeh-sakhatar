class Tree_Node:
    def__init__(self,D):
       self.value = D 
       self.Lchild = None
       self.Rchild = None
      


def search (root, target) :
   if root is None:
       return False
    if root. value == target :
       return True
    return search (root.left, target)
           OR
        Search (root-rights target)
   



def Sum_ Nodes (root) :
    If root is none:
       return 0
    return Sum_Nodes (root. left )
           + sum_Nodes (root right)
            + root-value