---
name: "ccg-config-edit"
description: "游戏配置表高级编辑器。支持读取范例、高精度数值修改、以及独立的原位落盘数据核对验证。"
---

# Skill: ccg-config-edit

## 功能

对游戏 Excel 配置表进行安全修改,提供五个核心操作:

| 操作 | 说明 | 用途 |
|------|------|------|
| `list_fields` | 获取字段列表 | 查看表的所有字段信息（字段名、类型、描述） |
| `read_samples` | 读取样本数据 | 查看真实数据格式,支持关键字查询 |
| `read_buff_notes` | 读取Buff备注 | 查看Buff表的效果类型、触发类型、条件类型 |
| `read_target_notes` | 读取Target备注 | 查看Target表的目标类型、指标类型、操作符 |
| `update_value` | 修改指定单元格 | 高精度原位写入 |
| `verify_value` | 验证修改结果 | 从硬盘重新读取,确认修改成功 |

## 配置表路径

所有游戏配置表（Excel 文件）均位于:

```
C:\YYZY\nightoffullmoon\client\config\SoloConfig\Datas
```

使用 `target_file` 时指向该目录下的具体 `.xlsx` 文件即可，例如 `Card.xlsx` 的完整路径为 `C:\YYZY\nightoffullmoon\client\config\SoloConfig\Datas\Card.xlsx`。

## 游戏内资源路径

游戏内资源文件位于:

```
C:\YYZY\nightoffullmoon\client\cardv\Assets\ArtPackage\Solo\Image
```

如果配置修改涉及图标、立绘、卡面或其他图片资源，请优先在该目录下检查对应资源文件。

## 参数说明

| 参数 | 类型 | 必填 | 说明 | 示例 |
|------|------|------|------|------|
| `target_file` | string | ✅ | 配置文件路径 | `"C:\YYZY\nightoffullmoon\client\config\SoloConfig\Datas\Card.xlsx"` |
| `action` | string | ✅ | 操作类型: `list_fields`/`read_samples`/`read_buff_notes`/`read_target_notes`/`update_value`/`verify_value` | `"read_target_notes"` |
| `row_count` | int | ❌ | 读取前N行(仅 read_samples,可与 row_locator 组合使用) | `3` |
| `row_locator` | string | ❌ | **行定位值**: 你要找的那一行的关键字(模糊查询,可与 row_count 组合) | `"火球术"` |
| `column_locator` | string | ❌ | **列定位字段**: 在哪个字段里搜索 row_locator | `"name"` |
| `field_name` | string | ❌ | **目标字段**: 你要读取/修改的字段(update/verify时必填) | `"cost"` |
| `new_value` | any | ❌ | **新值**: 要写入的值(update时必填) | `100` |


## 命令行用法

```bash
python -c "import subprocess, sys;subprocess.run([sys.executable,'.qoder/skills/ccg-config-edit/scripts/config_editor.py','--target_file','<target_file>','--action','<action>','--row_count','<row_count>','--row_locator','<row_locator>','--column_locator','<column_locator>','--field_name','<field_name>','--new_value','<new_value>'])"
```

## Excel 读取方法

当需要直接读取 `.xlsx` 内容时,优先使用 `openpyxl`。这样可以正确读取单元格里的中文、数字、公式结果和多工作表数据。

### 读取单个工作表的示例

```python
import openpyxl

path = r"C:\YYZY\nightoffullmoon\client\config\SoloConfig\Datas\CardSkin.xlsx"
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)

print("sheets:", wb.sheetnames)
ws = wb[wb.sheetnames[0]]
print("sheet:", ws.title)
print("max_row:", ws.max_row, "max_column:", ws.max_column)

for idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
    print(idx, row)
    if idx >= 10:
        break
```

### 避免中文乱码的关键点

1. **不要**把 `.xlsx` 当成文本文件读取。
2. 使用 `openpyxl.load_workbook(..., data_only=True)` 读取显示值。
3. 在 Windows 终端里输出中文时,建议先设置:

```python
import sys
sys.stdout.reconfigure(encoding="utf-8")
```

4. 如果命令行仍然显示乱码,可以先用 `repr(value)` 或 `ascii(value)` 验证真实 Unicode 内容。

### 验证单元格真实内容的示例

```python
import openpyxl
import sys

sys.stdout.reconfigure(encoding="utf-8")
path = r"C:\YYZY\nightoffullmoon\client\config\SoloConfig\Datas\CardSkin.xlsx"
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
ws = wb["Sheet1"]

for cell in ["B4", "D6", "E6"]:
    value = ws[cell].value
    print(cell, value)
    print(cell, ascii(value))
```

### 适用场景

- 需要查看表头、行数、列数
- 需要读取中文字段值
- 需要确认某个单元格的真实内容
- 需要遍历多个工作表




## 💡 联动处理原则

### 🔥 多语言联动

🚨 **强制规则**: 修改任何 **string 类型字段**时,**必须立即同步修改 Language 表**!

**执行流程**:
1. 修改主表(如 Card.xlsx)的 string 字段
2. **立即**根据命名规则 `{表名}_{字段名}_{ID}` 找到 Language 表对应行
3. **立即**修改 Language.Cn (中文) 和 Language.En (英文)
4. **立即**验证所有修改

**命名规则**:
- Card ID `1020005` 的 desc → `Card_desc_1020005`
- Card ID `1020005` 的 name → `Card_name_1020005`
- Buff ID `102000501` 的 name → `Buff_name_102000501`
- **通用公式**: `{表名}_{字段名}_{ID}`

⚠️ **如果不修改 Language 表,任务就没有完成!**

**详细规则**: 查看 [多语言翻译联动](docs/language.md)

### 同列数据联动(等级经验等)
当修改某个值时,需要自行判断是否存在联动关系(改一行影响后续多行):

**判断标准**:
- ✅ **需要联动**: 该列数据存在明显的递增/递减规律(如经验值、属性成长等)
- ❌ **不需要联动**: 该列数据是独立的配置值,相互之间没有关联

⚠️ **如果不确定是否需要联动,必须向用户确认!**

**详细规则**: 查看 [数据联动规则](docs/cascade.md)

### 同行字段联动(如时间范围、数值范围等)
当用户修改某个字段时,需要检查**同一行的其他字段**是否需要联动调整:

**常见场景**:
- 开始时间 ↔ 结束时间
- 最小值 ↔ 最大值
- 基础值 ↔ 加成值

⚠️ **不要自作主张计算联动值**,必须询问用户!

## ⚠️专题文档

**什么时候需要查阅专题文档**:
- ✅ 遇到**不确定的场景**(如:不知道参数怎么用、不确定联动规则)
- ✅ 需要**完整示例**参考(如:第一次修改卡牌效果、第一次配置BattlePass)
- ✅ 遇到**复杂操作**(如:跨表修改、多语言联动、批量调整)
- ✅ 出现**错误**需要排查(如:参数混淆、匹配多行、字段名错误)

**什么时候不需要看**:
- ❌ 简单的数值修改(如:改卡牌费用、改血量) → 直接用 update_value
- ❌ 已经熟悉的操作 → 直接按流程执行

**使用建议**:
1. 先尝试用基础操作(list_fields/read_samples/update_value/verify_value)
2. 遇到问题或不确定的地方,再查阅对应的专题文档

### 🔧 工具参数使用

📖 **查看文档**: [tool_usage.md](docs/tool_usage.md)

**什么时候需要看**:
- 不确定 `column_locator` 和 `field_name` 的区别时
- 搜索关键字匹配到多行,不知道如何处理时
- 需要查看完整的操作示例(list_fields/read_samples/update_value/verify_value)时

**核心内容**:
- 3个核心参数的区别和使用场景
- 6个完整操作示例(从查看表结构到跨表修改)
- 常见错误和最佳实践

**核心示例**:
- 示例1: 查看表结构 (list_fields)
- 示例2: read_samples 的三种用法
- 示例3: 查看Buff表备注 (read_buff_notes)
- 示例4: 查看Target表备注 (read_target_notes)
- 示例5: 标准修改流程3步曲 (read → update → verify)
- 示例6: 跨表修改(先查ID再修改)


### 🎴 卡牌效果修改

📖 **查看文档**: [card_effect.md](docs/card_effect.md)

**什么时候需要看**:
- 修改卡牌Card 表效果、描述时
- 需要跨表配置(Card → Buff → Target → Keyword)时
- 不确定 effect.type/trigger.type 应该填什么值时
- 需要配置效果参数 effect.props 时

**核心内容**:
- 卡牌效果配置的完整流程
- 效果类型、触发类型、条件类型的查阅方法(read_buff_notes)
- 目标类型的配置规则(read_target_notes)
- 多表联动的完整示例

### 🎨 异画卡资源替换

当用户提供新的异画卡正式资源，并要求替换原本的临时资源时，必须同时处理**配置表**和**游戏内资源文件**，不能只改其一。

**适用场景**:
- 新的异画卡资源已经放到 `Resource` 文件夹
- 需要把 `CardSkin` 表中的临时资源替换为正式资源
- 需要同步替换游戏内图片、立绘、卡面、Spine 或其他相关资源
- 部分资源尚未提供时，需要先替换已到位的资源，缺失项单独标记等待补齐

**标准处理流程**:
1. 先读取 `CardSkin` 表，确认目标记录范围与当前资源字段
2. 定位 `CCG_Chess_Skin_92` 到 `CCG_Chess_Skin_98` 对应行
3. 检查 `Resource` 文件夹中是否存在每张异画卡对应的正式资源
4. 替换表内资源字段（如 `icon`、`icon_bg`、`chessIcon`、`chessIcon_bg`、`spine` 等）为正式资源名
5. 同步替换游戏内资源目录中的临时资源文件
6. 对已替换项做原位验证，确认表和资源文件名一致
7. 对尚未提供资源的卡牌，明确保留原临时资源并记录缺失项

**特别注意**:
- `CardSkin` 表里可能存在多个资源字段，必须逐项核对，不能只改 `icon`
- 如果资源名映射不确定，先查 `Resource` 目录现有文件，再决定替换关系
- 野火唤醒师资源缺失时，不要强行改成不存在的正式资源，需先跳过并标注待补齐
- 若涉及 string 类型字段或资源路径命名变化，需要同步检查是否有联动表或配置引用

**推荐先查阅**:
- `read_samples`：确认 `CardSkin` 的字段结构与目标行
- 游戏资源目录：确认正式资源文件实际文件名


### 🎁 Item 道具配置

📖 **查看文档**: [item.md](docs/item.md)

**什么时候需要看**:
- 新增或修改 `Item.xlsx` 道具时
- 配置礼包、自选包、抽奖池、预组、卡包等发放逻辑时
- 不确定 `type` / `excelId` / `useType` 或嵌套奖励字段时

**核心内容**:
- Item 表字段与横向嵌套结构（normal_package / slot_one / select_package）
- `item.EType` 枚举与 ID 号段习惯
- 多语言联动与新增道具检查清单

### 🎁 BattlePass奖励配置

📖 **查看文档**: [battlepass.md](docs/battlepass.md)

**什么时候需要看**:
- 修改 BattlePass 表的奖励配置时
- 遇到字段名重复(battlepass_bouns.数量, battlepass_bouns.数量_2)时
- 需要识别字段属于哪个奖励分组时

**核心内容**:
- 横向嵌套表的字段解析规则
- 字段名去重: `_2`/`_3`/`_4` 索引规则
- 分组识别方法(excel_group)
- 奖励配置的标准操作示例
