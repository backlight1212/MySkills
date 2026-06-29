# 改表实战经验总结

> 本文档记录实际改表过程中积累的经验、技巧和踩坑记录，方便后续快速参考。

---

## 项目基础路径

| 类型 | 路径 | 说明 |
|------|------|------|
| Excel 配置表 | `C:\YYZY\nightoffullmoon\client\config\SoloConfig\Datas` | 所有游戏配置表存放目录 |
| 图片资源 | `C:\YYZY\nightoffullmoon\client\cardv\Assets\ArtPackage\Solo\Image` | Unity 项目中图片资源存放目录 |

---

## 常用配置表功能说明

| 表名 | 功能说明 | 注意事项 |
|------|----------|----------|
| `__enums__` | 枚举定义表，所有新增的枚举类都需要在这里添加 | 新增活动、新增礼包类型等都需要同步加枚举 |
| `BattlePass` | 通行证奖励配置表 | 新赛季时通常三个通行证表一起修改 |
| `BattlePassMission` | 通行证任务配置表 | 新赛季时通常三个通行证表一起修改 |
| `BattlePassTime` | 通行证时间配置表 | 新赛季时通常三个通行证表一起修改 |
| `Card` | 存放所有卡牌数据 | 卡牌核心配置表 |
| `Buff` | 配置所有卡牌效果 | 效果类型、触发条件等在此配置 |
| `Item` | 配置所有道具 | 道具相关数据 |
| `Event` | 配置游戏内活动 | 活动相关配置 |

> **联动修改提示**：有新赛季通行证时，`BattlePass`、`BattlePassMission`、`BattlePassTime` 三张表通常需要同步修改，不要漏掉任何一张。

## 经验记录（待补充）

以下章节待后续根据实际改表经验补充：

### 各表修改经验
- [ ] Card 表
- [ ] Item 表
- [ ] Buff 表
- [ ] BattlePass 表
- [ ] Language 表
- [ ] 其他表

### 通用技巧
- [x] 精确定位行数据的技巧
- [x] 常见数据格式注意事项
- [x] 联动修改的最佳实践
- [x] 验证修改结果的技巧

### 踩坑记录
- [x] 常见错误及解决方案

---

## 实战案例：修改 Event 表活动说明（含 Language 联动）

### 背景
修改"创作者活动"的活动说明文案，将"持续参与更有丰厚糖果奖励！"改为"持续参与更有丰厚京东卡和糖果奖励！"。

### Event 表结构要点
| 行 | 内容 | 说明 |
|----|------|------|
| Row 0 | `##var` | 英文字段名行（如 `id`, `name`, `event_tips`） |
| Row 1 | `##type` | 字段类型行 |
| Row 2 | `##group` | 分组标记行 |
| Row 3 | `##` | **中文描述行**（如 `这是id`, `活动名字`, `活动说明`） |
| Row 4+ | 数据行 | 实际配置数据 |

> **关键发现**：config_editor.py 识别的是 **Row 3（中文描述行）** 作为字段名，而不是 Row 0 的英文字段名。

### 正确的参数使用
```json
// 修改 Event 表
{
  "target_file": "Event.xlsx",
  "action": "update_value",
  "row_locator": "创作者活动",      // 在 column_locator 列中搜索这个值
  "column_locator": "活动名字",     // 指定在"活动名字"列中搜索
  "field_name": "活动说明",         // 要修改的字段是"活动说明"
  "new_value": "新文案内容"
}
```

### 常见错误
| 错误 | 原因 | 解决 |
|------|------|------|
| `未能在表中找到 column_locator 指定的列: 'id'` | 使用了英文字段名 `id` 而不是中文描述 `这是id` | 使用中文描述行（Row 3）的字段名 |

### 多语言联动流程
修改 string 类型字段（如 `event_tips`）时，**必须同步修改 Language 表**：

1. **确定 Language Key**：按规则 `{表名}_{字段名}_{ID}`
   - 表名：`Event`
   - 英文字段名：`event_tips`
   - ID：`91005`
   - Key = `Event_event_tips_91005`

2. **修改 Language 表**：
```json
{
  "target_file": "Language.xlsx",
  "action": "update_value",
  "row_locator": "Event_event_tips_91005",
  "column_locator": "标识字段",
  "field_name": "中文",
  "new_value": "新文案内容"
}
```

### 完整工作流
```
1. 读取样本定位数据（read_samples）
2. 修改 Event 表（update_value）
3. 验证 Event 表修改（verify_value）
4. 查找 Language 表对应条目（read_samples）
5. 修改 Language 表（update_value）
6. 验证 Language 表修改（verify_value）
```

### 经验总结
- **字段名用中文**：config_editor.py 使用 Excel 表第 4 行（`##` 行）的中文描述作为字段名
- **联动必须做**：修改任何 string 字段都要同步改 Language，否则游戏内显示可能不一致
- **验证不能省**：每次修改后都要 verify_value 确认落盘成功
- [ ] 容易忽略的细节

---

> 提示：每次改表后，把成功经验或踩坑记录补充到对应章节，持续积累。
