class Node:
    def __init__(self, key: int, val: int): 
        self.val = val 
        self.key = key
        self.next = None
        self.prev = None 



class LRUCache:

    '''

    the doubly linked list will allow all operations to be O(1) b/c when you put you just append to the last
    element in the linked list or if you have to replace, find the value you are replacing and simply adjust the pointers

    we are also able to find values because we will have a hash map that for every key there is a node assoiated with 
    it and so we can access the node quicky 


    #why does this specific structure work 
    '''

    def __init__(self, capacity: int):
        self.mp = {}
        self.capacity = capacity 
        
        self.front = Node(0, 0)
        self.back = Node(0, 0)
        
        self.front.next = self.back
        self.back.prev = self.front 
    
    def remove(self, node):
        before = node.prev
        after = node.next

        before.next = after
        after.prev = before
    
    def insert(self, node):

        right = self.back.prev

        right.next = node
        node.prev = right 
        
        node.next = self.back
        self.back.prev = node



    def get(self, key: int) -> int:

        if key in self.mp:
            node = self.mp[key]
            self.remove(node)
            self.insert(node)

            return self.mp[key].val
        
        else:
            return -1


        

    
    def put(self, key: int, value: int) -> None:

        if key in self.mp:
            self.remove(self.mp[key])

        self.mp[key] = Node(key, value)
        self.insert(self.mp[key])

        if len(self.mp) > self.capacity:
            lru = self.front.next
            self.remove(lru)
            del self.mp[lru.key]

      
        

        
