class roundrobin:
    def __init__(self, backends):
        self.backends = backends
        self.index = 0

    def next(self):
        backend = self.backends[self.index]
        self.index = (self.index + 1) % len(self.backends)
        return backend