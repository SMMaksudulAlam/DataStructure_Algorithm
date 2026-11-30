import heapq as hq
from sortedcontainers import SortedList
class Leaderboard:
    """
    # I am a stupid! I unnecessarily complicated the things with lazy deletion. I could build the heap of size k at the time of top() only.

    def __init__(self):
        self.hmap = {} # only hmap is not enough, it cannot remember early value in the heap and thus we end with pushing a valid entry which was obsolate but get valid again because of repeatation
        self.h = []
        self.lazy = set()

    def addScore(self, playerId: int, score: int) -> None:
        early_val = self.hmap.get(playerId, 0)

        self.hmap[playerId] = self.hmap.get(playerId, 0) + score
        if(early_val != 0):
            self.lazy.add((playerId, early_val)) # we need to track which element just got obsolate

        if((playerId, self.hmap[playerId]) in self.lazy):  # if now valid entry is already in the heap (it was obsolate byt recent update makes it valid again), we should not push it again to the heap. otherwise, it will be counted twice and we will get wrong answer
            self.lazy.remove((playerId, self.hmap[playerId]))
        else:
            hq.heappush(self.h, (-self.hmap[playerId], playerId)) # only push an element in the heap if if the entry is not already in the heap
        return
        #TC --> O(logn)

    def top(self, K: int) -> int:
        ans = 0
        buffer = []
        while(self.h and K>0):
            score, playerId = hq.heappop(self.h)
            score = -score
            if((playerId, score) not in self.lazy):
                ans += score
                K-=1
                buffer.append((-score, playerId))
            else:
                self.lazy.remove((playerId, score)) #i forgot this one. once an obsolate item is removed from the heap, we also need to remove it from lazy

        while(buffer):
            e = buffer.pop()
            hq.heappush(self.h, e)

        return ans
        #TC --> O(klogn) on average

    def reset(self, playerId: int) -> None:
        self.lazy.add((playerId, self.hmap[playerId]))
        self.hmap[playerId] = 0
        return
        # TC --> O(1)

    """
    
    """
    def __init__(self):
        self.scores = {}

    def addScore(self, playerId: int, score: int) -> None:
        self.scores[playerId] = self.scores.get(playerId, 0) + score
        return

    def top(self, K: int) -> int:
        h = []
        for pId, scr in self.scores.items():
            '''
            if(len(h)<K):
                hq.heappush(h, (scr))
            else:
                if(h[0]<scr):
                    hq.heappop(h)
                    hq.heappush(h, (scr)) #i worte it without the indentation, gave false result
            '''
            hq.heappush(h, (scr)) #this is the simplistic ways to do that.
            while(len(h)>K):
                hq.heappop(h)
        return sum(h)

    def reset(self, playerId: int) -> None:
        self.scores[playerId] = 0
        return

    """
    
    def __init__(self):
        self.sl = SortedList()
        self.map = {}

    def addScore(self, playerId: int, score: int) -> None:
        slate_val = self.map.get(playerId, 0)
        if(slate_val != 0):
            self.sl.discard((slate_val, playerId))
        self.map[playerId] = self.map.get(playerId, 0) + score
        self.sl.add((self.map[playerId], playerId))
        return

    def top(self, K: int):
        ans = 0
        ind = len(self.sl) - 1
        while(K>0 and ind>=0):
            ans += self.sl[ind][0]
            K-=1
            ind-=1
        return ans

    def reset(self, playerId: int):
        slate_val = self.map[playerId]
        if(slate_val != 0):
            self.sl.discard((slate_val, playerId))
        self.map[playerId] = 0
        return

# Your Leaderboard object will be instantiated and called as such:
# obj = Leaderboard()
# obj.addScore(playerId,score)
# param_2 = obj.top(K)
# obj.reset(playerId)