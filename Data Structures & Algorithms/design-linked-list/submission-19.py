class Node:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.length = 0

    def get(self, index: int) -> int:
        if index + 1 > self.length:
            return -1
        else:
            cur = self.head.next
            i = 0
            while cur:
                if i == index:
                    return cur.val
                cur = cur.next
                i += 1
        

    def addAtHead(self, val: int) -> None:
        new = Node(val)
        cur = self.head.next
        new.next = cur
        new.prev = self.head
        new.next.prev = new
        new.prev.next = new
        self.length += 1

    def addAtTail(self, val: int) -> None:
        new = Node(val)
        cur = self.tail.prev
        new.prev = cur
        new.next = self.tail
        new.next.prev = new
        new.prev.next = new
        self.length += 1


    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.length:
            return None
        elif index == self.length:
            self.addAtTail(val)
        elif index == 0:
            self.addAtHead(val)
        else:
            cur = self.head.next
            i = 0
            while cur:
                if i == index:
                    node = Node(val)
                    node.next = cur
                    node.prev = cur.prev
                    node.next.prev = node
                    node.prev.next = node
                    self.length += 1
                    break
                else:
                    i += 1
                    cur = cur.next


    def deleteAtIndex(self, index: int) -> None:
        
        if index == 0:
            cur = self.head.next
            self.head.next = cur.next
            cur.next.prev = self.head
            cur.next = None
            cur.prev = None
            self.length -= 1
        elif index + 1 == self.length:
            cur = self.tail.prev
            cur.prev.next = self.tail
            self.tail.prev = cur.prev
            cur.next = None
            cur.prev = None
            self.length -= 1
        elif index < self.length:
            cur = self.head.next
            i = 0
            while cur:
                if i == index:
                    cur.prev.next = cur.next
                    cur.next.prev = cur.prev
                    cur.next = None
                    cur.prev = None
                    self.length -= 1
                    break
                else:
                    cur = cur.next
                    i += 1
        else:
            return None


        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)