class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class MyLinkedList:

    def __init__(self):
        self.head = Node(0)
        self.tail = Node(0)
        self.head.right = self.tail
        self.tail.left = self.head
        self.length = 0

    def get(self, index: int) -> int:
        cur = self.head.right
        i = 0
        while cur and index < self.length:
            if i == index:
                return cur.val
            cur = cur.right 
            i += 1
        return -1

    def addAtHead(self, val: int) -> None:
        new = Node(val)
        new.left = self.head
        new.right = self.head.right
        new.right.left = new
        new.left.right = new
        self.length += 1


    def addAtTail(self, val: int) -> None:
        new = Node(val)
        new.right = self.tail
        new.left = self.tail.left
        new.left.right = new
        new.right.left = new
        self.length += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index == self.length:
            self.addAtTail(val)
        elif index == 0:
            self.addAtHead(val)
        elif index < self.length:
            cur = self.head.right
            for i in range(index+1):
                if i == index:
                    new = Node(val)
                    new.right = cur
                    new.left = cur.left
                    new.right.left = new
                    new.left.right = new
                    self.length +=1
                else:
                    cur = cur.right

    def deleteAtIndex(self, index: int) -> None:
        if index == self.length - 1:
            temp2 = self.tail.left

            temp = self.tail.left.left
            temp.right = self.tail
            self.tail.left = temp
            
            temp2.left = None
            temp2.right = None
            self.length -=1

        elif index == 0:
            temp = head.right
            temp2 = head.right.right
            temp2.left = head 
            head.right = temp2

            temp.left = None
            temp.right = None
            self.length -=1

        elif index < self.length:
            cur = self.head.right
            for i in range(index+1):
                if i == index:
                    temp = cur.right
                    temp2 = cur.left
                    temp2.right = temp
                    temp.left = temp2
                    cur.right = None
                    cur.left = None
                    self.length -= 1
                else:
                    cur = cur.right


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)