import threading
import time

class EventSource:
    def __init__(self, events, q, delay=0.2):
        self.events = events
        self.q = q
        self.delay = delay

    def start(self):
        threading.Thread(target=self.run).start()

    def run(self):
        for e in self.events:
            self.q.put(e)
            time.sleep(self.delay)

        self.q.put(None)