import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


WORKER_PATH = Path(__file__).resolve().parents[1] / ".claude" / "local_worker.py"


def load_worker():
    spec = importlib.util.spec_from_file_location("local_worker", WORKER_PATH)
    worker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(worker)
    return worker


class LocalWorkerTests(unittest.TestCase):
    def test_one_shot_worker_returns_after_running_one_batch(self):
        worker = load_worker()
        with tempfile.TemporaryDirectory() as directory:
            worker.QUEUE_FILE = Path(directory) / "test_queue.json"
            worker.QUEUE_FILE.write_text(
                json.dumps({"tasks": [{"id": "sample", "cmd": "unused", "status": "pending"}]}),
                encoding="utf-8",
            )
            calls = []

            def run_once(*args, **kwargs):
                calls.append(args)
                return SimpleNamespace(returncode=0)

            with (
                patch.object(worker.subprocess, "run", run_once),
                patch.object(worker.time, "sleep", side_effect=AssertionError("one-shot worker must not sleep")),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                result = worker.main([])

        self.assertEqual(result, 0)
        self.assertEqual(len(calls), 1)

    def test_one_shot_worker_exits_when_queue_is_empty(self):
        worker = load_worker()
        with tempfile.TemporaryDirectory() as directory:
            worker.QUEUE_FILE = Path(directory) / "missing_queue.json"
            with (
                patch.object(worker.subprocess, "run", side_effect=AssertionError("no tasks should be run")),
                patch.object(worker.time, "sleep", side_effect=AssertionError("one-shot worker must not sleep")),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                result = worker.main([])

        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()
