class Tree:
    def __init__(self, start, end):
        self.left = None
        self.right = None
        self.start = start
        self.end = end
    def insert(self, start, end):
        curr = self
        while True:
            if curr.end <= start:
                if not curr.right:
                    curr.right = Tree(start,end)
                    return True
                curr = curr.right
            elif curr.start >= end:
                if not curr.left:
                    curr.left = Tree(start,end)
                    return True
                curr = curr.left
            else:
                return False
            



class MyCalendar:
    
    def __init__(self):
        self.root = None
        
        

    def book(self, startTime: int, endTime: int) -> bool:
        if not self.root:
            self.root = Tree(startTime, endTime)
            return True
        else:
            return self.root.insert(startTime, endTime)
        


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)