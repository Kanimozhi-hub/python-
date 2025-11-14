class PaginationIterator:
    def __init__(self, items, page_size):
        self.items = items
        self.page_size = page_size
        self.index = 0   # Current item pointer

    def __iter__(self):
        return self

    def __next__(self):
        """
        Return the next page of items.
        StopIteration is raised when no more pages exist.
        """
        if self.index >= len(self.items):
            raise StopIteration

        start = self.index
        end = min(self.index + self.page_size, len(self.items))

        self.index = end  # Move pointer to next page automatically

        return self.items[start:end]

    def prev(self):
        """
        Move to the previous page and return it.
        Adjust index carefully because __next__() 
        always moves pointer forward by page_size.
        """
        self.index = max(0, self.index - 2 * self.page_size)
        return next(self)
products = [
    "Laptop", "Mouse", "Keyboard",
    "Monitor", "Printer", "Webcam",
    "Headset", "Speaker"
]

page_size = 3
pager = PaginationIterator(products, page_size)

print(next(pager))  # ['Laptop', 'Mouse', 'Keyboard']
print(next(pager))  # ['Monitor', 'Printer', 'Webcam']
print(pager.prev()) # ['Laptop', 'Mouse', 'Keyboard']
print(next(pager))  # ['Monitor', 'Printer', 'Webcam']
print(next(pager))  # ['Headset', 'Speaker']
