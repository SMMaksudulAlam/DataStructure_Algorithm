class Solution:
    def stoneGameIII(self, stoneValue: list[int]) -> str:
        @lru_cache(None)

        def play(ind, turn):
            if(ind >= len(stoneValue)):
                return 0, 0

            if(turn == "Alice"):
                potentials = []
                a, b = play(ind+1, "Bob")
                potentials.append((a+stoneValue[ind], b))

                if(ind+1<len(stoneValue)):
                    a, b = play(ind+2, "Bob")
                    potentials.append((a+stoneValue[ind]+stoneValue[ind+1], b))

                if(ind+2<len(stoneValue)):
                    a, b = play(ind+3, "Bob")
                    potentials.append((a+stoneValue[ind]+stoneValue[ind+1]+stoneValue[ind+2], b))

                win = False
                for a, b in potentials:
                    if(a>b):
                        win = True
                        break
                if(win):
                    alice, bob = 0, 0
                    for a, b in potentials:
                        if(a>b and a-b > alice - bob):
                            alice, bob = a, b
                    return alice, bob
                else:
                    alice, bob = 0, math.inf
                    for a, b in potentials:
                        if(b-a < bob - alice):
                            alice, bob = a, b
                    return alice, bob
            
            else:
                potentials = []
                a, b = play(ind+1, "Alice")
                potentials.append((a, b+stoneValue[ind]))

                if(ind+1<len(stoneValue)):
                    a, b = play(ind+2, "Alice")
                    potentials.append((a, b+stoneValue[ind]+stoneValue[ind+1]))

                if(ind+2<len(stoneValue)):
                    a, b = play(ind+3, "Alice")
                    potentials.append((a, b+stoneValue[ind]+stoneValue[ind+1]+stoneValue[ind+2]))

                win = False
                for a, b in potentials:
                    if(b>a):
                        win = True
                        break
                if(win):
                    alice, bob = 0, 0
                    for a, b in potentials:
                        if(b>a and b-a > bob-alice):
                            alice, bob = a, b
                    return alice, bob
                else:
                    alice, bob = math.inf, 0
                    for a, b in potentials:
                        if(a-b < alice-bob):
                            alice, bob = a, b
                    return alice, bob
            return -1, -1

        alice, bob = play(0, "Alice")

        if(alice > bob):
            return "Alice"
        if(alice == bob):
            return "Tie"
        
        return "Bob"

        #TC --> O(n)
