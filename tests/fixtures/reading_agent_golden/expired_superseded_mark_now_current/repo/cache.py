import os


class Cache:
    def __init__(self, directory):
        self._directory = directory
        self._entries = {}

    def get(self, key):
        return self._entries.get(key)

    def put(self, key, value):
        self._entries[key] = value
        with open(os.path.join(self._directory, key), "w") as f:
            f.write(value)
