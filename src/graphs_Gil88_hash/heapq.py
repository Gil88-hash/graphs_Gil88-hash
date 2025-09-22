
class MinHeap:
    
    def __init__(self):
        self.heap = []
        self.size = 0
    
    def parent(self, i):
        return (i - 1) // 2
    
    def left_child(self, i):
        return 2 * i + 1
    
    def right_child(self, i):
        return 2 * i + 2
    
    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
    
    def heapify_up(self, i):
        while i > 0 and self.heap[self.parent(i)][0] > self.heap[i][0]:
            self.swap(i, self.parent(i))
            i = self.parent(i)
    
    def heapify_down(self, i):
        min_index = i
        left = self.left_child(i)
        right = self.right_child(i)
        
        if left < self.size and self.heap[left][0] < self.heap[min_index][0]:
            min_index = left
        
        if right < self.size and self.heap[right][0] < self.heap[min_index][0]:
            min_index = right
        
        if i != min_index:
            self.swap(i, min_index)
            self.heapify_down(min_index)
    
    def push(self, priority, item):
        self.heap.append((priority, item))
        self.size += 1
        self.heapify_up(self.size - 1)
    
    def pop(self):
        if self.size == 0:
            raise IndexError("pop from empty heap")
        
        min_item = self.heap[0]
        self.heap[0] = self.heap[self.size - 1]
        self.size -= 1
        self.heap.pop()
        
        if self.size > 0:
            self.heapify_down(0)
        
        return min_item
    
    def is_empty(self):
        return self.size == 0
    
    def peek(self):
        if self.size == 0:
            raise IndexError("peek from empty heap")
        return self.heap[0]