import json
import pathlib
import logging
from src.processor import WindowState

logger = logging.getLogger("checkpoint")


def save_checkpoint(processor, path):
    state = {}

    for (sid, wk), ws in processor.state.items():
        state[f"{sid}|{wk}"] = ws.to_dict()

    data = {
        "max_event_time": processor.max_event_time,
        "events_processed": processor.events_processed,
        "state": state
    }

    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2))

    logger.info(f"💾 CHECKPOINT SAVE ({len(state)} keys)")


def load_checkpoint(processor, path):
    p = pathlib.Path(path)

    if not p.exists():
        logger.info("ℹ️ No checkpoint found")
        return False

    data = json.loads(p.read_text())

    processor.max_event_time = data.get("max_event_time", 0.0)
    processor.events_processed = data.get("events_processed", 0)

    for k, v in data.get("state", {}).items():
        sid, wk = k.split("|")

        ws = WindowState()
        ws.count = v["count"]
        ws.sum_temp = v["sum_temp"]
        ws.sum_humidity = v["sum_humidity"]
        ws.min_temp = v["min_temp"]
        ws.max_temp = v["max_temp"]

        processor.state[(sid, int(float(wk)))] = ws

    logger.info(f"♻️ CHECKPOINT RESTORED ({len(processor.state)} keys)")
    return True