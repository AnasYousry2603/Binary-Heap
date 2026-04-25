class MinHeap:
    def __init__(self):
        self.array = []
        self.size = 0

        
    
    def _left(self, node):
        p = 2 * node + 1
        return -1 if p >= self.size else p

    def _right(self, node):
        p = 2 * node + 2
        return -1 if p >= self.size else p
    
    def _parent(self, node):
        return -1 if node == 0 else (node - 1) // 2
    
    def _heapify_up(self, child_pos):
        par_pos = self._parent(child_pos)
        if child_pos == 0 or self.array[child_pos] > self.array[par_pos]:
            return 
        self.array[child_pos], self.array[par_pos] = \
            self.array[par_pos], self.array[child_pos]
        self._heapify_up(par_pos)

    def push(self, key):
        if self.size + 1 >= len(self.array):
            self.array.append(None)
        
        self.array[self.size] = key
        self.size += 1
        self._heapify_up(self.size-1)

    def top(self):
        assert not self.is_empty()
        return self.array[0]

    def is_empty(self):
        return self.size == 0
    
    def _heapify_down(self, par_pos):
        child_pos = self._left(par_pos)
        right_child_pos = self._right(par_pos)

        if child_pos == -1:    #no children
            return
        # is right smaller than left
        if right_child_pos != -1 and self.array[child_pos] > self.array[right_child_pos]:
            child_pos = right_child_pos

        if self.array[par_pos] > self.array[child_pos]:
            self.array[child_pos], self.array[par_pos] = \
                self.array[par_pos], self.array[child_pos]
        self._heapify_down(child_pos)
        

    def pop(self):
        assert not self.is_empty()
        self.size -= 1
        result = self.array[0]
        self.array[0] = self.array[self.size]
        # Notice here, it's
        # self.array[self.size] not self.array[self.size-1]
        # we already decremented it in the beggining
        return result

    def is_heap(self, parent_pos=0):
  
        if parent_pos == -1:
            return True
        
        left_child = self._left(parent_pos)
        right_child = self._right(parent_pos)

        if self._left(parent_pos) != -1 and self.array[parent_pos] > self.array[left_child]:
            return False
        
        if self._right(parent_pos) != -1 and self.array[right_child] < self.array[parent_pos]:
            return False
        
        return self.is_heap(left_child) and self.is_heap(right_child)

    



if __name__ == "__main__":

    minHeap = MinHeap()
    lst = [2, 17, 22, 10, 8, 37, 14, 19, 7, 6, 5, 12, 25, 30]

    for val in lst:
        minHeap.push(val)

    assert minHeap.is_heap()

    minHeap.array[0], minHeap.array[-1] = minHeap.array[-1], minHeap.array[0]
    assert not minHeap.is_heap()

