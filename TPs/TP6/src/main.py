import queue, json, pathlib, logging

from src.events import Event
from src.source import EventSource
from src.processor import StreamProcessor
from src.attendance import AttendanceSystem

logging.basicConfig(level=logging.INFO)

def main():

    events = json.loads(pathlib.Path("data/events.json").read_text())

    q = queue.Queue()
    processor = StreamProcessor()
    attendance = AttendanceSystem()

    source = EventSource(events, q, delay=0.05)
    source.start()

    while True:
        raw = q.get()

        if raw is None:
            break

        event = Event.from_dict(raw)

        status, wk = processor.process_event(event)

        # DEBUG (très utile)
        print(f"{event.matricule} -> {status}")

        attendance.process(event, status)

        processor.flush_closed_windows()

    # 🔥 flush final
    for (mat, wk), ws in processor.state.items():
        processor.flushed_windows.append({
            "matricule": mat,
            "window_start": wk,
            "window_end": wk + 120,
            **ws.to_dict()
        })

    pathlib.Path("outputs").mkdir(exist_ok=True)

    pathlib.Path("outputs/attendance.json").write_text(
        json.dumps([r.to_dict() for r in attendance.records.values()], indent=2)
    )

    pathlib.Path("outputs/windows.json").write_text(
        json.dumps(processor.flushed_windows, indent=2)
    )

    print("✅ SYSTEM DONE")

if __name__ == "__main__":
    main()