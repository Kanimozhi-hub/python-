class BatchDataIterator:
    def __init__(self, data_source, batch_size):
        """
        data_source: any iterable (file, list, generator)
        batch_size: number of records per batch
        """
        self.iterator = iter(data_source)
        self.batch_size = batch_size

    def __iter__(self):
        return self

    def __next__(self):
        batch = []

        try:
            for _ in range(self.batch_size):
                batch.append(next(self.iterator))
        except StopIteration:
            if not batch:  # If no data was collected
                raise StopIteration

        return batch
data = [f"Record {i}" for i in range(1, 11)]
processor = BatchDataIterator(data, batch_size=3)

for batch in processor:
    print("Processing:", batch)
