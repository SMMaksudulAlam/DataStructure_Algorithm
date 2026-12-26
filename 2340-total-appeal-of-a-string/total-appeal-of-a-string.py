class Solution:
    def appealSum(self, s: str) -> int:
        tree = [0]*(len(s)*4)
        lazy = [0]*(len(s)*4)

        def update_tree(root, r_left, r_right, left, right, val):
            if(lazy[root] != 0):
                ln = r_right - r_left + 1
                tree[root] += ln*lazy[root]
                if(r_left != r_right):
                    left_child = 2*root + 1
                    right_child = 2*root + 2

                    lazy[left_child] += lazy[root]
                    lazy[right_child] += lazy[root]
                lazy[root] = 0 #i missed this line
             
            if(left > r_right or right < r_left or r_left > r_right):
                return
            
            if(left<=r_left and right>=r_right):
                ln = r_right - r_left + 1
                tree[root] += ln*val
                if(r_left != r_right):
                    left_child = 2*root + 1
                    right_child = 2*root + 2

                    lazy[left_child] += val
                    lazy[right_child] += val
                return
            
            mid = (r_left + r_right) // 2
            left_child = 2*root + 1
            right_child = 2*root + 2
            update_tree(left_child, r_left, mid, left, right, val)
            update_tree(right_child, mid+1, r_right, left, right, val)

            tree[root] = tree[left_child] + tree[right_child]
            return
        
        dic = {}
        ans = 0
        for i, e in enumerate(s):
            if(e not in dic):
                update_tree(0, 0, len(s)-1, 0, i, 1)
            else:
                update_tree(0, 0, len(s)-1, dic[e]+1, i, 1)
        
            ans += tree[0]
            dic[e] = i
        return ans