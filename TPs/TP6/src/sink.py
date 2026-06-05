import json
import pathlib


def write(path, data):
    pathlib.Path(path).parent.mkdir(exist_ok=True)
    pathlib.Path(path).write_text(json.dumps(data, indent=2))


def export(processor):

    write("outputs/late_events.json", processor.late_events)
    write("outputs/windows.json", processor.windows)
    write("outputs/attendance.json", processor.attendance)

    write("outputs/report.json", {
        "processed": processor.processed,
        "late": len(processor.late_events),
        "windows": len(processor.windows)
    })