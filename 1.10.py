def Build_Tree(preorder,inorder):
    if not preorder or not inorder:
        return None
    val = preorder[0]
    index = inorder.index[val]
    N = Tree_Node(val)
    N.left = Build_Tree(preorder[1:index], inorder[:index])
    N.right = Build_Tree(preorder[:1+index], inorde[1+index:])




def inv_Tree(root):
    if not root:
        return None
    root.left , root.right = root.right , root.left
    inv_Tree(root.left)
    inv_Tree(root.right)
