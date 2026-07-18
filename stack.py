class Stack:
    def __init__(self):
        self.stack=[]
    def push(self,val):
        self.stack.append(val)
    def pop(self):
        if self.isempty():
            print("stack is empty.deletion will not be done")
        else:
            self.stack.pop()    
    def peek(self):
        if self.isempty():
            print("Empty stack")
        else:
            return self.stack[-1]

    def isempty(self):
        return len(self.stack) == 0
        
     def display(self):
        print(self.stack)

S=Stack()
s.push(89)
s.push(78)        
s.push(77)
s.display()
s.pop()
s.display()
print(s.peek())
s.pop()
print(s.isempty())
s.pop()