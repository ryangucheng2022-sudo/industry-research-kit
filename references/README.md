# references 说明

本目录为技能 v1.0 的完整示例交付集（2026-11-06 随技能包导入，主题：HPC 电源管理芯片行业研究），供后续同类研究照此结构产出：

- `industry-report-example.md`：正文报告示例（事实/估算/判断/建议分层，含来源索引附录）
- `evidence-ledger-example.csv`：证据台账示例（source_id、口径、证据等级、置信度）
- `market-model-example.csv`：自下而上市场模型示例（低/中/高三情景，中国单独建模）
- `quality-gate-example.md`：质量验收记录示例（Q1–Q7，其中份额与中国数据为 CONDITIONAL）

## 已标注疑点（2026-11-06 Muse 入库核查，未改原文）

市场模型 CSV 的 `market_usd_m` 总量与同行输入列（accelerator_units_m、unit_content_usd、server_rack_content_usd）之间无法用单一公式直接复算：报告正文与 CSV 总量互相一致、CAGR 复算无误，总量应另有桥接假设（服务器/机架内容按不同基数计），但示例未给出桥接行。后续按本技能再做测算时，须补一行桥接说明，使 Q3「模型可复算」完整成立；示例本身按导入原文保留，不擅自改数。

> 注（V1.1.0，2026-11-06）：技能已由 HPC 专项版改造为细分行业通用版，本目录交付集保留为「示例行业：HPC 电源管理」的完整范例；其他行业照此结构与口径产出，桥接疑点说明仍适用。
