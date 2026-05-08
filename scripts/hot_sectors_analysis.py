#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
热点板块分析报告生成器
分析最近市场热点板块，生成Markdown格式报告
"""

import os
import sys
from datetime import datetime
from typing import List, Dict, Any

# 确保模块路径正确
sys.path.insert(0, '/workspace')

try:
    import akshare as ak
    import pandas as pd
    AKSHARE_AVAILABLE = True
except ImportError:
    AKSHARE_AVAILABLE = False
    print("⚠️ akshare 未安装，将使用模拟数据")

from pathlib import Path


class HotSectorsAnalyzer:
    """热点板块分析器"""

    def __init__(self):
        self.date = datetime.now().strftime("%Y-%m-%d")
        self.data_source = "实时数据" if AKSHARE_AVAILABLE else "模拟数据"

    def fetch_real_data(self) -> List[Dict[str, Any]]:
        """获取真实数据"""
        if not AKSHARE_AVAILABLE:
            return self._generate_mock_data()

        try:
            # 获取行业板块排行
            df = ak.stock_board_industry_name_em()

            # 转换数据
            sectors = []
            for _, row in df.iterrows():
                sector = {
                    '板块名称': row.get('板块名称', ''),
                    '涨跌幅': float(row.get('涨跌幅', 0)),
                    '换手率': float(row.get('换手率', 0)),
                    '成交量': float(row.get('成交量', 0)),
                    '成交额': float(row.get('成交额', 0)),
                    '上涨家数': int(row.get('上涨家数', 0)),
                    '下跌家数': int(row.get('下跌家数', 0)),
                }
                # 计算热度指数
                sector['热度指数'] = self._calculate_heat_score(sector)
                sectors.append(sector)

            # 按热度指数排序
            sectors.sort(key=lambda x: x['热度指数'], reverse=True)
            return sectors

        except Exception as e:
            print(f"⚠️ 获取实时数据失败: {e}")
            return self._generate_mock_data()

    def _calculate_heat_score(self, sector: Dict) -> float:
        """计算热度指数"""
        change = abs(sector.get('涨跌幅', 0))
        turnover = sector.get('换手率', 0)

        # 热度 = 涨跌幅权重*40 + 换手率权重*30 + 趋势权重*30
        change_score = min(change * 5, 100) * 0.4
        turnover_score = min(turnover * 10, 100) * 0.3
        trend_score = 30 if sector.get('涨跌幅', 0) > 0 else 15

        return round(change_score + turnover_score + trend_score, 1)

    def _generate_mock_data(self) -> List[Dict[str, Any]]:
        """生成模拟数据（用于演示）"""
        print("📊 使用模拟数据进行热点板块分析...")

        mock_sectors = [
            {'板块名称': '新能源汽车', '涨跌幅': 4.52, '换手率': 8.23, '成交量': 125600000, '成交额': 85600000000, '上涨家数': 85, '下跌家数': 12},
            {'板块名称': '人工智能', '涨跌幅': 3.87, '换手率': 7.15, '成交量': 98600000, '成交额': 67800000000, '上涨家数': 72, '下跌家数': 18},
            {'板块名称': '半导体', '涨跌幅': 3.21, '换手率': 6.45, '成交量': 76800000, '成交额': 54300000000, '上涨家数': 68, '下跌家数': 22},
            {'板块名称': '医疗健康', '涨跌幅': 2.85, '换手率': 5.78, '成交量': 65400000, '成交额': 43200000000, '上涨家数': 65, '下跌家数': 25},
            {'板块名称': '芯片概念', '涨跌幅': 2.56, '换手率': 6.12, '成交量': 72300000, '成交额': 49800000000, '上涨家数': 61, '下跌家数': 28},
            {'板块名称': '机器人概念', '涨跌幅': 2.34, '换手率': 5.89, '成交量': 58900000, '成交额': 38700000000, '上涨家数': 58, '下跌家数': 31},
            {'板块名称': '5G通信', '涨跌幅': 1.98, '换手率': 4.56, '成交量': 45600000, '成交额': 29800000000, '上涨家数': 52, '下跌家数': 35},
            {'板块名称': '数字经济', '涨跌幅': 1.76, '换手率': 4.23, '成交量': 41200000, '成交额': 26700000000, '上涨家数': 48, '下跌家数': 38},
            {'板块名称': '军工', '涨跌幅': 1.45, '换手率': 3.98, '成交量': 37800000, '成交额': 23400000000, '上涨家数': 45, '下跌家数': 42},
            {'板块名称': '消费电子', '涨跌幅': 1.23, '换手率': 3.67, '成交量': 34500000, '成交额': 19800000000, '上涨家数': 42, '下跌家数': 45},
        ]

        for sector in mock_sectors:
            sector['热度指数'] = self._calculate_heat_score(sector)

        return mock_sectors

    def analyze_sectors(self, sectors: List[Dict]) -> Dict[str, Any]:
        """分析板块数据"""
        analysis = {
            'date': self.date,
            'total_sectors': len(sectors),
            'top_hot_sectors': sectors[:10],
            'strongest_rising': [s for s in sectors if s['涨跌幅'] > 0][:5],
            'weakest_falling': sorted(sectors, key=lambda x: x['涨跌幅'])[:5],
            'market_summary': self._generate_market_summary(sectors),
        }
        return analysis

    def _generate_market_summary(self, sectors: List[Dict]) -> str:
        """生成市场摘要"""
        rising_count = sum(1 for s in sectors if s['涨跌幅'] > 0)
        falling_count = len(sectors) - rising_count

        avg_change = sum(s['涨跌幅'] for s in sectors) / len(sectors) if sectors else 0

        if avg_change > 1:
            sentiment = "市场情绪高涨 📈"
        elif avg_change > 0:
            sentiment = "市场情绪偏暖 📊"
        elif avg_change > -1:
            sentiment = "市场情绪谨慎 ⚖️"
        else:
            sentiment = "市场情绪低迷 📉"

        return f"上涨板块: {rising_count} | 下跌板块: {falling_count} | 平均涨跌幅: {avg_change:+.2f}% | {sentiment}"

    def generate_report(self, analysis: Dict[str, Any]) -> str:
        """生成Markdown报告"""
        report = f"""---
title: 市场热点板块追踪报告
date: {analysis['date']}
author: Stock Analyzer
tags: [热点板块, 市场分析, 投资建议]
---

# 🔥 市场热点板块追踪报告

**报告日期**: {analysis['date']}
**数据来源**: {self.data_source}

---

## 📊 市场概览

{analysis['market_summary']}

> 💡 **说明**: 本报告基于行业板块涨跌和换手率数据计算热度指数，辅助判断市场热点方向。

---

## 🏆 热门板块 TOP 10

| 排名 | 板块名称 | 涨跌幅 | 换手率 | 热度指数 | 上涨家数 | 趋势 |
|:---:|:--------|:------:|:------:|:-------:|:-------:|:---:|
"""

        for i, sector in enumerate(analysis['top_hot_sectors'], 1):
            change = sector['涨跌幅']
            change_emoji = "📈" if change > 0 else "📉"
            report += f"| {i} | **{sector['板块名称']}** | {change:+.2f}% {change_emoji} | {sector['换手率']:.2f}% | {sector['热度指数']:.1f} | {sector['上涨家数']} | {'强势' if change > 2 else '稳健'} |\n"

        report += f"""
---

## 📈 强势领涨板块

"""

        for sector in analysis['strongest_rising']:
            change = sector['涨跌幅']
            report += f"- 🚀 **{sector['板块名称']}**: 涨幅 {change:+.2f}%, 换手率 {sector['换手率']:.2f}%, 热度指数 {sector['热度指数']:.1f}\n"

        report += f"""
---

## 📉 弱势回调板块

"""

        for sector in analysis['weakest_falling']:
            change = sector['涨跌幅']
            report += f"- 📊 **{sector['板块名称']}**: 跌幅 {change:+.2f}%, 换手率 {sector['换手率']:.2f}%\n"

        report += f"""
---

## 💡 操作建议

### 板块轮动策略

1. **重点关注**: {analysis['top_hot_sectors'][0]['板块名称']}、{analysis['top_hot_sectors'][1]['板块名称']}、{analysis['top_hot_sectors'][2]['板块名称']}
   - 这些板块当前热度最高，可能延续强势

2. **逢低布局**: 关注 {analysis['weakest_falling'][0]['板块名称']} 等回调板块的超跌反弹机会

3. **轮动节奏**: 注意热点切换，避免追高被套

### 风险提示

> ⚠️ **免责声明**: 本报告仅供参考，不构成投资建议。股市有风险，投资需谨慎！

- 热点轮动较快，注意控制仓位
- 避免盲目追涨杀跌
- 做好止损止盈计划
- 分散投资，降低单一板块风险

---

## 📋 数据明细

| 板块名称 | 涨跌幅 | 换手率 | 成交量(万手) | 成交额(亿) | 热度指数 |
|:--------|:------:|:------:|:-----------:|:---------:|:-------:|
"""

        for sector in analysis['top_hot_sectors']:
            vol_wan = sector['成交量'] / 10000
            amt_yi = sector['成交额'] / 100000000
            report += f"| {sector['板块名称']} | {sector['涨跌幅']:+.2f}% | {sector['换手率']:.2f}% | {vol_wan:.2f} | {amt_yi:.2f} | {sector['热度指数']:.1f} |\n"

        report += f"""
---

*报告生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}*

*使用 Stock Analyzer Skill 生成*
"""

        return report

    def save_report(self, report: str, output_dir: str = "/workspace/data/reports") -> str:
        """保存报告到文件"""
        Path(output_dir).mkdir(parents=True, exist_ok=True)

        filename = f"hot_sectors_{self.date.replace('-', '')}.md"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)

        print(f"✅ 报告已保存: {filepath}")
        return filepath


def main():
    """主函数"""
    print("=" * 60)
    print("🔥 Stock Analyzer - 热点板块分析报告生成器")
    print("=" * 60)
    print()

    # 创建分析器
    analyzer = HotSectorsAnalyzer()

    # 获取数据
    print("📡 正在获取板块数据...")
    sectors = analyzer.fetch_real_data()

    if not sectors:
        print("❌ 无法获取板块数据")
        return

    print(f"✅ 成功获取 {len(sectors)} 个板块数据")

    # 分析数据
    print("📊 正在分析板块数据...")
    analysis = analyzer.analyze_sectors(sectors)

    # 生成报告
    print("📝 正在生成报告...")
    report = analyzer.generate_report(analysis)

    # 保存报告
    print("💾 正在保存报告...")
    filepath = analyzer.save_report(report)

    # 打印报告预览
    print()
    print("=" * 60)
    print("📄 报告预览")
    print("=" * 60)
    print(report[:2000])
    print("...")
    print()
    print(f"✅ 完整报告已保存到: {filepath}")

    return filepath


if __name__ == "__main__":
    main()
