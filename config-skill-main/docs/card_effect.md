# 🎴 卡牌效果修改完整指南

当用户要求修改卡牌/英雄的技能效果时(如"击杀+2"、"亡语+1"、"战吼:造成3点伤害"等),需要**跨多表联动修改**。

## 核心原则

**一个技能效果涉及 6 个关键要素**:
1. **效果类型** - 是什么效果(如修改属性/造成伤害/抽牌),来源Buff表备注页
2. **触发类型** - 何时触发(如击杀/亡语/战吼),来源Buff表备注页
3. **数值** - 实际生效的效果值(如+2攻击的"2")
4. **目标** - 效果作用于谁(如自己/敌方/随机),关联Target表
5. **描述** - 玩家看到的文本(如"击杀:获得+2攻击")
6. **触发条件** - 效果能不能触发(目标数量>=x),来源Buff表备注页

## 涉及的表和字段

### 1. Card.xlsx (卡牌主表)
| 字段 | 说明 | 示例 |
|------|------|------|
| `buff` | 关联的Buff ID列表 | `"101001801,4"` |
| `desc` | 卡牌描述文本 | `"<color=#3D53AE>击杀</color>:获得+2攻击"` |
| `keyword` | 关键字ID列表 | `"7,6"` (7=击杀,6=疯狂) |
| `keyword_value` | 关键字数值 | `"2"` (击杀+2) |

### 2. Buff.xlsx (效果表)
| 字段 | 说明 | 示例 |
|------|------|------|
| `id` | Buff ID | `"101001801"` |
| `effect.type` | **效果类型** (来源:备注页) | 见下方说明 |
| `effect.props` | 效果参数(数值) - **含义参见 effect_params** | 见下方说明 |
| `effect.target` | 效果目标 | 见下方说明 |
| `#desc` | Buff描述 | `"疯狂。击杀:获得+2攻击"` |
| `trigger.type` | **触发器类型** (来源:备注页) | 见下方说明 |
| `condition.type` | **条件类型** (来源:备注页) | 见下方说明 |
| `condition.props` | 条件参数 | `"2"` (第1个目标血量<=x) |
| `valueGetter.type` | **取值类型** (来源:备注页) | 见下方说明 |
| `valueGetter.target` | 值目标 | 见下方说明 |

**⚠️ 重要: effect.type、trigger.type、condition.type 和 valueGetter.type 说明**

这四个字段的完整类型定义在 **Buff.xlsx 表的备注页** 中,包含大量类型ID和说明。

**查询方法**:
```json
{
  "target_file": "./config/Datas/Buff.xlsx",
  "action": "read_buff_notes"
}
// 返回: {
//   "effect_types": {"100": "目标+x,+y", "200": "对target造成x伤害", ...},
//   "effect_params": {"305": "x张", "202": "血量", ...},  // ← 说明 effect.props 参数含义
//   "trigger_types": {...},
//   "condition_types": {...},
//   "value_types": {...}
// }
```

**常见示例**(仅供参考,完整列表请使用 read_buff_notes 查询):
- effect.type: `100`(修改属性), `200`(造成伤害), `300`(抽牌) 等
- effect.props 参数:
  - effect.type=100 → props=`"2,0"` (攻击+2,生命+0)
  - effect.type=202 → props=`"5"` (造成5点伤害,参见 effect_params["202"]="血量")
  - effect.type=305 → props=`"3"` (抽3张牌,参见 effect_params["305"]="x张")
- trigger.type: `205`(击杀), `206`(亡语/离场后), `207`(战吼/血量减少) 等
- condition.type: `1`(目标数量>=x), `2`(第1个目标血量<=x), `3`(目标数量<x) 等
- valueGetter.type: `1`(取目标数量), `2`(取目标攻击), `3`(取目标血量) 等

**⚠️ 必须**: 
1. 修改前务必使用 `read_buff_notes` 查阅,确认正确的类型ID!
2. **effect.props 参数必须参考 effect_params 的说明**,了解参数代表的含义

### 3. Target.xlsx (目标表)

目标表定义了效果的目标对象,完整的ID列表请查阅 `config/Datas/Target.xlsx`。

**⚠️ Target 配置逻辑**:
1. **Target ID 是主键**: 每个目标都有唯一ID(如 101=我方英雄, 110=我方场上攻击力最低的随从)
2. **随机不是独立ID**: "随机"是指标类型(metric_type=6),需要配合基础目标ID使用
3. **组合目标**: type 字段可组合多个大类(如 `102,202` = 场上所有随从)
4. **筛选条件**: compareType(指标) + operateType(操作符) + combineParam(参数)
5. **combineParam 字段**: 用于引用本表( Target 表)的其他目标ID组合,实现目标的嵌套组合逻辑

**查询目标类型**:
```json
{
  "target_file": "./config/Datas/Target.xlsx",
  "action": "read_target_notes"
}
// 返回: {"target_types": {"101": "我方英雄", "102": "我方场上随从", ...}, "metric_types": {"6": "随机", ...}, "operator_types": {...}}
```

**查询具体目标**:
```json
{
  "target_file": "./config/Datas/Target.xlsx",
  "action": "read_samples",
  "row_locator": "我方英雄",
}
// 返回: {"id": "101", "#desc": "我方英雄", "type": "101", "compareType": "", ...}
```

**常见目标ID示例**:
- `101`: 我方英雄
- `102`: 我方场上随从
- `110`: 我方场上攻击力最低的随从
- `201`: 敌方英雄
- `202`: 敌方场上随从
- `10`: 自己
- `11`: 目标

**⚠️ 重要**: 修改 `effect.target` 或 `valueGetter.target` 前,必须先使用 `read_target_notes` 查阅正确的目标ID!

### 4. Keyword.xlsx (关键字表)

关键字表定义了卡牌的技能关键字,完整的ID列表请查阅 `config/Datas/Keyword.xlsx`。

```json
{
  "target_file": "./config/Datas/Keyword.xlsx",
  "action": "read_samples",
  "row_locator": "疯狂",
}
```

## 标准修改流程(7步)

**示例需求**: "夺魂者击杀+2"

### 步骤1: 查询卡牌,获取Buff ID
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "read_samples",
  "row_locator": "夺魂者",
  "column_locator": "name"
}
// 返回: {"id": "1010018", "buff": "101001801,4", "keyword": "7,6", ...}
```

### 步骤2: 查询Buff,查看当前配置
```json
{
  "target_file": "./config/Datas/Buff.xlsx",
  "action": "read_samples",
  "row_locator": "101001801",
  "column_locator": "id"
}
// 返回: {"effect.props": "1,0", "effect.target": "1", "#desc": "+1攻击", ...}
```

### 步骤2.5: 查询Target备注,获取目标类型ID(如需修改目标)
```json
{
  "target_file": "./config/Datas/Target.xlsx",
  "action": "read_target_notes"
}
// 返回: {"target_types": {"101": "我方英雄", "102": "我方场上随从", "201": "敌方英雄", ...}, ...}
```

### 步骤3: 修改Buff数值(核心!)
```json
{
  "target_file": "./config/Datas/Buff.xlsx",
  "action": "update_value",
  "row_locator": "101001801",
  "column_locator": "id",
  "field_name": "effect.props",
  "new_value": "2,0"
}
```

### 步骤4: 修改Buff目标(如需)
```json
{
  "target_file": "./config/Datas/Buff.xlsx",
  "action": "update_value",
  "row_locator": "101001801",
  "column_locator": "id",
  "field_name": "effect.target",
  "new_value": "4"
}
```

### 步骤5: 修改Buff描述
```json
{
  "target_file": "./config/Datas/Buff.xlsx",
  "action": "update_value",
  "row_locator": "101001801",
  "column_locator": "id",
  "field_name": "#desc",
  "new_value": "疯狂。击杀:获得+2攻击"
}
```

### 步骤6: 修改Card描述和keyword_value
```json
// 修改卡牌描述
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "update_value",
  "row_locator": "1010018",
  "column_locator": "id",
  "field_name": "desc",
  "new_value": "<color=#3D53AE>疯狂</color>。<color=#3D53AE>击杀</color>:获得+2攻击"
}

// 修改关键字数值
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "update_value",
  "row_locator": "1010018",
  "column_locator": "id",
  "field_name": "keyword_value",
  "new_value": "2"
}
```

### 步骤7: 逐个验证所有修改
```json
// 验证Buff数值
{
  "action": "verify_value",
  "row_locator": "101001801",
  "field_name": "effect.props"
}

// 验证Buff目标
{
  "action": "verify_value",
  "row_locator": "101001801",
  "field_name": "effect.target"
}

// 验证Buff描述
{
  "action": "verify_value",
  "row_locator": "101001801",
  "field_name": "#desc"
}

// 验证Card描述
{
  "action": "verify_value",
  "row_locator": "1010018",
  "field_name": "desc"
}

// 验证keyword_value
{
  "action": "verify_value",
  "row_locator": "1010018",
  "field_name": "keyword_value"
}
```


## 随机N个目标配置

当需要配置"随机N个目标"时**通过 Buff 表的`effect.target` 和 `targetNum` 字段组合实现** 缺一不可

**配置示例**:
### 示例1: 随机1个敌方随从
```json
// 参考:  "随机消灭1个敌方随从"
{
  "effect": "204",         // 消灭效果
  "effect.target": "101",  // 敌方场上所有随从
  "effect.targetProps": "1",    // ← 关键! 启用随机
  "targetNum": "1"              // ← 关键! effect.target 中 选1个
}
```
### 示例2: 随机2个友方随从
```json
// 参考:  "随机使2个友方随从获得护盾"
{
  "effect": "403",              // 给target加buff
  "effect.props": "2",          // 加buff ID 2(护盾)
  "effect.target": "100",       // 我方场上所有随从
  "effect.targetProps": "",     // 可以为空(系统自动随机)
  "targetNum": "2"              // ← 关键\! effect.target 中 选2个
}
```


## Buff 效果修改

修改 Buff 表的效果/触发/条件类型前，**必须先用 `read_buff_notes` 查阅**：
- **effect.type**: 效果类型ID → 查阅 effect_types
- **effect.props**: 效果参数 → 查阅 effect_params 了解参数含义
- **trigger.type**: 触发器类型ID → 查阅 trigger_types
- **effect.target**: 效果目标 → 查阅下方 Target 表类型查询

## Target 目标配置

修改 Buff 表的目标字段（`effect.target` 或 `valueGetter.target`）前，**必须先用 `read_target_notes` 查阅**：
- **Target ID 是主键**: 直接填写目标ID(如 102=我方场上随从)
- **不能填写指标类型**: 不能填 6(随机),需要找已经配置好随机指标的 Target ID
- **组合目标**: type 字段可组合多个大类(如 `102,202` = 场上所有随从)

## ⚠️ 关键注意事项

**必须修改的字段**:
1. ✅ `Buff.effect.props` - 实际数值(最重要!)(来源效果描述中的参数) 
2. ✅ `Buff.effect.target` - 效果目标(来源Target备注页)
3. ✅ `Buff.effect.type` - 效果类型(来源Buff备注页,决定效果种类)
4. ✅ `Buff.trigger.type` - 触发器类型(来源Buff备注页,决定触发时机)
5. ✅ `Buff.condition.type` - 条件类型(来源Buff备注页,决定触发条件)
6. ✅ `Buff.valueGetter.type` - 取值类型(来源Buff备注页,决定如何取值)
7. ✅ `Buff.valueGetter.target` - 值目标(来源Target备注页)
8. ✅ `Buff.#desc` - Buff描述
9. ✅ `Card.desc` - 卡牌描述
10. ✅ `Card.keyword_value` - 关键字数值

**常见错误**:
- ❌ 只改描述,忘记改数值
- ❌ 数值改了,但目标还是"自己"
- ❌ keyword_value忘记设置
- ❌ effect.type或trigger.type配置错误(必须查阅Buff备注页)
- ❌ condition.type或valueGetter.type配置错误(必须查阅Buff备注页)
- ❌ effect.target或valueGetter.target配置错误(必须查阅Target备注页)
- ❌ 多个buff只改了一个

**格式规范**:
- `effect.props` 格式: `"数值,数值"`,如`"2,1"`
- `desc` 格式: 使用HTML标签着色,如`<color=#3D53AE>击杀</color>`
- `keyword_value` 格式: 纯数字字符串,如`"2"`

**⚠️ 重要原则**:
- ❗ **有任何不确定的地方、找不到参考数据时,不要自作主张,必须向用户确认**
- ❗ **修改前没有read_samples查看真实格式,不要直接修改**
- ❗ **effect.type、trigger.type、condition.type或valueGetter.type必须使用 read_buff_notes 查询,不要凭记忆或猜测**
- ❗ **effect.target或valueGetter.target必须使用 read_target_notes 查询,不要凭记忆或猜测**
- ❗ **effect.props 参数必须参考 effect_params 的说明,了解参数代表的含义**

**多个Buff的处理**:
如果卡牌有多个buff(如`"101001801,101001802"`),需要:
1. 分别查询每个buff的配置
2. 确定哪个buff是需要修改的
3. 逐个修改并验证
