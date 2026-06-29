# 🔧 工具参数使用规范

本文档说明 config_editor.py 工具的核心参数使用规范和注意事项。

## 核心参数说明

| 参数 | 类型 | 必填 | 说明 | 示例 |
|------|------|------|------|------|
| `target_file` | string | ✅ | 配置文件路径 | `"./config/Datas/Card.xlsx"` |
| `action` | string | ✅ | 操作类型 | `"update_value"` |
| `row_locator` | string | ❌ | **行定位值**: 关键字(模糊查询) | `"火球术"` |
| `column_locator` | string | ❌ | **列定位字段**: 在哪个字段搜索 row_locator | `"name"` |
| `field_name` | string | ❌ | **目标字段**: 要读取/修改的字段 | `"cost"` |
| `new_value` | any | ❌ | **新值**: 要写入的值, 只接受 **原字符串** | `10` |


## ⚠️ column_locator vs field_name 的区别

这两个参数**完全不同**,不要混淆!

### column_locator (列定位器)
- **作用**: 告诉工具**在哪个字段搜索** row_locator
- **时机**: 用于**定位行**
- **示例**: `column_locator: "name"` → 在 name 列搜索

### field_name (目标字段)
- **作用**: 告诉工具**要读取/修改哪个字段**
- **时机**: 用于**操作数据**
- **示例**: `field_name: "cost"` → 修改 cost 字段

### 完整示例
```json
{
  "row_locator": "火球术",           // 我要找"火球术"这行
  "column_locator": "name",          // 在 name 列搜索"火球术"
  "field_name": "cost",              // 我要修改 cost 字段
  "new_value": 10                    // 改成 10
}
```

**工作流程**:
1. 在 `column_locator` (name列) 搜索 `row_locator` ("火球术")
2. 找到对应的行
3. 修改该行的 `field_name` (cost字段) 为 `new_value` (10)


## ⚠️ column_locator 使用场景

如果你的表有多个列可能包含相同值,**必须指定** `column_locator`:

```json
// ❌ 错误: 全表搜索,可能匹配到其他列的"战士"
{
  "row_locator": "战士",  // 名字列和职业列都有"战士"
  "field_name": "icon"
}

// ✅ 正确: 只在 name 列搜索
{
  "row_locator": "战士",
  "column_locator": "name",  // 指定只在 name 列搜索
  "field_name": "icon"
}
```

## ⚠️ row_locator 使用注意

当表中有多行包含相同关键字时(如 Hero 表有多个"小木匠"):

### 处理策略
1. **有其他条件区分**: 使用其他字段组合定位(如 `row_locator="id=123"`)
2. **无其他条件区分**: 必须向用户确认要修改哪一行

### 示例

**工具行为** - 返回所有匹配行:
```json
// 查询
{
  "action": "read_samples",
  "row_locator": "小木匠"
}

// 返回:
{
  "status": "warning",
  "message": "找到 2 行匹配 '小木匠'，请使用更精确的 row_locator (如 ID)",
  "matched_rows": [
    {"id": "1001", "name": "小木匠", "tier": "1阶", "icon": "icon_a.png"},
    {"id": "1002", "name": "小木匠", "tier": "2阶", "icon": "icon_b.png"}
  ]
}
```

**✅ 正确用法** - 看到返回数据后,用 ID 精确定位:
```json
// 从上面返回看到 2阶的 ID 是 1002
{
  "action": "update_value",
  "row_locator": "1002",  // 使用 ID
  "field_name": "icon",
  "new_value": "xxx.png"
}
```

## 标准操作模式

### 模式1: 精确查询(推荐)
```json
{
  "row_locator": "1020005",           // 用 ID 精确定位
  "column_locator": "id",             // 在 id 列搜索
  "field_name": "desc",               // 修改 desc 字段
  "new_value": "新的描述"
}
```

### 模式2: 关键字查询
```json
{
  "row_locator": "利爪之狼",          // 用名字模糊查询
  "column_locator": "name",           // 在 name 列搜索
  "field_name": "cost",               // 修改 cost 字段
  "new_value": 5
}
```

### 模式3: 多行匹配处理
```json
// 第1步: 查询
{
  "action": "read_samples",
  "row_locator": "战士",
  "column_locator": "name"
}

// 第2步: 根据返回结果,用 ID 精确修改
{
  "action": "update_value",
  "row_locator": "1002",  // 使用查询到的 ID
  "column_locator": "id",
  "field_name": "icon",
  "new_value": "new_icon.png"
}
```

## ⚠️ 常见错误

### 错误1: 混淆 column_locator 和 field_name
```json
// ❌ 错误: column_locator 写成了要修改的字段
{
  "row_locator": "火球术",
  "column_locator": "cost",  // 错误! 这是在 cost 列搜索"火球术"
  "field_name": "cost"
}

// ✅ 正确: column_locator 指定搜索列,field_name 指定修改字段
{
  "row_locator": "火球术",
  "column_locator": "name",  // 在 name 列搜索
  "field_name": "cost"       // 修改 cost 字段
}
```

### 错误2: 不指定 column_locator 导致匹配错误
```json
// ❌ 错误: 全表搜索可能匹配到错误的行
{
  "row_locator": "1",  // 可能匹配到 id=1, type=1, cost=1 等多行
  "field_name": "name"
}

// ✅ 正确: 指定在哪个列搜索
{
  "row_locator": "1",
  "column_locator": "id",  // 只在 id 列搜索
  "field_name": "name"
}
```

### 错误3: 多行匹配时不确认就修改
```json
// ❌ 错误: 看到匹配多行还直接修改
{
  "row_locator": "战士",  // 匹配到多行
  "field_name": "icon",
  "new_value": "new.png"
}

// ✅ 正确: 先用 read_samples 查看,确认要修改哪一行
{
  "action": "read_samples",
  "row_locator": "战士",
  "column_locator": "name"
}
// 然后根据返回结果用 ID 精确修改
```

## 最佳实践

1. ✅ **始终使用 column_locator** 指定搜索列
2. ✅ **优先使用 ID 作为 row_locator** (最精确)
3. ✅ **多行匹配时必须向用户确认**
4. ✅ **修改前必须用 read_samples 查看真实数据**
5. ✅ **修改后必须用 verify_value 验证**


## 基础操作示例

### 示例1: 查看表结构
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "list_fields"
}
```
*返回表的所有字段信息，包括字段名、类型、描述。*

### 示例2: read_samples 的三种用法

**用法A: 查看前N行样本** (只传 row_count)
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "read_samples",
  "row_count": 3  // ← 只看前3行,了解数据格式
}
```

**用法B: 搜索关键字** (只传 row_locator)
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "read_samples",
  "row_locator": "遗言"  // ← 搜索所有包含"遗言"的卡牌(返回全部匹配)
}
```

**用法C: 搜索关键字 + 限制数量** (组合使用 ✅)
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "read_samples",
  "row_locator": "遗言",  // ← 搜索关键字
  "row_count": 10         // ← 最多返回10条(避免结果太多)
}
```

**使用场景**:
- **用法A**: 初次查看表结构,了解数据格式
- **用法B**: 精确查找,需要看所有匹配结果
- **用法C**: 模糊搜索,限制返回数量(推荐)

### 示例3: 查看Buff表备注
```json
{
  "target_file": "./config/Datas/Buff.xlsx",
  "action": "read_buff_notes"
}
```
*返回 Buff 表的备注信息，包括：*
- **effect_types**: 效果类型（如 100=修改属性, 200=造成伤害）
- **effect_params**: 效果参数说明（如 305="x张", 202="血量"）
- **trigger_types**: 触发类型/时机（如 205=击杀, 206=亡语）
- **condition_types**: 条件类型（如 1=目标数量>=x）
- **value_types**: 取值类型（与条件类型对应，用于参数取值）

**⚠️ 重要**:
1. 修改 `effect.type` 或 `trigger.type` 前，必须先使用此操作查阅正确的类型ID！
2. **effect_params 说明 effect.props 参数的含义**：
   - 例如 effect.type=305 (自己牌组中抽x张牌) → effect_params["305"]="x张"
   - 这意味着 effect.props 应该填写抽牌数量，如 `"3"` 表示抽3张
   - 例如 effect.type=202 (对目标造成x伤害) → effect_params["202"]="血量"
   - 这意味着 effect.props 应该填写伤害值，如 `"5"` 表示造成5点伤害

### 示例4: 查看Target表备注
```json
{
  "target_file": "./config/Datas/Target.xlsx",
  "action": "read_target_notes"
}
```
*返回 Target 表的备注信息,包括:*
- **target_types**: 目标大类(如 101=我方英雄, 102=我方场上随从, 201=敌方英雄)
- **metric_types**: 指标类型(如 3=生命, 4=攻击, 6=随机, 7=类型)
- **operator_types**: 操作符(如 1=等于, 2=不等于, 3=≥)

**⚠️ 重要说明**:
1. **Target ID 是主键**: 每个目标都有一个唯一ID(如 101=我方英雄, 110=我方场上攻击力最低的随从)
2. **随机不是独立ID**: “随机”是指标类型(metric_type=6),需要配合基础目标使用
3. **组合目标**: 有些目标通过 type 字段组合多个大类(如 `102,202` = 场上所有随从)
4. **筛选条件**: 通过 compareType(指标) + operateType(操作符) + combineParam(参数)实现筛选

**示例**:“随机敌方随从”= ID 202(敌方场上随从) + compareType=6(随机)


### 示例5: 标准修改流程(3步)

#### 第1步：读取样本查看数据格式
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "read_samples",
  "row_count": 3
}
```

#### 第2步：发出修改指令
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "update_value",
  "row_locator": "XXX卡",
  "column_locator": "name",
  "field_name": "hp",
  "new_value": 1
}
```

#### 第3步：【必须执行】验证落盘数据
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "verify_value",
  "row_locator": "XXX卡",
  "column_locator": "name",
  "field_name": "hp"
}
```
*检查返回：`{"status": "success", "current_value": "1"}`， 确认无误后方可完成任务。*

### 示例6: 跨表修改(先查ID再修改)

#### 第1步：反查 Card 主表获取真实 ID
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "read_samples",
  "row_locator": "XXX卡"
}
```
*本地工具精准返回 XXX 卡的整行数据：`{"id": "1001", "name": "XXX卡", ...}`， 成功得知其 cardId 为 1001。*

#### 第2步：拿着得到的 ID，去目标表修改
```json
{
  "target_file": "./config/Datas/AnimationChange.xlsx",
  "action": "update_value",
  "row_locator": "1001",
  "field_name": "startEffectPlayTime",
  "new_value": 1.5
}
```

#### 第3步：【必须执行】对目标表进行验证
```json
{
  "target_file": "./config/Datas/AnimationChange.xlsx",
  "action": "verify_value",
  "row_locator": "1001",
  "field_name": "startEffectPlayTime"
}
```
*检查返回：`{"status": "success", "current_value": "1.5"}`， 确认无误后方可完成任务。*
