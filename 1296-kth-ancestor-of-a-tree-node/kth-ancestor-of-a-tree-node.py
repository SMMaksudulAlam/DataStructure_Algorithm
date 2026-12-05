class node:
    def __init__(self, id, parent):
        self.id = id
        self.parent = parent

class TreeAncestor:
    """
    def __init__(self, n: int, parent: list[int]):
        self.nodes = {}
        for i in range(n):
            nde = node(i, parent[i])
            self.nodes[i] = nde
        return

    def getKthAncestor(self, node: int, k: int) -> int:
        nde = self.nodes.get(node, None)
        count = 0
        while(True):
            if(count == k):
                return nde.id
            p_id = nde.parent
            nde = self.nodes.get(p_id, None)
            if(not nde):
                break
            count+=1
        return -1
    """
    #TC --> O(nlogn) --> this is in correct complexity. i assumed it is a binary tree.#in reality, the last implementation could be O(n*k)

    def __init__(self, n: int, parent: list[int]):
        self.sp_matrix = {}
        for i in range(n):
            self.sp_matrix[(i, 1)] = parent[i]
        
        cur_dis = 2
        while(cur_dis < (5*(10**4))):
            intermediate_dis = cur_dis // 2
            for i in range(n):
                if((i, intermediate_dis) in self.sp_matrix):
                    intermediate_node = self.sp_matrix[(i, intermediate_dis)]
                    if((intermediate_node, intermediate_dis) in self.sp_matrix):
                        self.sp_matrix[(i, cur_dis)] = self.sp_matrix[(intermediate_node, intermediate_dis)]
            cur_dis *= 2
        return

    def getKthAncestor(self, node: int, k: int) -> int:
        if((node, k) in self.sp_matrix):
            return self.sp_matrix[(node, k)]
        
        """
        dis = 1
        shift = 1
        while((1 << shift) < k):
            dis *= 2
            shift += 1
        """
        
        highest_set_bit = k.bit_length() - 1
        dis = 1 << highest_set_bit

        if((node, dis) not in self.sp_matrix):
            return -1

        next_nde = self.sp_matrix[(node, dis)]
        next_dis = k - dis
        return self.getKthAncestor(next_nde, next_dis)

# Your TreeAncestor object will be instantiated and called as such:
# obj = TreeAncestor(n, parent)
# param_1 = obj.getKthAncestor(node,k)