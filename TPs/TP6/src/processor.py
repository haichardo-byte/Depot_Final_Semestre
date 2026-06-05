class WindowState:
    def __init__(self):
        self.entries = 0
        self.exits = 0

    def to_dict(self):
        return {
            "entries": self.entries,
            "exits": self.exits
        }


class StreamProcessor:
    def __init__(self, window_size=120, allowed_lateness=60):
        self.window_size = window_size
        self.allowed_lateness = allowed_lateness

        self.max_event_time = 0
        self.state = {}  # (matricule, window_start) -> WindowState
        self.flushed_windows = []

    def get_window_start(self, timestamp):
        return int(timestamp // self.window_size) * self.window_size

    def process_event(self, event):
        # 🔥 update max event time
        self.max_event_time = max(self.max_event_time, event.event_time)

        # 🔥 compute watermark
        watermark = self.max_event_time - self.allowed_lateness

        wk = self.get_window_start(event.event_time)
        key = (event.matricule, wk)

        if key not in self.state:
            self.state[key] = WindowState()

        # 🔥 lateness check
        if event.event_time < watermark:
            status = "late-accepted"
        else:
            status = "on-time"

        # 🔥 update state
        if event.event_type == "entry":
            self.state[key].entries += 1
        else:
            self.state[key].exits += 1

        return status, wk

    def flush_closed_windows(self):
        watermark = self.max_event_time - self.allowed_lateness
        to_remove = []

        for (mat, wk), ws in self.state.items():
            window_end = wk + self.window_size

            # 🔥 condition fermeture fenêtre
            if window_end < watermark:
                self.flushed_windows.append({
                    "matricule": mat,
                    "window_start": wk,
                    "window_end": window_end,
                    **ws.to_dict()
                })
                to_remove.append((mat, wk))

        # supprimer fenêtres flush
        for key in to_remove:
            del self.state[key]