# 🌐 多语言翻译联动

当修改**任何配置表**的 **string 类型字段**(如 `name`、`desc`)时,**必须同步修改 Language 表中对应的翻译**。

## 命名规则

Language 表的 `Identifying` 列遵循统一命名规则:
```
{表名}_{字段名}_{ID}
```

**示例**:
- Card ID `1010007` 的名字 → `Card_name_1010007`
- Card ID `1010007` 的描述 → `Card_desc_1010007`
- Buff ID `2001` 的名字 → `Buff_name_2001`
- Keyword ID `5` 的名字 → `Keyword_name_5`
- **任何表**: `{表名}_{字段名}_{ID}`

## Language.xlsx 表结构

| 列 | 字段名 | 说明 |
|---|---|---|
| B | `Identifying` | 标识字段(如 `Card_name_1010007`) |
| C | `Cn` | 中文 |
| D | `En` | 英文 |
| E | `Tw` | 繁体 |
| F | `Ru` | 俄语 |
| G | `Ko` | 韩语 |

## 标准修改流程

**示例需求**: 将卡牌"灵魂共鸣者"的描述改为"<color=#3D53AE>遗言</color>：抽2张牌"

### 步骤1: 查询卡牌,获取Card ID
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "read_samples",
  "row_locator": "灵魂共鸣者",
  "column_locator": "name"
}
// 返回: {"id": "1010007", "name": "灵魂共鸣者", "desc": "...",...}
```

### 步骤2: 根据命名规则,在Language表查找对应行
**重要**: 修改的是 `desc` 字段,所以 Identifying 是 `Card_desc_1010007` (不是 `Card_name_1010007`!)

```json
{
  "target_file": "./config/Datas/Language.xlsx",
  "action": "read_samples",
  "row_locator": "Card_desc_1010007",
  "column_locator": "Identifying"
}
// 返回: {"Identifying": "Card_desc_1010007", "Cn": "...", "En": "",...}
```

### 步骤3: 修改Card表的desc字段
```json
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "update_value",
  "row_locator": "1010007",
  "column_locator": "id",
  "field_name": "desc",
  "new_value": "<color=#3D53AE>遗言</color>：抽2张牌"
}
```

### 步骤4: 修改Language表的中文(保持同步)
```json
{
  "target_file": "./config/Datas/Language.xlsx",
  "action": "update_value",
  "row_locator": "Card_desc_1010007",
  "column_locator": "Identifying",
  "field_name": "Cn",
  "new_value": "<color=#3D53AE>遗言</color>：抽2张牌"
}
```

### 步骤5: 修改Language表的英文翻译
```json
{
  "target_file": "./config/Datas/Language.xlsx",
  "action": "update_value",
  "row_locator": "Card_desc_1010007",
  "column_locator": "Identifying",
  "field_name": "En",
  "new_value": "Deathrall: Draw 2 cards"
}
```

### 步骤6: 验证所有修改
```json
// 验证Card表
{
  "target_file": "./config/Datas/Card.xlsx",
  "action": "verify_value",
  "row_locator": "1010007",
  "column_locator": "id",
  "field_name": "desc"
}

// 验证Language表中文
{
  "target_file": "./config/Datas/Language.xlsx",
  "action": "verify_value",
  "row_locator": "Card_desc_1010007",
  "column_locator": "Identifying",
  "field_name": "Cn"
}

// 验证Language表英文
{
  "target_file": "./config/Datas/Language.xlsx",
  "action": "verify_value",
  "row_locator": "Card_desc_1010007",
  "column_locator": "Identifying",
  "field_name": "En"
}
```

## ⚠️ 关键注意事项

**命名规则推导**:
- ✅ `Card_name_{id}` → 卡牌名字
- ✅ `Card_desc_{id}` → 卡牌描述
- ✅ `{表名}_{字段名}_{ID}` → 通用规则 (适用于所有表!)

**必须同步修改的字段**:
1. ✅ **修改了哪个字段,就查哪个字段的多语言**
   - 修改 `Card.name` → 查 `Card_name_{id}`
   - 修改 `Card.desc` → 查 `Card_desc_{id}`
   - 修改 `Buff.name` → 查 `Buff_name_{id}`
2. ✅ 同步修改 `Language.Cn` (中文)
3. ✅ 同步修改 `Language.En` (英文)
4. ✅ 其他语言按需修改 (`Tw/Ru/Ko`)

**常见错误**:
- ❌ 改了Card.desc,却去查 Card_name_{id} (应该查 Card_desc_{id}!)
- ❌ 只改Card表,忘记改Language表
- ❌ 改了Language表,但Identifying标识找错了
- ❌ 中文改了,但翻译没更新

**⚠️ 重要原则**:
- ❗ **修改哪个字段,就去Language表查对应的字段**
- ❗ **命名规则是 `{表名}_{字段名}_{ID}`,字段名必须一致**
- ❗ **任何不确定的地方、找不到参考数据时,必须向用户确认**

## 批量修改多张卡牌

如果需要批量修改多张卡牌的翻译,需要:
1. 分别查询每张卡牌的ID
2. 根据命名规则找到Language表对应行
3. 逐个修改并验证

**示例 - 修改3张卡牌的英文名**:
```json
// 卡牌1
{
  "row_locator": "Card_name_1010007", 
  "field_name": "En", 
  "new_value": "Soul Resonator"
  }

// 卡牌2  
{
  "row_locator": "Card_name_1010008", 
  "field_name": "En", 
  "new_value": "Soul Flutist"
}

// 卡牌3
{
  "row_locator": "Card_name_1010009", 
  "field_name": "En", 
  "new_value": "Soul Chest"
}
```
