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
        """
        self.sp_matrix = {}
        for i in range(n):
            self.sp_matrix[(i, 1)] = parent[i]
        
        cur_dis = 2
        while(cur_dis < n):
            intermediate_dis = cur_dis // 2
            for i in range(n):
                if((i, intermediate_dis) in self.sp_matrix):
                    intermediate_node = self.sp_matrix[(i, intermediate_dis)]
                    if((intermediate_node, intermediate_dis) in self.sp_matrix):
                        self.sp_matrix[(i, cur_dis)] = self.sp_matrix[(intermediate_node, intermediate_dis)]
            cur_dis *= 2
        return
        """
        #this works but i used dic instead of 2d list

        limit = n
        left_most_set_bit_set_bit = limit.bit_length() - 1 #0 indexed

        self.sp_table = [[-1]*(left_most_set_bit_set_bit+1) for i in range(n)]

        for i in range(n):
            self.sp_table[i][0] = parent[i]
        
        for p in range(1, left_most_set_bit_set_bit+1):
            mid = p-1
            for i in range(n):
                if(self.sp_table[i][mid]!=-1):
                    mid_point = self.sp_table[i][mid]
                    if(mid_point != -1):
                        self.sp_table[i][p] = self.sp_table[mid_point][mid]
        return


    def getKthAncestor(self, node: int, k: int) -> int:
        """
        if((node, k) in self.sp_matrix):
            return self.sp_matrix[(node, k)]
        
        '''
        dis = 1
        shift = 1
        while((1 << shift) < k):
            dis *= 2
            shift += 1
        '''
        left_most_set_bit_set_bit = k.bit_length() - 1
        dis = 1 << left_most_set_bit_set_bit

        if((node, dis) not in self.sp_matrix):
            return -1

        next_nde = self.sp_matrix[(node, dis)]
        next_dis = k - dis
        return self.getKthAncestor(next_nde, next_dis)
        """
        #this works but i used dic instead of 2d list
        
        left_most_set_bit_set_bit = k.bit_length() - 1
        nearest_smaller_dis = 1<<left_most_set_bit_set_bit

        if(k == nearest_smaller_dis):
            return self.sp_table[node][left_most_set_bit_set_bit]

        mid = left_most_set_bit_set_bit
        if(self.sp_table[node][mid] == -1):
            return -1
        
        return self.getKthAncestor(self.sp_table[node][mid], k-nearest_smaller_dis)

# Your TreeAncestor object will be instantiated and called as such:
# obj = TreeAncestor(n, parent)
# param_1 = obj.getKthAncestor(node,k)