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


# Your TextEditor object will be instantiated and called as such:
# obj = TextEditor()
# obj.addText(text)
# param_2 = obj.deleteText(k)
# param_3 = obj.cursorLeft(k)
# param_4 = obj.cursorRight(k)