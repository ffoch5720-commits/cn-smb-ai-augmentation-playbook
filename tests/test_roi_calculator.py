#!/usr/bin/env python3
"""单元测试：覆盖 A/B 类真账计算、复核增量工时、防重复扣减、负收益止损、非法输入与 CLI。"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.roi_calculator import calculate_type_a, calculate_type_b  # noqa: E402


class TestROICalculator(unittest.TestCase):
    def test_type_a_doc_example_exact_match(self) -> None:
        """精确对齐 01-triage-and-roi.md 内置 A 类虚构算例：10,800 - 2,400 = 8,400。"""
        res = calculate_type_a(
            added_qualified_orders=6,
            gross_margin_per_order=1800,
            tool_monthly_cost=800,
            old_minutes_per_order=12,
            new_minutes_per_order=3,
            total_monthly_orders=880,
            staff_hourly_rate=50,
            expert_rescue_hours=10,
            expert_hourly_rate=100,
            new_rework_and_claims_loss=600,
            min_orders_stop_loss=2,
        )
        self.assertEqual(res.gross_benefit, "10800.00")
        self.assertEqual(res.cash_cost, "800.00")
        self.assertEqual(res.incremental_review_cost, "0.00")
        self.assertEqual(res.internal_opportunity_cost, "1000.00")
        self.assertEqual(res.rework_loss_deducted, "600.00")
        self.assertEqual(res.total_cost, "2400.00")
        self.assertEqual(res.net_benefit, "8400.00")
        self.assertEqual(res.cash_only_net, "9400.00")
        self.assertFalse(res.stop_loss_triggered)

    def test_type_a_positive_incremental_review_time_and_negative_roi(self) -> None:
        """当 AI 输出质量差导致复核耗时反而比旧流程更长时，必须折算进内部机会成本并触发止损。"""
        # 每单多花 6 分钟 * 100 单 = 10 小时 * 60 元 = 600 元增量复核成本
        res = calculate_type_a(
            added_qualified_orders=1,
            gross_margin_per_order=1000,
            tool_monthly_cost=800,
            old_minutes_per_order=4,
            new_minutes_per_order=10,
            total_monthly_orders=100,
            staff_hourly_rate=60,
            expert_rescue_hours=2,
            expert_hourly_rate=100,
            new_rework_and_claims_loss=300,
            min_orders_stop_loss=2,
        )
        self.assertEqual(res.incremental_review_hours, "10.00")
        self.assertEqual(res.incremental_review_cost, "600.00")
        self.assertEqual(res.internal_opportunity_cost, "800.00")
        self.assertEqual(res.total_cost, "1900.00")
        self.assertEqual(res.net_benefit, "-900.00")
        self.assertTrue(res.stop_loss_triggered)
        self.assertEqual(len(res.stop_loss_reasons), 2)

    def test_type_b_no_double_counting_and_cash_excludes_indirect(self) -> None:
        """B 类防重复扣减，且仅现金口径严格剔除未兑现的新人上手间接产出。"""
        # 基线 6500 -> 上线后 2100 => 实降现金损耗 4400；新人估算间接产出 1200（不进现金口径）
        # 现金支出 800+200=1000；内部机会成本 8*100=800；总成本 1800
        res = calculate_type_b(
            baseline_rework_and_claims=6500,
            post_rework_and_claims=2100,
            onboarding_productivity_gain=1200,
            tool_monthly_cost=800,
            external_maintenance_cost=200,
            expert_rescue_hours=8,
            expert_hourly_rate=100,
        )
        self.assertEqual(res.gross_benefit, "5600.00")
        self.assertEqual(res.total_cost, "1800.00")
        self.assertEqual(res.net_benefit, "3800.00")
        self.assertEqual(res.cash_only_net, "3400.00")
        self.assertEqual(res.cash_backed_net_without_indirect, "2600.00")
        self.assertFalse(res.stop_loss_triggered)

    def test_type_b_unmonetized_gain_cannot_mask_negative_cash(self) -> None:
        """回归测试：若实降现金损耗不足以覆盖工具现金支出，即便新人估算产出很高也必须触发现金止损。"""
        res = calculate_type_b(
            baseline_rework_and_claims=1500,
            post_rework_and_claims=1000,
            onboarding_productivity_gain=3000,
            tool_monthly_cost=800,
            one_time_incentive_cost=200,
        )
        self.assertEqual(res.cash_cost, "1000.00")
        self.assertEqual(res.cash_only_net, "-500.00")
        self.assertEqual(res.net_benefit, "2500.00")
        self.assertTrue(res.stop_loss_triggered)
        self.assertTrue(any("仅现金口径" in r for r in res.stop_loss_reasons))

    def test_type_b_quality_deterioration_triggers_stop_loss(self) -> None:
        """B 类若上线后返工反而高于基线，即便新人有产出也必须触发止损预警。"""
        res = calculate_type_b(
            baseline_rework_and_claims=2000,
            post_rework_and_claims=3500,
            onboarding_productivity_gain=3000,
            tool_monthly_cost=500,
        )
        self.assertEqual(res.gross_benefit, "1500.00")
        self.assertEqual(res.net_benefit, "1000.00")
        self.assertTrue(res.stop_loss_triggered)
        self.assertTrue(any("高于基线" in r for r in res.stop_loss_reasons))

    def test_invalid_inputs_rejected(self) -> None:
        with self.assertRaises(ValueError):
            calculate_type_a(
                added_qualified_orders=-1,
                gross_margin_per_order=1000,
                tool_monthly_cost=500,
            )
        with self.assertRaises(ValueError):
            calculate_type_b(
                baseline_rework_and_claims=1000,
                post_rework_and_claims="-10",
                tool_monthly_cost=500,
            )
        with self.assertRaises(ValueError):
            calculate_type_a(
                added_qualified_orders=True,  # type: ignore[arg-type]
                gross_margin_per_order=1000,
                tool_monthly_cost=500,
            )

    def test_precision_multiply_before_divide_stop_loss(self) -> None:
        """回归测试：11 分钟 × 30.30 元/时 = 精确 5.555 -> 5.56 元；毛利 5.56 时净收益 0.00 必须触发止损。"""
        res = calculate_type_a(
            added_qualified_orders=1,
            gross_margin_per_order="5.56",
            tool_monthly_cost=0,
            old_minutes_per_order=0,
            new_minutes_per_order=11,
            total_monthly_orders=1,
            staff_hourly_rate="30.30",
        )
        self.assertEqual(res.incremental_review_cost, "5.56")
        self.assertEqual(res.net_benefit, "0.00")
        self.assertTrue(res.stop_loss_triggered)

    def test_cli_demo_json(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "roi_calculator.py"), "--demo", "a", "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertEqual(data["net_benefit"], "8400.00")
        self.assertFalse(data["stop_loss_triggered"])

    def test_cli_rejects_conflicting_flags(self) -> None:
        """回归测试：--demo 与 --type 或自定义参数混用必须非零退出，绝不静默忽略。"""
        p1 = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "roi_calculator.py"), "--demo", "a", "--type", "b"],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(p1.returncode, 0)
        p2 = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "roi_calculator.py"), "--demo", "a", "--post-loss", "-1"],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(p2.returncode, 0)
        p3 = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "roi_calculator.py"), "--type", "a", "--post-loss", "100"],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(p3.returncode, 0)

    def test_cli_requires_explicit_core_fields(self) -> None:
        """回归测试：B 类漏传 --post-loss 不得默认 0 误报盈利；A 类漏传核心参数亦须报错退出。"""
        pb = subprocess.run(
            [
                sys.executable,
                str(ROOT / "tools" / "roi_calculator.py"),
                "--type",
                "b",
                "--base-loss",
                "1500",
                "--tool-cost",
                "1000",
            ],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(pb.returncode, 0)
        pa = subprocess.run(
            [
                sys.executable,
                str(ROOT / "tools" / "roi_calculator.py"),
                "--type",
                "a",
                "--added-orders",
                "3",
                "--tool-cost",
                "500",
            ],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(pa.returncode, 0)


if __name__ == "__main__":
    unittest.main()
