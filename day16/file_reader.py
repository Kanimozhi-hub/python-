class FileReaderIterator:
    def __init__(self, filename, chunk_size=3):
        self.file = open(filename, "r")   # Lazy loading
        self.chunk_size = chunk_size

    def __iter__(self):
        return self

    def __next__(self):
        """
        Read chunk_size lines.
        StopIteration is raised when file is fully read.
        """
        lines = [self.file.readline().strip() for _ in range(self.chunk_size)]

        # If all lines are empty → file ended
        if not any(lines):
            self.file.close()
            raise StopIteration

        return lines
with open("sample.txt", "w") as file:
    file.write("Line 1\nLine 2\nLine 3\nLine 4\nLine 5\nLine 6\nLine 7\nLine 8\n")
reader = FileReaderIterator("sample.txt", chunk_size=2)

print(next(reader))  # ['Line 1', 'Line 2']
print(next(reader))  # ['Line 3', 'Line 4']
print(next(reader))  # ['Line 5', 'Line 6']
print(next(reader))  # ['Line 7', 'Line 8']
