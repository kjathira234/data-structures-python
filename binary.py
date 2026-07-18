class Treenode:
    def __init__(self,val):
        self.data=val
        self.left=None
        self.right=None
class binarytree:
    def inorder(self,root):
        if root is None:
            return
        self.inorder(root.left)
        print(root.data,end=" ")
        self.inorder(root.right)    
    def preorder(self,root):
        if root is None:
            return
        print(root.data,end=" ")  
        self.preorder(root.left)
        self.preorder(root.right)
    def postorder(self,root): 
        if root is None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data,end=" ")           
root=Treenode(5)
root.left=Treenode(3) 
root.right=Treenode(8)
root.left.left=Treenode(1)
root.left.right=Treenode(4)
root.right.right=Treenode(7)
root.right.right.left=Treenode(3)   
b=binarytree()
b.inorder(root)
print()
b.preorder(root)
print()
b.postorder(root)
print()