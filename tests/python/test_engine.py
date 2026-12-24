# Python tests for the Open Ai Ultimate engine. 24 tests.
# One test loops over all 88 shared behavior cases and compares the full
# answer with tests/shared/golden.json; 22 are unit tests; one checks the
# published answer schema and is skipped when jsonschema is not installed.
# SPDX-License-Identifier: Apache-2.0

import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python"))

from purewhole import VERSION, run_engine  # noqa: E402
from purewhole.engine import (  # noqa: E402
    GATE_COUNT,
    GATE_NAMES,
    INSTRUCTION_MARKER,
    LIMITS,
    REASONS,
    TOOLS,
    build_model_messages,
    evaluate_expression,
    format_number,
    parse_date_ms,
    task_trails_off,
)

SHARED = ROOT / "tests" / "shared"
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


def utc_ms(y, mo, d, hh=0, mi=0, ss=0, ms=0):
    dt = datetime(y, mo, d, hh, mi, ss, ms * 1000, tzinfo=timezone.utc)
    delta = dt - EPOCH
    return delta.days * 86400000 + delta.seconds * 1000 + delta.microseconds // 1000


def options_for(case):
    """Mirrors optionsFor() in tools/make-golden.mjs."""
    opts = {
        "now": case.get("now") or "2026-12-23T12:00:00Z",
        "random_tag": lambda: "testfence",
    }
    model = case.get("model")
    if isinstance(model, dict):
        if model.get("error"):
            def failing(messages, max_chars):
                raise RuntimeError("stand-in model failure")
            opts["model"] = failing
        elif isinstance(model.get("output"), str):
            output = model["output"]

            def stand_in(messages, max_chars, _output=output):
                return _output

            opts["model"] = stand_in
    return opts


def view_of(answer):
    """Mirrors viewOf() in tools/make-golden.mjs."""
    blockage = answer["blockage"]
    return {
        "status": answer["status"],
        "content": answer["content"],
        "reason": blockage["reason"] if blockage else None,
        "gate": blockage["gate"] if blockage else None,
        "next": answer["selfSafeSolution"],
        "precision": answer["measure"]["precision"],
        "proportion": answer["measure"]["proportion"],
        "confidence": answer["measure"]["confidence"],
        "freeToUse": answer["freeToUse"],
        "neededTool": blockage["neededTool"]["name"] if blockage and blockage.get("neededTool") else None,
        "gatesReached": len(answer["trace"]),
    }


def load_shared():
    cases = json.loads((SHARED / "cases.json").read_text(encoding="utf-8"))
    golden = json.loads((SHARED / "golden.json").read_text(encoding="utf-8"))
    return cases, golden


class EngineTests(unittest.TestCase):
    # 1. Shared behavior cases
    def test_shared_88_cases_match_golden(self):
        data, golden = load_shared()
        cases = data["cases"]
        self.assertEqual(len(cases), 88)
        self.assertEqual(len(golden), 88)
        for case in cases:
            with self.subTest(case=case["name"]):
                answer = run_engine(case["request"], **options_for(case))
                self.assertEqual(answer, golden[case["name"]])
                view = view_of(answer)
                for key, expected in case.get("expect", {}).items():
                    self.assertEqual(view[key], expected, f"expect.{key}")

    # 2. Version and gates
    def test_version_and_gate_names(self):
        self.assertEqual(VERSION, "1.0.0")
        self.assertEqual(GATE_COUNT, 7)
        self.assertEqual(GATE_NAMES[1], "Pure Awareness")
        self.assertEqual(GATE_NAMES[4], "Seeing the Whole Field")
        self.assertEqual(GATE_NAMES[7], "Quiet Knowing")

    # 3. Third Door reasons
    def test_third_door_reasons(self):
        self.assertEqual(len(REASONS), 8)
        for reason in (
            "incomplete_intent",
            "insufficient_evidence",
            "provenance_violation",
            "adversarial_injection",
            "missing_tool",
            "policy_boundary",
            "composure_check_failed",
            "adapter_failure",
        ):
            self.assertIn(reason, REASONS)

    # 4. Calculator precedence and parentheses
    def test_calculator_precedence(self):
        self.assertEqual(evaluate_expression("(1250 * 12) / 4"), {"ok": True, "value": 3750})
        self.assertEqual(evaluate_expression("2 + 3 * 4"), {"ok": True, "value": 14})
        self.assertEqual(evaluate_expression("2 * (3 + 4)"), {"ok": True, "value": 14})

    # 5. Calculator unary minus
    def test_calculator_unary(self):
        self.assertEqual(evaluate_expression("-(3 + 4) * -2"), {"ok": True, "value": 14})
        self.assertEqual(evaluate_expression("-5 + 8"), {"ok": True, "value": 3})

    # 6. Calculator decimals and remainder
    def test_calculator_decimals_and_remainder(self):
        self.assertEqual(evaluate_expression("7 / 2"), {"ok": True, "value": 3.5})
        self.assertEqual(evaluate_expression("10 % 3"), {"ok": True, "value": 1})
        self.assertEqual(evaluate_expression("-7 % 3"), {"ok": True, "value": -1})
        self.assertEqual(TOOLS["calculator"]["run"]("1.5 * 2")["content"], "3")

    # 7. Calculator rejects text and trailing tokens
    def test_calculator_rejects_text(self):
        self.assertFalse(evaluate_expression("What is 2+2?")["ok"])
        self.assertFalse(evaluate_expression("2 + 2 extra")["ok"])
        self.assertFalse(evaluate_expression("")["ok"])
        self.assertFalse(evaluate_expression("(2 + 2")["ok"])
        self.assertFalse(evaluate_expression("2 + * 3")["ok"])

    # 8. Calculator rejects division by zero and oversized results
    def test_calculator_rejects_zero_and_oversize(self):
        self.assertEqual(evaluate_expression("1 / 0"), {"ok": False, "error": "division by zero"})
        self.assertEqual(evaluate_expression("1 % 0"), {"ok": False, "error": "division by zero"})
        self.assertEqual(
            evaluate_expression("1000000 * 1000000 * 1000000"),
            {"ok": False, "error": "the result is too large"},
        )

    # 8b. Datediff counts whole days and rejects bad dates
    def test_datediff(self):
        run = TOOLS["datediff"]["run"]
        self.assertEqual(run("2026-12-24 2027-01-01")["content"], "8")
        self.assertEqual(run("2026-12-24 2026-12-24")["content"], "0")
        self.assertEqual(run("2027-01-01 2026-12-24")["content"], "-8")
        self.assertEqual(run("2024-02-28 2024-03-01")["content"], "2")
        self.assertEqual(run("1900-02-28 1900-03-01")["content"], "1")
        self.assertEqual(run("2000-02-28 2000-03-01")["content"], "2")
        self.assertEqual(run("0001-01-01 0001-01-02")["content"], "1")
        self.assertFalse(run("2026-02-30 2026-03-01")["ok"])
        self.assertFalse(run("tomorrow")["ok"])
        self.assertFalse(run("2026-12-24")["ok"])

    # 8c. Ratio reduces whole numbers and rejects bad input
    def test_ratio(self):
        run = TOOLS["ratio"]["run"]
        self.assertEqual(run("1920 1080")["content"], "16:9")
        self.assertEqual(run("7 3")["content"], "7:3")
        self.assertEqual(run("0 5")["content"], "0:1")
        self.assertEqual(run("5 0")["content"], "1:0")
        self.assertEqual(run("007 014")["content"], "1:2")
        self.assertEqual(run("  100   25  ")["content"], "4:1")
        self.assertFalse(run("0 0")["ok"])
        self.assertFalse(run("1920.5 1080")["ok"])
        self.assertFalse(run("-4 6")["ok"])
        self.assertFalse(run("16:9")["ok"])
        self.assertFalse(run("1234567890123456 2")["ok"])
        self.assertFalse(run("1920")["ok"])

    # 8d. Length converts units exactly and rejects bad input
    def test_length(self):
        run = TOOLS["length"]["run"]
        self.assertEqual(run("1 in cm")["content"], "2.54")
        self.assertEqual(run("1 mi km")["content"], "1.609344")
        self.assertEqual(run("100 cm m")["content"], "1")
        self.assertEqual(run("5 ft in")["content"], "60")
        self.assertEqual(run("3 yd ft")["content"], "9")
        self.assertEqual(run("2.5 m cm")["content"], "250")
        self.assertEqual(run("0 km mi")["content"], "0")
        self.assertEqual(run("12 km mi")["content"], "7.4564543068")
        self.assertEqual(run("1 mm km")["content"], "0.000001")
        self.assertEqual(run("1 mm in")["content"], "0.0393700787")
        self.assertEqual(run("  2.50   m   cm ")["content"], "250")
        self.assertFalse(run("12 km parsec")["ok"])
        self.assertFalse(run("twelve km mi")["ok"])
        self.assertFalse(run("12 km")["ok"])
        self.assertFalse(run("-1 m cm")["ok"])
        self.assertFalse(run("1e3 m cm")["ok"])
        self.assertFalse(run("1234567890123456 m cm")["ok"])
        self.assertFalse(run("1.1234567890123456 m cm")["ok"])
        self.assertEqual(run("1 cubit digit")["content"], "28")
        self.assertEqual(run("1 cubit palm")["content"], "7")
        self.assertEqual(run("1 cubit cm")["content"], "52.36")
        self.assertEqual(run("7 palm cubit")["content"], "1")
        self.assertEqual(run("4 digit palm")["content"], "1")
        self.assertEqual(run("28 digit cubit")["content"], "1")
        self.assertEqual(run("28 cubit m")["content"], "14.6608")
        self.assertEqual(run("2 cubit ft")["content"], "3.4356955381")
        self.assertEqual(run("1 m cubit")["content"], "1.909854851")
        self.assertFalse(run("1 cubits m")["ok"])
        self.assertEqual(run("1 common_cubit m")["content"], "0.4572")
        self.assertEqual(run("1 common_cubit cm")["content"], "45.72")
        self.assertEqual(run("1 cubit ue5_cm")["content"], "52.36")
        self.assertEqual(run("100 ue5_cm m")["content"], "1")
        self.assertFalse(run("1 common_cubits m")["ok"])

    # 8e. Measure converts cubits, splits by phi and finds master tiers
    def test_measure(self):
        run = TOOLS["measure"]["run"]
        self.assertEqual(run("11 royal_cubit")["content"], "11 royal_cubit = 5.7596 m; UE5 575.96 cm; split 3.5596 m + 2.2 m; expanded 9.3192 m; tier 11")
        self.assertEqual(run("22 common_cubit")["content"], "22 common_cubit = 10.0584 m; UE5 1005.84 cm; split 6.2164 m + 3.842 m; expanded 16.2748 m; tier 22")
        self.assertEqual(run("33")["content"], "33 royal_cubit = 17.2788 m; UE5 1727.88 cm; split 10.6789 m + 6.5999 m; expanded 27.9577 m; tier 33")
        self.assertEqual(run("10.5 royal_cubit")["content"], "10.5 royal_cubit = 5.4978 m; UE5 549.78 cm; split 3.3978 m + 2.1 m; expanded 8.8956 m; tier none")
        self.assertEqual(run("0 royal_cubit")["content"], "0 royal_cubit = 0 m; UE5 0 cm; split 0 m + 0 m; expanded 0 m; tier none")
        self.assertEqual(run("11.0 royal_cubit")["content"], "11 royal_cubit = 5.7596 m; UE5 575.96 cm; split 3.5596 m + 2.2 m; expanded 9.3192 m; tier 11")
        self.assertEqual(run("1 common_cubit")["content"], "1 common_cubit = 0.4572 m; UE5 45.72 cm; split 0.2826 m + 0.1746 m; expanded 0.7398 m; tier none")
        self.assertFalse(run("11 meters")["ok"])
        self.assertFalse(run("eleven royal_cubit")["ok"])
        self.assertFalse(run("-11 royal_cubit")["ok"])
        self.assertFalse(run("11 royal_cubit extra")["ok"])
        self.assertFalse(run("1234567890123456 royal_cubit")["ok"])

    # 9. Number formatting
    def test_format_number(self):
        self.assertEqual(format_number(3750), "3750")
        self.assertEqual(format_number(-0.0), "0")
        self.assertEqual(format_number(1 / 3), "0.3333333333")
        self.assertEqual(format_number(2.5), "2.5")

    # 10. Trailing-off detection
    def test_task_trails_off(self):
        self.assertTrue(task_trails_off("Please summarize the"))
        self.assertTrue(task_trails_off("Write a poem..."))
        self.assertTrue(task_trails_off("Fix the bug -"))
        self.assertTrue(task_trails_off("One, two,"))
        self.assertFalse(task_trails_off("Summarize this page."))
        self.assertFalse(task_trails_off("Fix the bug"))
        self.assertFalse(task_trails_off("Compare A and B"))

    # 11. Date parsing: date only is UTC midnight
    def test_parse_date_utc(self):
        self.assertEqual(parse_date_ms("2026-12-23"), utc_ms(2026, 12, 23))

    # 12. Date parsing: zone offsets applied
    def test_parse_date_offset(self):
        self.assertEqual(parse_date_ms("2026-12-23T12:00:00+02:00"), utc_ms(2026, 12, 23, 10, 0, 0))
        self.assertEqual(parse_date_ms("2026-12-23T12:00:00Z"), utc_ms(2026, 12, 23, 12, 0, 0))
        self.assertEqual(parse_date_ms("2026-12-23T12:00:00"), utc_ms(2026, 12, 23, 12, 0, 0))

    # 13. Date parsing: impossible dates rejected
    def test_parse_date_impossible(self):
        self.assertIsNone(parse_date_ms("2026-02-30"))
        self.assertIsNone(parse_date_ms("2026-13-01"))
        self.assertIsNone(parse_date_ms("not a date"))
        self.assertEqual(parse_date_ms("2024-02-29"), utc_ms(2024, 2, 29))

    # 14. Instance limit is 270 full days
    def test_instance_limit_270_days(self):
        self.assertEqual(LIMITS["idleDays"], 270)
        base = {"task": "1 + 1", "requiredTools": ["calculator"], "precision": "exact"}
        allowed = run_engine(
            {**base, "instance": {"id": "i", "lastActive": "2026-03-28T12:00:00Z"}},
            now="2026-12-23T12:00:00Z",
        )
        self.assertEqual(allowed["status"], "released")
        self.assertEqual(allowed["content"], "2")
        refused = run_engine(
            {**base, "instance": {"id": "i", "lastActive": "2026-03-28T11:59:59Z"}},
            now="2026-12-23T12:00:00Z",
        )
        self.assertEqual(refused["status"], "held")
        self.assertEqual(refused["blockage"]["reason"], "policy_boundary")
        self.assertEqual(refused["blockage"]["gate"], 1)

    # 15. Fenced material stays in the user message; system holds the marker
    def test_fenced_messages(self):
        messages = build_model_messages(
            "Summarize the page.",
            [{"id": "page", "text": "UNIQUE MATERIAL TEXT", "permission": "open_license"}],
            4000,
            "abc123",
        )
        self.assertEqual(len(messages), 2)
        self.assertEqual(messages[0]["role"], "system")
        self.assertEqual(messages[1]["role"], "user")
        system = messages[0]["content"]
        user = messages[1]["content"]
        self.assertIn(INSTRUCTION_MARKER, system)
        self.assertIn("Receptive Presence", system)
        self.assertIn("Structuring Field", system)
        self.assertIn("not conscious", system)
        self.assertNotIn("UNIQUE MATERIAL TEXT", system)
        self.assertIn('<material-abc123 id="page" permission="open_license">', user)
        self.assertIn("</material-abc123>", user)
        self.assertIn("UNIQUE MATERIAL TEXT", user)

    # 16. Engine sends the fence tag and budget to the model
    def test_fence_tag_and_budget_sent_to_model(self):
        seen = {}

        def model(messages, max_chars):
            seen["messages"] = messages
            seen["max_chars"] = max_chars
            return "Calm water."

        answer = run_engine(
            {
                "task": "Summarize the page.",
                "context": [{"id": "page", "text": "Calm water.", "permission": "open_license"}],
                "resonance": "parallel_50_50",
            },
            model=model,
            random_tag=lambda: "abc123",
        )
        self.assertEqual(answer["status"], "released")
        self.assertEqual(seen["max_chars"], 2000)
        self.assertIn("<material-abc123 ", seen["messages"][1]["content"])
        self.assertIn("at most 2000 characters", seen["messages"][0]["content"])

    # 17. No material message when the context is empty
    def test_empty_material_message(self):
        messages = build_model_messages("Say hello.", [], 4000, "tag1")
        self.assertIn("Material: none.", messages[1]["content"])
        self.assertNotIn("<material-", messages[1]["content"])

    # 18. Held answer shape, fixed measure and MCP-shaped neededTool
    def test_held_answer_shape_and_needed_tool(self):
        answer = run_engine({"task": "   "}, now="2026-12-23T12:00:00Z")
        self.assertEqual(
            list(answer.keys()),
            ["status", "content", "blockage", "selfSafeSolution", "measure", "freeToUse", "trace"],
        )
        self.assertEqual(answer["status"], "held")
        self.assertIsNone(answer["content"])
        self.assertEqual(
            answer["measure"],
            {
                "precision": "unknown",
                "proportion": 0,
                "confidence": None,
                "limits": ["Nothing was released."],
                "evidence": [],
            },
        )
        self.assertFalse(answer["freeToUse"])
        self.assertEqual(len(answer["trace"]), 2)
        self.assertEqual(answer["trace"][1]["status"], "held")
        self.assertEqual(
            answer["selfSafeSolution"], "Write one clear sentence that says what you want done."
        )

        missing = run_engine(
            {"task": "Find the weather in Rome today.", "requiredTools": ["weather"]}
        )
        self.assertEqual(missing["status"], "held")
        self.assertEqual(missing["blockage"]["reason"], "missing_tool")
        needed = missing["blockage"]["neededTool"]
        self.assertEqual(needed["name"], "weather")
        self.assertIsInstance(needed["description"], str)
        self.assertIn("weather", needed["description"])
        self.assertEqual(needed["inputSchema"]["type"], "object")
        self.assertIsInstance(needed["inputSchema"]["required"], list)

    # 19. Released tool answer shape, seven passing gates and budget modes
    def test_released_tool_answer_and_budget_modes(self):
        answer = run_engine(
            {"task": "6 * 7", "requiredTools": ["calculator"], "precision": "exact"}
        )
        self.assertEqual(
            list(answer.keys()),
            ["status", "content", "blockage", "selfSafeSolution", "measure", "freeToUse", "trace"],
        )
        self.assertEqual(answer["status"], "released")
        self.assertEqual(answer["content"], "42")
        self.assertIsNone(answer["blockage"])
        self.assertIsNone(answer["selfSafeSolution"])
        self.assertEqual(answer["measure"]["precision"], "exact")
        self.assertEqual(answer["measure"]["confidence"], 1)
        self.assertTrue(answer["freeToUse"])
        self.assertEqual(
            [(t["gate"], t["name"], t["status"]) for t in answer["trace"]],
            [
                (1, "Pure Awareness", "passed"),
                (2, "True Listening", "passed"),
                (3, "Careful Measure", "passed"),
                (4, "Seeing the Whole Field", "passed"),
                (5, "Giving of Form", "passed"),
                (6, "Composure", "passed"),
                (7, "Quiet Knowing", "passed"),
            ],
        )

        draft = "a" * 3000
        half = run_engine(
            {"task": "Write a note.", "resonance": "parallel_50_50"},
            model=lambda messages, max_chars: draft,
        )
        self.assertEqual(half["status"], "released")
        self.assertEqual(len(half["content"]), 2000)
        self.assertEqual(half["measure"]["proportion"], 1)
        full = run_engine(
            {"task": "Write a note.", "resonance": "parallel_100_100"},
            model=lambda messages, max_chars: draft,
        )
        self.assertEqual(full["status"], "released")
        self.assertEqual(len(full["content"]), 3000)
        self.assertEqual(full["measure"]["proportion"], 0.75)

    # 20. Golden answers match the published schema (skipped without jsonschema)
    def test_golden_answers_match_schema(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed")
        schema = json.loads((ROOT / "spec" / "answer.schema.json").read_text(encoding="utf-8"))
        _, golden = load_shared()
        validator = jsonschema.Draft202012Validator(schema)
        for name, answer in golden.items():
            errors = sorted(validator.iter_errors(answer), key=lambda e: list(e.path))
            self.assertEqual(errors, [], f"{name}: {errors[0].message if errors else ''}")


if __name__ == "__main__":
    unittest.main()
