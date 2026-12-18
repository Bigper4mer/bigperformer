import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/result_delta.py"
SPEC = importlib.util.spec_from_file_location("result_delta", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def result(*items, status="done", failures=None):
    return {"thread_id": "same-thread", "final_status": status,
            "items": [{"artifacts": [{"type": kind, "content": url} for kind, url in items]}],
            "failures": failures or []}


class ResultDeltaTests(unittest.TestCase):
    def test_history_and_download_new_flags_are_not_new_generation(self):
        old = result(("video", "https://example.com/old.mp4"))
        after = result(("video", "https://example.com/old.mp4"),
                       ("image", "https://example.com/new.png"))
        after["downloaded"] = [{"type": "video", "url": "https://example.com/old.mp4", "new": True}]
        report = MODULE.classify(old, after, "image", 1)
        self.assertEqual(report["status"], "READY_FOR_MEDIA_QA")
        self.assertEqual(report["new_artifacts"], [{"type": "image", "url": "https://example.com/new.png"}])

    def test_done_without_new_artifact_is_not_success(self):
        old = result(("image", "https://example.com/old.png"))
        self.assertEqual(MODULE.classify(old, old, "image", 1)["status"], "REVIEW_REQUIRED")

    def test_unexpected_extra_output_blocks(self):
        after = result(("image", "https://example.com/a.png"), ("video", "https://example.com/b.mp4"))
        self.assertEqual(MODULE.classify({}, after, "image", 1)["status"], "REVIEW_REQUIRED")

    def test_pending_is_not_success_even_with_historical_art(self):
        after = result(("image", "https://example.com/a.png"), status="pending_confirmation")
        self.assertEqual(MODULE.classify({}, after, "image", 1)["status"], "REVIEW_REQUIRED")

    def test_historical_failure_is_not_latest_failure(self):
        failure = {"code": "OLD_MODEL_REJECTION"}
        old = result(failures=[failure])
        after = result(("image", "https://example.com/a.png"), failures=[failure])
        self.assertEqual(MODULE.classify(old, after, "image", 1)["status"], "READY_FOR_MEDIA_QA")
        after["failures"].append({"code": "NEW_FAILURE"})
        self.assertEqual(MODULE.classify(old, after, "image", 1)["status"], "REVIEW_REQUIRED")

    def test_new_warning_blocks_even_when_generation_succeeded(self):
        for key, warning in (("warning", "Reference dropped"),
                             ("warnings", [{"code": "MODEL_SUBSTITUTED"}])):
            with self.subTest(key=key):
                after = result(("video", "https://example.com/new.mp4"))
                after[key] = warning
                after["generation_succeeded"] = True
                report = MODULE.classify(result(), after, "video", 1)
                self.assertEqual(report["status"], "REVIEW_REQUIRED")
                self.assertEqual(report["new_warning_count"], 1)

    def test_historical_warning_does_not_become_a_new_failure(self):
        old = result()
        old["warning"] = "Old reference warning"
        after = result(("video", "https://example.com/new.mp4"))
        after["warning"] = "Old reference warning"
        report = MODULE.classify(old, after, "video", 1)
        self.assertEqual(report["status"], "READY_FOR_MEDIA_QA")
        self.assertEqual(report["new_warning_count"], 0)

    def test_generator_type_outranks_download_label_not_media_qa(self):
        after = result(("video", "https://example.com/new.mp4"))
        after["downloaded"] = [{"type": "image", "url": "https://example.com/new.mp4"}]
        report = MODULE.classify({}, after, "video", 1)
        self.assertEqual(report["status"], "READY_FOR_MEDIA_QA")
        self.assertEqual(report["new_artifacts"], [{"type": "video", "url": "https://example.com/new.mp4"}])

    def test_thread_mismatch_and_bad_url_block(self):
        after = result(("image", "file:///secret.png"))
        after["thread_id"] = "different"
        report = MODULE.classify(result(), after, "image", 1)
        self.assertEqual(report["status"], "REVIEW_REQUIRED")
        self.assertEqual(len(report["issues"]), 2)


if __name__ == "__main__":
    unittest.main()
