import time
import logging

logger = logging.getLogger("metrics")


class Metrics:
    def __init__(self):
        self.start = time.time()
        self.latencies = []

    def record(self, event_time):
        self.latencies.append(time.time() - event_time)

    def report(self, processor, qsize):
        elapsed = time.time() - self.start

        avg_latency = sum(self.latencies) / len(self.latencies) if self.latencies else 0

        logger.info(
            f"📊 processed={processor.events_processed} | "
            f"late={len(processor.late_events)} | "
            f"dropped={len(processor.dropped_events)} | "
            f"state={len(processor.state)} | "
            f"queue={qsize} | "
            f"avg_latency={avg_latency:.3f}s"
        )