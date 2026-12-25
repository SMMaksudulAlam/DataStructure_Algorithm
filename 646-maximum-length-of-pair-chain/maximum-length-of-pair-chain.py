class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort()

        seq = []

        for s, e in pairs:
            if(not seq):
                seq.append(e)
                continue

            if(s>seq[-1]):
                seq.append(e)
            else:
                ind = bisect_left(seq, e)
                if(ind < len(seq)):
                    seq[ind] = e
        return len(seq)    