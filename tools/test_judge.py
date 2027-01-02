"""uv run --with pillow python -m unittest tools.test_judge"""
import hashlib
import json
import pathlib
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

from tools import judge, review


def opinion(keys):
    return {"pass": True, "parts": {k: {"判定": "一致", "根拠": ""} for k in keys}}


class ReviewTest(unittest.TestCase):
    def setUp(self):
        self.checks = {k: (1, "範囲内") for k in judge.TOLERANCE}
        self.looks = [opinion(review.FACE) for _ in range(2)]
        self.whole = opinion(review.WHOLE)
        self.good, passed = review.evidence(self.checks, self.looks, self.whole)
        self.assertTrue(passed)
        self.base = [dict(self.good, 虹彩の形="差") for _ in range(3)]

    def decide(self, *rows):
        return review.assess_group(self.base, list(rows), "目")

    def test_no_adoption_after_one(self):
        result = self.decide(self.good)
        self.assertTrue(result["confirm"])
        self.assertFalse(result["adopt"])

    def test_joint_success(self):
        self.assertTrue(self.decide(self.good, self.base[0], self.good)["adopt"])
        # 各項目は2枚ずつ成功。全部を満たす絵はない。
        result = self.decide(dict(self.good, 瞳の間隔="差"), dict(self.good, 虹彩の形="差"),
                             dict(self.good, 頭身="未確認"))
        self.assertFalse(result["adopt"])
        self.assertEqual(result["count"], 0)

    def test_numbers_alone_and_split_votes_fail(self):
        self.looks[0]["parts"]["虹彩の形"]["判定"] = "差"
        row, passed = review.evidence(self.checks, self.looks, self.whole)
        self.assertFalse(passed)
        self.assertFalse(self.decide(row)["confirm"])
        self.assertFalse(self.decide(row, row, row)["adopt"])

    def test_unknown_and_regression_fail(self):
        for key in ("虹彩の縦横比", "まぶたと虹彩の間の白", "髪の描き方", "全体の明暗と塗り"):
            with self.subTest(key=key):
                self.assertFalse(self.decide(dict(self.good, **{key: "未確認"}))["confirm"])
        for b in self.base:
            b["頬の入り角"] = "未確認"
        self.assertIn("新しい差: 頬の入り角", self.decide(dict(self.good, 頬の入り角="差"))["reasons"][0])

    def test_local_success_is_not_overall_pass(self):
        for b in self.base:
            b["髪の描き方"] = "差"
        self.looks[1]["pass"] = False
        self.looks[1]["parts"]["髪の描き方"]["判定"] = "差"
        row, passed = review.evidence(self.checks, self.looks, self.whole)
        self.assertFalse(passed)
        self.assertTrue(self.decide(row, row, row)["adopt"])
        self.assertFalse(review.assess_group(self.base, [row], "目", ["髪の描き方"])["confirm"])

    def test_already_matched_is_not_progress(self):
        self.base = [self.good] * 3
        self.assertFalse(self.decide(self.good)["confirm"])

    def test_controls_invalidate_before_adoption(self):
        self.looks[1]["parts"]["虹彩の形"]["判定"] = "差"
        report = {"controls": {"big": self.looks}, "whole_control": self.whole,
                  "probe": [], "images": [{}]}
        judge.evaluate(report, {"axes": {"頭身": [5, 6]}}, None, "measure")
        self.assertFalse(report["valid"])
        self.assertIn("big", report["failed"])
        self.assertEqual(report["adopted"], [])

    def test_isolated_eyes_override_face_match(self):
        report = {"controls": {"big": self.looks}, "whole_control": self.whole,
                  "eye_controls": {"big": {"shape": "同じ"}}, "probe": [],
                  "images": [{"path": f"a-{i}.png", "looks": self.looks, "whole": self.whole,
                              "eye": {"shape": shape}}
                             for i, shape in enumerate(("縦に長い", "未確認", "同じ"), 1)]}
        context = ({"focus": "目"}, [{"states": b} for b in self.base])
        with patch.object(judge, "score", return_value=self.checks):
            judge.evaluate(report, {"eye_centers": {"big": []}}, context, "confirm")
        self.assertEqual(report["passed"], ["a-3.png"])
        self.assertEqual(report["adopted"], [])
        self.assertEqual(report["groups"]["a"]["count"], 1)

    def test_orientation_preserves_aspect_ratio(self):
        from PIL import Image
        face = Image.new("RGB", (1000, 1000), "white")
        for x, y in [(200, 200), (200, 448)]:
            face.paste("black", (x-10, y-10, x+10, y+10))
        strip = judge.eye_strip(face, [(200, 200), (200, 448)])
        self.assertEqual(strip.getpixel((166, 100)), (0, 0, 0))
        self.assertEqual(strip.getpixel((414, 100)), (0, 0, 0))
        self.assertEqual(strip.getpixel((166, 112)), (255, 255, 255))

    def test_gap_requires_both_eyes_in_both_readings(self):
        clear = {s: {"白目": "離れる"} for s in "LR"}
        contact = dict(clear, L={"白目": "接する"})
        unseen = dict(clear, R={"白目": "未確認"})
        self.assertEqual(review.gap_state([clear, clear]), review.MATCH)
        self.assertEqual(review.gap_state([clear, contact]), review.DIFFERENT)
        self.assertEqual(review.gap_state([unseen, clear]), review.UNKNOWN)
        self.assertEqual(review.gap_state([unseen, contact]), review.DIFFERENT)
        self.assertEqual(review.gap_state([judge.iris_gap(None)] * 2), review.UNKNOWN)
        with self.assertRaises(ValueError):
            review.gap_state([clear])

    def test_gap_is_independent_of_face_and_shape(self):
        clear = {s: {"白目": "離れる"} for s in "LR"}
        report = {"controls": {"big": self.looks}, "whole_control": self.whole,
                  "eye_controls": {"big": {"shape": "同じ"}}, "probe": [],
                  "gap_controls": {"big": [clear, clear]},
                  "images": [{"path": f"a-{n}.png", "looks": self.looks, "whole": self.whole,
                              "eye": {"shape": "同じ"}, "gap": [clear, dict(clear, R={"白目": vote})]}
                             for n, vote in enumerate(("接する", "未確認", "離れる"), 1)]}
        criteria = {"eye_centers": {"big": []}, "require_iris_gap": True}
        context = ({"focus": "目"}, [{"states": {**b, review.GAP: "差"}} for b in self.base])
        with patch.object(judge, "score", return_value=self.checks):
            judge.evaluate(report, criteria, context, "confirm")
            self.assertEqual(report["passed"], ["a-3.png"])
            self.assertEqual(report["groups"]["a"]["count"], 1)
            self.assertEqual(report["adopted"], [])
            self.assertEqual([i["states"][review.GAP] for i in report["images"]], ["差", "未確認", "一致"])
            report["gap_controls"]["big"] = report["images"][1]["gap"]
            judge.evaluate(report, criteria, context, "confirm")
            self.assertFalse(report["valid"])
            self.assertEqual(report["groups"], {})

    def test_unknown_part_is_not_a_match(self):
        del self.looks[0]["parts"]["虹彩の形"]
        with self.assertRaises(KeyError):
            review.evidence(self.checks, self.looks, self.whole)


class StageTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        self.args = SimpleNamespace(out=self.root / "out.json", focus="目",
                                    baseline=self.root / "base.json", base_variant=None, screen=None)
        self.base = {"valid": True, "stage": "measure", "criteria_id": "id",
                     "images": [{"path": f"base-{i}.png", "image_id": str(i)} for i in range(1, 4)]}
        self.args.baseline.write_text(json.dumps(self.base))

    def item(self, key, prompt=None):
        path = self.root / (key + ".png")
        path.write_bytes(key.encode())
        record = {"image": path.name, "ok": True, "verbatim": True, "prompt_id": prompt or key[0],
                  "image_id": hashlib.sha256(path.read_bytes()).hexdigest()}
        with (self.root / "generation.jsonl").open("a") as f:
            print(json.dumps({"results": [record]}), file=f)
        return {"path": str(path), "face": [0, 0, 1, 1]}

    def screen(self):
        rows = [self.item(k + "-1") for k in "abcd"]
        plan, _ = judge.prepare(self.args, "id", rows)
        self.args.screen = self.root / "screen.json"
        self.args.screen.write_text(json.dumps({**self.base, "stage": "screen", "plan": plan,
                                                "images": rows, "groups": {"a": {"confirm": True}}}))
        return rows[0]

    def test_confirm_original_and_two_continuations(self):
        items = [self.screen(), self.item("a-2"), self.item("a-3")]
        judge.prepare(self.args, "id", items)
        items[0]["face"] = [0, 0, .5, .5]
        with self.assertRaisesRegex(ValueError, "切り出し"):
            judge.prepare(self.args, "id", items)

    def test_wrong_prompt(self):
        with self.assertRaisesRegex(ValueError, "同じ文"):
            judge.prepare(self.args, "id", [self.screen(), self.item("a-2"), self.item("a-3", "b")])

    def test_cannot_revive_rejected_group(self):
        self.screen()
        with self.assertRaisesRegex(ValueError, "初回を通った"):
            judge.prepare(self.args, "id", [self.item("b-2")])

    def test_duplicate_and_invalid_baseline(self):
        row = self.item("a-1")
        with self.assertRaisesRegex(ValueError, "重複"):
            judge.prepare(self.args, "id", [row, row])
        with self.assertRaisesRegex(ValueError, "条件"):
            judge.prepare(self.args, "changed", [row])
        self.args.baseline.write_text(json.dumps({**self.base, "valid": False}))
        with self.assertRaisesRegex(ValueError, "無効"):
            judge.prepare(self.args, "id", [row])

    def test_confirmation_to_next_baseline(self):
        items = [self.screen(), self.item("a-2"), self.item("a-3")]
        plan, _ = judge.prepare(self.args, "id", items)
        checks = {k: (1, "範囲内") for k in judge.TOLERANCE}
        looks = [opinion(review.FACE) for _ in range(2)]
        whole = opinion(review.WHOLE)
        good, _ = review.evidence(checks, looks, whole)
        base = [{"states": dict(good, 虹彩の形="差")} for _ in range(3)]
        report = {"criteria_id": "id", "controls": {"big": looks}, "whole_control": whole, "probe": [],
                  "images": [{**i, "looks": looks, "whole": whole} for i in items]}
        with patch.object(judge, "score", return_value=checks):
            judge.evaluate(report, {}, (plan, base), "confirm")
        self.assertEqual(report["adopted"], ["a"])
        self.args.baseline.write_text(json.dumps(report))
        self.args.screen = None
        self.args.base_variant = "b"
        rows = [self.item(k + "-1") for k in "efgh"]
        with self.assertRaisesRegex(ValueError, "採用済み"):
            judge.prepare(self.args, "id", rows)
        self.args.base_variant = "a"
        _, next_base = judge.prepare(self.args, "id", rows)
        self.assertEqual(len(next_base), 3)
