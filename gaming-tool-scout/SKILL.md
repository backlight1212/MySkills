---
name: gaming-tool-scout
description: 游戏行业 AI 工具情报采集。扫描大公司及独立团队发布的 agent 工具、skill、模型与 SaaS，写入 Notion Gaming Tool Scout 数据库。手动触发执行，用中文输出结果。当用户提到"扫描工具"、"采集情报"、"Notion"、"游戏 AI"、"工具情报"时使用。
---

# Gaming Tool Scout

定期采集与游戏行业相关的 AI / Agent 工具情报，写入 Notion。

## 执行方式

1. 读取同目录下的 [reference.md](reference.md)，获取完整执行 prompt
2. 按照 reference.md 里的指令执行情报采集
3. 完成后用中文向用户汇报：扫描 X 条、新增 Y 条、跳过 Z 条、本日 Top 3

## Notion 数据库

- **数据库名**：Gaming Tool Scout
- **Notion ID**：`402cad98-6daa-465a-92fd-2b395d432593`
- **写入工具**：使用 `create_database_row` MCP 工具（plugin-notion-workspace-notion）
- **去重**：写入前先 query 数据库，存在相同 Source URL 则跳过

## 输出语言

全部输出使用**简体中文**，包括日志、汇报和 Notion 中的 Summary 字段。
