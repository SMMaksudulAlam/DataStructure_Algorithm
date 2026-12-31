"""
class node:
    def __init__(self, ch = ''):
        self.ch = ch
        self.prev = None
        self.next = None


class TextEditor:

    def __init__(self):
        self.head = node()
        self.tail = node()

        self.head.next = self.tail
        self.tail.prev = self.head

        self.cursor = self.tail
        return

    def addText(self, text: str) -> None:
        prev = self.cursor.prev
        for ch in text:
            nde = node(ch)
            prev.next = nde
            nde.prev = prev
            prev = nde
        prev.next = self.cursor
        self.cursor.prev = prev
        return

    def deleteText(self, k: int) -> int:
        cur = self.cursor
        count = 0
        while(count < k and cur.prev != self.head):
            count += 1
            cur = cur.prev
        
        prev = cur.prev
        prev.next = self.cursor
        self.cursor.prev = prev
        return count


    def cursorLeft(self, k: int) -> str:
        cur = self.cursor
        count = 0
        while(count < k and cur.prev != self.head):
            count += 1
            cur = cur.prev

        self.cursor = cur

        if(self.cursor.prev == self.head):
            return ""

        s = ""
        cur = self.cursor
        count = 0
        while(count < 10 and cur.prev != self.head):
            if(count != 0):
                s += cur.ch
            count += 1
            cur = cur.prev

        s += cur.ch
        return s[::-1]
            

    def cursorRight(self, k: int) -> str:
        cur = self.cursor.prev
        count = 0
        while(count < k and cur.next != self.tail):
            count += 1
            cur = cur.next

        self.cursor = cur.next

        if(self.cursor.prev == self.head):
            return ""

        s = ""
        cur = self.cursor
        count = 0
        while(count < 10 and cur.prev != self.head):
            if(count != 0):
                s += cur.ch
            count += 1
            cur = cur.prev
        
        s += cur.ch
        return s[::-1]

"""
#this works perfectly fine
#but following one is more interesting

class TextEditor:

    def __init__(self):
        self.left = deque()
        self.right = deque()
        return

    def addText(self, text: str) -> None:
        for ch in text:
            self.left.append(ch)

    def deleteText(self, k: int) -> int:
        count = 0
        while(self.left and count < k):
            self.left.pop()
            count += 1
        return count


    def cursorLeft(self, k: int) -> str:
        count = 0
        while(self.left and count < k):
            self.right.appendleft(self.left.pop())
            count += 1
        
        s = ""
        for i in range(min(10, len(self.left))):
            s += self.left[-(i+1)]
        return s[::-1]
            

    def cursorRight(self, k: int) -> str:
        count = 0
        while(self.right and count < k):
            self.left.append(self.right.popleft())
            count += 1
        s = ""
        for i in range(min(10, len(self.left))):
            s += self.left[-(i+1)]
        return s[::-1]


# Your TextEditor object will be instantiated and called as such:
# obj = TextEditor()
# obj.addText(text)
# param_2 = obj.deleteText(k)
# param_3 = obj.cursorLeft(k)
# param_4 = obj.cursorRight(k)