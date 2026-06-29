# BattlePass 配置表指南

## 📊 表结构说明

BattlePass.xlsx 是**横向嵌套表**，用于配置通行证（Battle Pass）各等级的奖励。

### 核心字段

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| `通行证等级` | int | 通行证等级 | `1`, `2`, `3` |
| `升到下一级所需经验` | int | 升到下一级所需经验 | `200` |
| `是否精选` | int | 是否精选（空或1） | 空 |
| `battlepass_bouns.*` | map | 嵌套奖励字段（见下方详细说明） | - |

### 嵌套奖励字段（重点⚠️）

BattlePass 的奖励字段采用**横向展开**的方式，每个等级包含**多个礼包**。

#### 🎁 礼包结构（看 Excel 表头，不是字段名！）

**查看原始 Excel 表头**（行3 的 `##var` 标记）：

```
列5-10:   battlepass_bouns01  → 第1个礼包
列11-16:  battlepass_bouns02  → 第2个礼包
列17-22:  battlepass_bouns03  → 第3个礼包
列23-28:  battlepass_bouns04  → 第4个礼包
```

**每个礼包包含 6 列**（3个道具 × 每道具2列）：
```
免费道具id | 数量 | 付费道具id | 数量 | 付费道具id | 数量
   列1     | 列2  |    列3     | 列4  |    列5     | 列6
```

#### ⚠️ 字段名 vs 业务含义

**工具返回的字段名**（如 `battlepass.数量_7`）只是**技术标识符**，用于 `update_value` 操作，**不代表业务含义**！

**正确理解方式**：
1. ✅ **看工具返回的 `excel_group` 或 `field_group_map`**（工具已自动解析 Excel 表头）
2. ✅ **根据分组名**（如 `battlepass_bouns03`）判断属于哪个礼包
3. ❌ **不要从字段名推断业务**（`_7` 不代表"第7个"什么）

**示例**：
```json
// list_fields 返回
{
  "field_name": "battlepass_bouns.数量_7",
  "excel_group": "battlepass_bouns03"  // 属于第3个礼包
}

// read_samples 返回
{
  "field_group_map": {
    "battlepass_bouns.数量": "battlepass_bouns01",
    "battlepass_bouns.数量_4": "battlepass_bouns02",
    "battlepass_bouns.数量_7": "battlepass_bouns03"
  }
}
```


## 🎁 实际数据样例

### 等级1 完整数据示例

```json
{
  "通行证等级": "1",
  "升到下一级所需经验": "200",
  
  // 第1个礼包 (battlepass_bouns01, 列5-10)
  "battlepass_bouns.免费道具id": "11000000",   // 列5: 第1个道具ID（免费）
  "battlepass_bouns.数量": "50",              // 列6: 第1个道具数量
  "battlepass_bouns.付费道具id": "10010006",   // 列7: 第2个道具ID（付费）
  "battlepass_bouns.数量_2": "1",             // 列8: 第2个道具数量
  "battlepass_bouns.付费道具id_2": "1",        // 列9: 第3个道具ID（付费）
  "battlepass_bouns.数量_3": "80",            // 列10: 第3个道具数量
  
  // 第2个礼包 (battlepass_bouns02, 列11-16)
  "battlepass_bouns.免费道具id_2": "11000000", // 列11: 第1个道具ID（免费）
  "battlepass_bouns.数量_4": "100",           // 列12: 第1个道具数量
  "battlepass_bouns.付费道具id_3": "10000000", // 列13: 第2个道具ID（付费）
  "battlepass_bouns.数量_5": "3",             // 列14: 第2个道具数量
  "battlepass_bouns.付费道具id_4": "10000000", // 列15: 第3个道具ID（付费）
  "battlepass_bouns.数量_6": "3",             // 列16: 第3个道具数量
  
  // ... 第3、4个礼包以此类推
}
```

**⚠️ 注意**：
- JSON 中的字段顺序**不代表 Excel 列顺序**
- **必须通过 `read_samples` 返回的数据**，对照 Excel 表头理解
- **字段名（如 `battlepass_bouns.数量_7`）只是工具参数，不要用来推断业务含义**

## ✏️ 修改示例

### 场景：将等级1的第1个礼包中免费道具数量从 50 改为 100

```json
// 1. 查看样例（确认字段排列）
{
  "target_file": "./config/Datas/BattlePass.xlsx",
  "action": "read_samples",
  "row_locator": "1",
  "column_locator": "通行证等级"
}
// 返回确认：
//   battlepass_bouns.免费道具id = "11000000"
//   battlepass_bouns.数量 = "50"  ← 这是免费道具的数量
//   battlepass_bouns.付费道具id = "10010006"

// 2. 执行修改
{
  "target_file": "./config/Datas/BattlePass.xlsx",
  "action": "update_value",
  "row_locator": "1",
  "column_locator": "通行证等级",
  "field_name": "battlepass_bouns.数量",
  "new_value": "100"
}

// 3. 验证修改
{
  "target_file": "./config/Datas/BattlePass.xlsx",
  "action": "verify_value",
  "row_locator": "1",
  "column_locator": "通行证等级",
  "field_name": "battlepass_bouns.数量"
}
// 返回：{"status": "success", "current_value": "100"}
```

**⚠️ 重要**：
- 每次修改后**必须**执行 `verify_value` 确认落盘
- 有任何不确定时，**必须向用户确认**


## 🔍 常见问题

### Q1: 如何知道哪个字段对应哪个道具？

**A**: 必须通过 `read_samples` 查看实际数据，然后根据道具ID判断。

### Q2: `battlepass_bouns.免费道具id` 和基础免费奖励有什么区别？

**A**: 
- `battlepass_bouns.免费道具id`：第1个礼包中的免费道具
- `battlepass_bouns.免费道具id_2`、`_3`、`_4`：第2、3、4个礼包中的免费道具

**具体业务逻辑需要向策划确认**。


## ⚠️ 注意事项

1. **修改前必须 `read_samples`**：确认字段排列顺序
2. **不要假设字段含义**：`_2` 不代表"第二个礼包"
3. **每次修改都要 `verify_value`**：确保落盘正确
4. **不确定时向用户确认**：特别是道具ID和数量的对应关系
5. **有任何不确定的地方，不要自作主张，必须向用户确认**


## 📚 相关表

- **Item.xlsx**：道具表（查询道具ID对应的道具信息）
- **BattlePassMission.xlsx**：通行证任务表
- **BattlePassTime.xlsx**：通行证时间表

修改 BattlePass 时，可能需要跨表查询道具信息。
