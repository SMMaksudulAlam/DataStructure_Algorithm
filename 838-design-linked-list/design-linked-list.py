class node:
    def __init__(self, val=-1):
        self.val = val
        self.next = None
        self.prev = None

class MyLinkedList:
    def __init__(self):
        self.head = node()
        self.tail = node()

        self.head.next = self.tail
        self.tail.prev = self.head

        self.len = 0

    def get(self, index: int) -> int:
        if(index>=self.len):
            return -1

        cnt = 0
        cur = self.head

        while(cnt < index+1):
            cur = cur.next
            cnt += 1       # i missed the line: forgot the most important part here
        
        return cur.val


    def addAtHead(self, val: int) -> None:
        nxt = self.head.next

        nde = node(val)

        nde.next = nxt
        nxt.prev = nde

        self.head.next = nde
        nde.prev = self.head

        self.len += 1
        return

    def addAtTail(self, val: int) -> None:
        prev = self.tail.prev

        nde = node(val)
        nde.next = self.tail
        self.tail.prev = nde

        prev.next = nde
        nde.prev = prev
        self.len += 1
        return
        

    def addAtIndex(self, index: int, val: int) -> None:
        if(index>self.len):
            return
        if(index == self.len):
            self.addAtTail(val)
            return

        cnt = 0
        cur = self.head
        while(cnt < index):
            cur = cur.next
            cnt += 1             # i missed the line: forgot the most important part here
        
        nxt = cur.next
        
        nde = node(val)
        nde.next = nxt
        nxt.prev = nde

        cur.next = nde
        nde.prev = cur

        self.len += 1
        return
        

    def deleteAtIndex(self, index: int) -> None:
        if(index>=self.len):
            return

        cnt = 0
        cur = self.head
        while(cnt < index):
            cur = cur.next
            cnt += 1           # i missed the line: forgot the most important part here
        
        nxt = cur.next.next

        cur.next = nxt
        nxt.prev = cur

        self.len -= 1
        return


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)