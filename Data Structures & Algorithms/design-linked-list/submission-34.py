class Node:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class MyLinkedList:

    def __init__(self):
        self.head = Node(0)
        self.tail = Node(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.length = 0


    def get(self, index: int) -> int:
        cur =self.head.next
        if index < 0 or index >= self.length:
            return -1
        else:
            i = 0
            while cur:
                if i == index:
                    return cur.val
                cur = cur.next
                i+=1

    def addAtHead(self, val: int) -> None:
        node = Node(val)
        cur =self.head.next
        node.next =self.head.next
        node.prev =self.head
        node.next.prev = node
        node.prev.next = node
        self.length += 1

    def addAtTail(self, val: int) -> None:
        node = Node(val)
        node.next = self.tail
        node.prev = self.tail.prev
        node.prev.next = node
        node.next.prev = node
        self.length += 1

    def addAtIndex(self, index: int, val: int) -> None:

        if index == 0:
            self.addAtHead(val)
        elif index == self.length:
            self.addAtTail(val)
        elif index < self.length:
            i = 0
            cur =self.head.next
            while cur:
                if i == index:
                    node = Node(val)
                    node.next = cur
                    node.prev = cur.prev
                    node.next.prev = node
                    node.prev.next = node
                    self.length +=1
                cur = cur.next
                i += 1

    def deleteAtIndex(self, index: int) -> None:

        if index < 0 or index >= self.length:
            return 
        
        if index == 0:
           self.head.next =self.head.next.next
           self.head.next.prev =self.head
           self.length -=1
        elif index == self.length:
            self.tail.prev = self.tail.prev.prev
            self.tail.prev.next = self.tail
            self.length -=1
        elif index < self.length:
            cur =self.head.next
            i = 0
            while cur:
                if index == i:
                    cur.prev.next = cur.next
                    cur.next.prev = cur.prev
                    self.length -= 1
                i += 1
                cur = cur.next
        



# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)