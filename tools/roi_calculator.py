#!/usr/bin/env python3
"""
中国中小企业（15–100 人）AI 增能真账 ROI 计算器（零外部依赖，纯 Python 3 标准库）。

核心口径对齐 01-triage-and-roi.md：
1. 严格区分直接现金支出、内部隐性/机会成本与异常返工损耗；
2. 仅核算人工复核“净增量”工时（省下的碎片闲置时间不虚算成现金利润）；
3. B 类企业采用相对基线净减损（基线损耗 - 上线后损耗），代码级杜绝返工赔付重复扣减；
4. 所有金融金额使用 Decimal 精确计算，拒绝浮点误差；
5. 止损预警提醒：事后叫停只能切断后续工具费用，无法封顶已发生的单笔错单赔付敞口。
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any


TWO_PLACES = Decimal("0.01")


def _to_decimal(value: Any, field_name: str, *, allow_negative: bool = False) -> Decimal:
    try:
        dec = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise ValueError(f"字段 `{field_name}` 必须为合法数字，收到: {value!r}") from exc
    if not dec.is_finite():
        raise ValueError(f"字段 `{field_name}` 不能为 NaN 或无穷大")
    if not allow_negative and dec < Decimal("0"):
        raise ValueError(f"字段 `{field_name}` 不能为负数，收到: {dec}")
    return dec


def _to_non_negative_int(value: Any, field_name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"字段 `{field_name}` 必须为整数，收到: {value!r}")
    if value < 0:
        raise ValueError(f"字段 `{field_name}` 不能为负数，收到: {value}")
    return value


def _money(value: Decimal) -> Decimal:
    return value.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)


def _calc_incremental_review_cost(
    old_minutes_per_order: Decimal,
    new_minutes_per_order: Decimal,
    total_monthly_orders: int,
    staff_hourly_rate: Decimal,
) -> tuple[Decimal, Decimal]:
    """返回 (净增量复核小时数, 净增量复核成本)。先乘后除防精度丢失；省下的碎片时间记为 0。"""
    delta_minutes = new_minutes_per_order - old_minutes_per_order
    if delta_minutes <= Decimal("0") or total_monthly_orders == 0:
        return Decimal("0.00"), Decimal("0.00")
    total_extra_minutes = delta_minutes * Decimal(total_monthly_orders)
    extra_hours = total_extra_minutes / Decimal("60")
    # 关键金融精度：先乘后除，避免 11/60 循环小数截断导致 5.555 误舍为 5.55
    cost = (total_extra_minutes * staff_hourly_rate) / Decimal("60")
    return _money(extra_hours), _money(cost)


@dataclass(frozen=True)
class ROIResult:
    enterprise_type: str
    gross_benefit: str
    cash_cost: str
    incremental_review_hours: str
    incremental_review_cost: str
    expert_rescue_cost: str
    internal_opportunity_cost: str
    rework_loss_deducted: str
    total_cost: str
    net_benefit: str
    cash_only_net: str
    cash_backed_net_without_indirect: str
    stop_loss_triggered: bool
    stop_loss_reasons: list[str]
    risk_note: str


RISK_NOTE = (
    "风险提醒：事后叫停止损阀只能切断后续工具月费投入，"
    "无法自动封顶已发生的单笔错单赔付敞口；单笔高额风险必须靠前置人工复核与转人工红线拦截。"
)


def calculate_type_a(
    *,
    added_qualified_orders: int,
    gross_margin_per_order: Decimal | int | float | str,
    tool_monthly_cost: Decimal | int | float | str,
    external_maintenance_cost: Decimal | int | float | str = 0,
    one_time_incentive_cost: Decimal | int | float | str = 0,
    old_minutes_per_order: Decimal | int | float | str = 0,
    new_minutes_per_order: Decimal | int | float | str = 0,
    total_monthly_orders: int = 0,
    staff_hourly_rate: Decimal | int | float | str = 0,
    expert_rescue_hours: Decimal | int | float | str = 0,
    expert_hourly_rate: Decimal | int | float | str = 0,
    new_rework_and_claims_loss: Decimal | int | float | str = 0,
    min_orders_stop_loss: int = 0,
) -> ROIResult:
    """A 类企业（需求积压/缺带宽）：按实增合格成交毛利扣除分账成本计算月度净收益。"""
    added_orders = _to_non_negative_int(added_qualified_orders, "added_qualified_orders")
    total_orders = _to_non_negative_int(total_monthly_orders, "total_monthly_orders")
    min_orders = _to_non_negative_int(min_orders_stop_loss, "min_orders_stop_loss")

    margin = _to_decimal(gross_margin_per_order, "gross_margin_per_order")
    tool_cost = _to_decimal(tool_monthly_cost, "tool_monthly_cost")
    ext_maint = _to_decimal(external_maintenance_cost, "external_maintenance_cost")
    incentive_cost = _to_decimal(one_time_incentive_cost, "one_time_incentive_cost")
    old_min = _to_decimal(old_minutes_per_order, "old_minutes_per_order")
    new_min = _to_decimal(new_minutes_per_order, "new_minutes_per_order")
    staff_rate = _to_decimal(staff_hourly_rate, "staff_hourly_rate")
    rescue_hrs = _to_decimal(expert_rescue_hours, "expert_rescue_hours")
    expert_rate = _to_decimal(expert_hourly_rate, "expert_hourly_rate")
    rework_loss = _to_decimal(new_rework_and_claims_loss, "new_rework_and_claims_loss")

    inc_hours, inc_review_cost = _calc_incremental_review_cost(
        old_min, new_min, total_orders, staff_rate
    )
    rescue_cost = _money(rescue_hrs * expert_rate)
    cash_cost = _money(tool_cost + ext_maint + incentive_cost)
    internal_cost = _money(inc_review_cost + rescue_cost)
    loss_cost = _money(rework_loss)

    gross_benefit = _money(Decimal(added_orders) * margin)
    total_cost = _money(cash_cost + internal_cost + loss_cost)
    net_benefit = _money(gross_benefit - total_cost)
    cash_only_net = _money(gross_benefit - cash_cost - loss_cost)

    reasons: list[str] = []
    if net_benefit <= Decimal("0"):
        reasons.append(f"综合口径月度净收益非正（{net_benefit} 元）")
    if min_orders > 0 and added_orders < min_orders:
        reasons.append(f"实增合格单数 {added_orders} 低于预设止损下限 {min_orders}")

    return ROIResult(
        enterprise_type="A（需求积压/缺带宽型）",
        gross_benefit=str(gross_benefit),
        cash_cost=str(cash_cost),
        incremental_review_hours=str(inc_hours),
        incremental_review_cost=str(inc_review_cost),
        expert_rescue_cost=str(rescue_cost),
        internal_opportunity_cost=str(internal_cost),
        rework_loss_deducted=str(loss_cost),
        total_cost=str(total_cost),
        net_benefit=str(net_benefit),
        cash_only_net=str(cash_only_net),
        cash_backed_net_without_indirect=str(net_benefit),
        stop_loss_triggered=bool(reasons),
        stop_loss_reasons=reasons,
        risk_note=RISK_NOTE,
    )


def calculate_type_b(
    *,
    baseline_rework_and_claims: Decimal | int | float | str,
    post_rework_and_claims: Decimal | int | float | str,
    onboarding_productivity_gain: Decimal | int | float | str = 0,
    tool_monthly_cost: Decimal | int | float | str,
    external_maintenance_cost: Decimal | int | float | str = 0,
    one_time_incentive_cost: Decimal | int | float | str = 0,
    old_minutes_per_order: Decimal | int | float | str = 0,
    new_minutes_per_order: Decimal | int | float | str = 0,
    total_monthly_orders: int = 0,
    staff_hourly_rate: Decimal | int | float | str = 0,
    expert_rescue_hours: Decimal | int | float | str = 0,
    expert_hourly_rate: Decimal | int | float | str = 0,
) -> ROIResult:
    """
    B 类企业（需求饱和/红海内卷型）：
    采用相对基线净减损（baseline - post），不再重复扣减 post_rework_and_claims；
    且仅现金口径严格剥离未兑现的新人上手间接产出（onboarding_productivity_gain）。
    """
    total_orders = _to_non_negative_int(total_monthly_orders, "total_monthly_orders")

    base_loss = _to_decimal(baseline_rework_and_claims, "baseline_rework_and_claims")
    post_loss = _to_decimal(post_rework_and_claims, "post_rework_and_claims")
    onboarding_gain = _to_decimal(onboarding_productivity_gain, "onboarding_productivity_gain")
    tool_cost = _to_decimal(tool_monthly_cost, "tool_monthly_cost")
    ext_maint = _to_decimal(external_maintenance_cost, "external_maintenance_cost")
    incentive_cost = _to_decimal(one_time_incentive_cost, "one_time_incentive_cost")
    old_min = _to_decimal(old_minutes_per_order, "old_minutes_per_order")
    new_min = _to_decimal(new_minutes_per_order, "new_minutes_per_order")
    staff_rate = _to_decimal(staff_hourly_rate, "staff_hourly_rate")
    rescue_hrs = _to_decimal(expert_rescue_hours, "expert_rescue_hours")
    expert_rate = _to_decimal(expert_hourly_rate, "expert_hourly_rate")

    inc_hours, inc_review_cost = _calc_incremental_review_cost(
        old_min, new_min, total_orders, staff_rate
    )
    rescue_cost = _money(rescue_hrs * expert_rate)
    cash_cost = _money(tool_cost + ext_maint + incentive_cost)
    internal_cost = _money(inc_review_cost + rescue_cost)

    net_loss_reduction = _money(base_loss - post_loss)
    gross_benefit = _money(net_loss_reduction + onboarding_gain)
    # 关键防重复扣减：净减损已含上线后返工赔付，总成本只扣现金支出 + 内部机会成本
    total_cost = _money(cash_cost + internal_cost)
    net_benefit = _money(gross_benefit - total_cost)
    # 关键防虚增现金：仅现金口径严格只算“实降现金返工 - 直接现金支出”，不含未兑现间接产出
    cash_only_net = _money(net_loss_reduction - cash_cost)
    # 剔除间接产出后的纯实打实综合净收益（用于最严格复盘）
    cash_backed_net_without_indirect = _money(net_loss_reduction - total_cost)

    reasons: list[str] = []
    if post_loss > base_loss:
        reasons.append(f"上线后返工赔付（{post_loss} 元）高于基线（{base_loss} 元），质量恶化")
    if cash_only_net <= Decimal("0"):
        reasons.append(f"仅现金口径净收益非正（{cash_only_net} 元，未计入间接产出）")
    if net_benefit <= Decimal("0"):
        reasons.append(f"综合口径月度净收益非正（{net_benefit} 元）")

    return ROIResult(
        enterprise_type="B（需求饱和/红海内卷型｜防重复扣减+现金去水分口径）",
        gross_benefit=str(gross_benefit),
        cash_cost=str(cash_cost),
        incremental_review_hours=str(inc_hours),
        incremental_review_cost=str(inc_review_cost),
        expert_rescue_cost=str(rescue_cost),
        internal_opportunity_cost=str(internal_cost),
        rework_loss_deducted="0.00（已并入相对基线净减损差额，避免重复扣减）",
        total_cost=str(total_cost),
        net_benefit=str(net_benefit),
        cash_only_net=str(cash_only_net),
        cash_backed_net_without_indirect=str(cash_backed_net_without_indirect),
        stop_loss_triggered=bool(reasons),
        stop_loss_reasons=reasons,
        risk_note=RISK_NOTE,
    )


def format_report(result: ROIResult) -> str:
    status = "🔴 触发叫停/复盘止损阀" if result.stop_loss_triggered else "🟢 净收益为正（可保留观察）"
    benefit_label = (
        "1. 综合毛收益（含估算间接产出）"
        if result.enterprise_type.startswith("B")
        else "1. 真实兑现毛利（毛口径）"
    )
    lines = [
        "=== 中小企业 AI 增能真账 ROI 试算结果 ===",
        f"企业分诊类型：{result.enterprise_type}",
        f"核验状态：{status}",
        "-" * 42,
        f"{benefit_label}：{result.gross_benefit} 元",
        f"2. 直接现金支出（工具+外维+可选激励）：{result.cash_cost} 元",
        f"3. 内部机会成本合计：{result.internal_opportunity_cost} 元"
        f"（复核净增量 {result.incremental_review_hours}h = {result.incremental_review_cost} 元；"
        f"骨干救场 = {result.expert_rescue_cost} 元）",
        f"4. 单独扣减的新增返工损耗：{result.rework_loss_deducted}"
        + (" 元" if "（" not in result.rework_loss_deducted else ""),
        f"5. 综合口径总成本：{result.total_cost} 元",
        "-" * 42,
        f"▶ 综合口径月度净收益：{result.net_benefit} 元",
        f"▶ 剔除未兑现间接产出后的综合净收益：{result.cash_backed_net_without_indirect} 元",
        f"▶ 仅现金口径净收益（不含间接产出与内部工时折算）：{result.cash_only_net} 元",
    ]
    if result.stop_loss_reasons:
        lines.append("触发止损原因：")
        for r in result.stop_loss_reasons:
            lines.append(f"  - {r}")
    lines.append(result.risk_note)
    return "\n".join(lines)


def _run_demo(demo: str) -> ROIResult:
    if demo == "a":
        # 对应 01-triage-and-roi.md 内置虚构算例
        return calculate_type_a(
            added_qualified_orders=6,
            gross_margin_per_order=1800,
            tool_monthly_cost=800,
            external_maintenance_cost=0,
            old_minutes_per_order=12,
            new_minutes_per_order=3,
            total_monthly_orders=880,
            staff_hourly_rate=50,
            expert_rescue_hours=10,
            expert_hourly_rate=100,
            new_rework_and_claims_loss=600,
            min_orders_stop_loss=2,
        )
    if demo == "b":
        # B 类虚构算例：月返工赔付从 6,500 降至 2,100，新人提前上手产出 1,200
        return calculate_type_b(
            baseline_rework_and_claims=6500,
            post_rework_and_claims=2100,
            onboarding_productivity_gain=1200,
            tool_monthly_cost=800,
            external_maintenance_cost=200,
            old_minutes_per_order=10,
            new_minutes_per_order=10,
            total_monthly_orders=300,
            staff_hourly_rate=50,
            expert_rescue_hours=8,
            expert_hourly_rate=100,
        )
    raise ValueError(f"未知 demo 类型: {demo}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="中国中小企业 AI 增能真账 ROI 计算器（支持 A/B 两类分账与防重复扣减）"
    )
    mode_group = parser.add_mutually_exclusive_group(required=True)
    mode_group.add_argument("--demo", choices=["a", "b"], help="运行内置虚构算例（a 或 b）")
    mode_group.add_argument("--type", choices=["a", "b"], help="自定义试算企业类型（a 或 b）")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出")

    # 通用成本参数（默认 None，以便检测与 --demo 冲突的冗余参数）
    parser.add_argument("--tool-cost", default=None, help="模型与轻工具月费（元）")
    parser.add_argument("--ext-maint", default=None, help="外部维护费（元）")
    parser.add_argument("--incentive-cost", default=None, help="可选一次性小额奖励/红包支出（元，默认 0）")
    parser.add_argument("--old-min", default=None, help="旧流程单均人工耗时（分钟）")
    parser.add_argument("--new-min", default=None, help="新流程单均人工复核耗时（分钟）")
    parser.add_argument("--total-orders", type=int, default=None, help="月度处理总单数")
    parser.add_argument("--staff-rate", default=None, help="普通员工小时折算成本（元/时）")
    parser.add_argument("--rescue-hours", default=None, help="骨干抽查与救场小时数")
    parser.add_argument("--expert-rate", default=None, help="骨干小时折算成本（元/时）")

    # A 类参数
    parser.add_argument("--added-orders", type=int, default=None, help="[A类] 实增合格成交单数")
    parser.add_argument("--margin", default=None, help="[A类] 单均实收毛利（元）")
    parser.add_argument("--rework-loss", default=None, help="[A类] 上线后新增返工与赔付（元）")
    parser.add_argument("--min-orders", type=int, default=None, help="[A类] Day 0 预设止损单数下限")

    # B 类参数
    parser.add_argument("--base-loss", default=None, help="[B类] 上线前基线月度返工与赔付（元）")
    parser.add_argument("--post-loss", default=None, help="[B类] 上线后实际月度返工与赔付（元）")
    parser.add_argument("--onboarding-gain", default=None, help="[B类] 新人提前上手估算间接产出（元，不计入现金口径）")

    args = parser.parse_args(argv)

    custom_fields = [
        "tool_cost", "ext_maint", "incentive_cost", "old_min", "new_min", "total_orders",
        "staff_rate", "rescue_hours", "expert_rate", "added_orders", "margin",
        "rework_loss", "min_orders", "base_loss", "post_loss", "onboarding_gain",
    ]
    if args.demo:
        extra = [f for f in custom_fields if getattr(args, f) is not None]
        if extra:
            print(
                f"参数冲突：--demo 模式不允许同时传入自定义数值参数: {', '.join(extra)}",
                file=sys.stderr,
            )
            return 2

    try:
        if args.demo:
            result = _run_demo(args.demo)
        elif args.type == "a":
            b_only = [f for f in ("base_loss", "post_loss", "onboarding_gain") if getattr(args, f) is not None]
            if b_only:
                raise ValueError(f"A 类模式不支持 B 类专属参数: {', '.join(b_only)}")
            if args.added_orders is None or args.margin is None:
                raise ValueError("A 类模式必须显式传入 --added-orders 和 --margin（即使为 0 也须明确填写）")
            result = calculate_type_a(
                added_qualified_orders=args.added_orders,
                gross_margin_per_order=args.margin,
                tool_monthly_cost="0" if args.tool_cost is None else args.tool_cost,
                external_maintenance_cost="0" if args.ext_maint is None else args.ext_maint,
                one_time_incentive_cost="0" if args.incentive_cost is None else args.incentive_cost,
                old_minutes_per_order="0" if args.old_min is None else args.old_min,
                new_minutes_per_order="0" if args.new_min is None else args.new_min,
                total_monthly_orders=0 if args.total_orders is None else args.total_orders,
                staff_hourly_rate="0" if args.staff_rate is None else args.staff_rate,
                expert_rescue_hours="0" if args.rescue_hours is None else args.rescue_hours,
                expert_hourly_rate="0" if args.expert_rate is None else args.expert_rate,
                new_rework_and_claims_loss="0" if args.rework_loss is None else args.rework_loss,
                min_orders_stop_loss=0 if args.min_orders is None else args.min_orders,
            )
        else:
            a_only = [f for f in ("added_orders", "margin", "rework_loss", "min_orders") if getattr(args, f) is not None]
            if a_only:
                raise ValueError(f"B 类模式不支持 A 类专属参数: {', '.join(a_only)}")
            if args.base_loss is None or args.post_loss is None:
                raise ValueError(
                    "B 类模式必须显式同时传入 --base-loss 和 --post-loss"
                    "（即使上线后返工为 0 也须明确填 0，防止漏填误判零返工）"
                )
            result = calculate_type_b(
                baseline_rework_and_claims=args.base_loss,
                post_rework_and_claims=args.post_loss,
                onboarding_productivity_gain="0" if args.onboarding_gain is None else args.onboarding_gain,
                tool_monthly_cost="0" if args.tool_cost is None else args.tool_cost,
                external_maintenance_cost="0" if args.ext_maint is None else args.ext_maint,
                one_time_incentive_cost="0" if args.incentive_cost is None else args.incentive_cost,
                old_minutes_per_order="0" if args.old_min is None else args.old_min,
                new_minutes_per_order="0" if args.new_min is None else args.new_min,
                total_monthly_orders=0 if args.total_orders is None else args.total_orders,
                staff_hourly_rate="0" if args.staff_rate is None else args.staff_rate,
                expert_rescue_hours="0" if args.rescue_hours is None else args.rescue_hours,
                expert_hourly_rate="0" if args.expert_rate is None else args.expert_rate,
            )
    except ValueError as err:
        print(f"参数校验失败：{err}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
    else:
        print(format_report(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
