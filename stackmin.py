class Stack:
    def __init__(self):
        self.stack=[]
        self.stack_min = []
    def push(self,val):
        self.stack.append(val)
        if len(self.min_stack) == 0 or val<Self.min_stack[-1]:
            self.min_stack.append(val)
    def pop(self):
        if self.isempty():
            print("stack is empty,elements not found")
        else:
            top=self.stack.pop()
            if top == self.min_stack[-1]:
                self.min_stack.pop()    
    def peek(self):
        if self.isempty():
            print("stack is empty top elemnt cannot be return")
            return
        else:
            return self.stack[-1]    
    def isempty(Self):
        return len(self.stack) == 0
    def getmin(self):
        return self.min_stack[-1]
    def display(self):
        print(self.stack)   

s1 = Stack
s1.push(8)
s1.push(7)
s1.push(3)
s1.push(9)
s1.push(5)
print(s1.getmin())
s1.pop()
s1.pop()
s1.pop()
print(s1.getmin())