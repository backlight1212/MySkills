# ccg-config-edit 技能

> CCG 卡牌游戏 AI 驱动配置表编辑技能

---

## ✨ 核心亮点

### 🎯 精确定位策略
**三重定位机制** - 行定位器 + 列定位器 + 目标字段
```json
{
  "row_locator": "火球术",           // 找哪一行
  "column_locator": "name",          // 在哪列找
  "field_name": "cost",              // 改哪个字段
  "new_value": 10                    // 改成什么
}
```

### 🔥 三重联动感知
1. **多语言联动** 🌐 - 修改 string 字段必须同步 Language 表
   - 命名规则: `{表名}_{字段名}_{ID}`
   - 强制验证: 不修改 Language 表 = 任务未完成

2. **同列数据联动** 📊 - 自动识别递增/递减规律
   - 如: 等级经验值、属性成长曲线

3. **同行字段联动** 🔗 - 时间范围、数值范围协调修改
   - 开始时间 ↔ 结束时间
   - 最小值 ↔ 最大值

### ✅ 验证闭环
**修改 → 验证 → 确认**
- 每次修改后从硬盘重新读取
- 分隔符、格式必须与样例完全一致
- 确保落盘数据 100% 准确

### 📚 场景化文档体系
| 场景 | 文档 | 复杂度 |
|------|------|--------|
| 工具参数使用 | [tool_usage.md](docs/tool_usage.md) | ⭐ |
| 卡牌效果配置 | [card_effect.md](docs/card_effect.md) | ⭐⭐⭐ |
| 多语言联动 | [language.md](docs/language.md) | ⭐⭐ |
| BattlePass奖励 | [battlepass.md](docs/battlepass.md) | ⭐⭐ |
| 数据联动规则 | [cascade.md](docs/cascade.md) | ⭐⭐ |

### 🛡️ 安全机制
**6个核心操作**:
- `list_fields` → `read_samples` → `read_buff_notes` → `read_target_notes` → `update_value` → `verify_value`

**强制规则**:
- ❌ 禁止直接输出 Excel 内容
- ❌ 禁止手动修改文件
- ✅ 必须查看表结构和样本
- ✅ 必须验证修改结果
- ✅ 不确定时向用户确认

---

## 🚀 快速上手

### 标准工作流(6步)
```
查看表结构 → 读取样本 → 精确定位 → 修改数据 → 联动处理 → 验证结果
```

### 核心示例
```json
// 1. 查看表结构
{"target_file": "Card.xlsx", "action": "list_fields"}

// 2. 读取样本
{"target_file": "Card.xlsx", "action": "read_samples", "row_count": 3}

// 3. 修改数据
{"target_file": "Card.xlsx", "action": "update_value", 
 "row_locator": "火球术", "column_locator": "name", 
 "field_name": "cost", "new_value": 10}

// 4. 验证修改
{"target_file": "Card.xlsx", "action": "verify_value",
 "row_locator": "火球术", "column_locator": "name", 
 "field_name": "cost"}
```

---

## 💡 设计哲学

**面向非技术用户(游戏策划)的专业工具**
- 通过 AI 技能 + 文档体系 + 严格工作流
- 确保配置修改的**安全性**和**准确性**

**核心原则**: ❗ **有任何不确定的地方,必须向用户确认!**
