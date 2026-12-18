# industry-research-kit

[English](README.md)

面向 AI Agent 的**细分行业可追溯研究技能包与质检工具**：用证据台账（`evidence-ledger`）、口径字典、自下而上 TAM/SAM/SOM 市场模型、**事实 / 估算 / 判断 / 建议四层分离**以及 **Q1–Q7 质量闸门**，把行业调研固化为可复算、可审计、可更新的工程流程（附 AI/HPC 电源管理芯片完整脱敏示例）。

## 核心特性

- **证据台账（`evidence-ledger*.csv`）**：强制记录 `source_id`、`url`、`retrieved_at`、`evidence_grade`（A/B/C/D 外部事实与 `Model` 假设模型物理隔离）与冲突组标注，禁止直接对冲突数据源取平均。
- **自下而上市场测算（`market-model*.csv`）**：按价值链环节拆分并建立低/中/高情景，严禁用整机或顶层产业规模直接冒充芯片/器件可服务市场（SAM）。
- **四层结论与敏感隔离**：把公开事实、估算模型、判断与内部敏感战略映射彻底分栏，避免未验证数据或企业内部口径污染公开结论。
- **研究交付校验器（`scripts/validate_research_pack.py`）**：零依赖标准库脚本，自动校验证据列完备性、`source_id` 唯一性、A–D 级证据 URL 可溯源性及情景表数值格式。

## 快速使用

```bash
# 校验内置完整示例交付集
python3 scripts/validate_research_pack.py --dir references

# 运行单元测试（纯 Python 标准库）
python3 -m unittest discover -s tests -v
```

## 开源协议

MIT License，详见 [LICENSE](LICENSE)。
