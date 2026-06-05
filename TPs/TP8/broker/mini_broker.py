import hashlib

class MiniBroker:
    def __init__(self, partitions=3):
        self.partitions = partitions
        self.topics = {i: [] for i in range(partitions)}

    def _partition(self, key):
        return int(hashlib.md5(key.encode()).hexdigest(), 16) % self.partitions

    def publish(self, key, value):
        partition = self._partition(key)
        offset = len(self.topics[partition])

        self.topics[partition].append({
            "key": key,
            "value": value
        })

        print(f"[BROKER] {key} → partition={partition} offset={offset}")

        return partition, offset

    def consume(self, partition, offset):
        return self.topics[partition][offset:]