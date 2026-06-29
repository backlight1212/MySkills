# 🎁 Item 道具配置表指南

本文档总结 `Item.xlsx` 的结构、字段含义、道具类型与 ID 分段规则，供后续**新增道具**时查阅。配置根目录：

`C:\YYZY\nightoffullmoon\client\config\SoloConfig\Datas\Item.xlsx`

运行时类型见 `ItemConfig.cs`、`item.EType.cs`（Luban 自动生成，勿手改）。

---

## 📊 表概览

| 项目 | 说明 |
|------|------|
| 文件 | `Item.xlsx` |
| 数据行 | 约 **232** 行（表头占前 4 行，数据从第 5 行起） |
| 列数 | 约 **82** 列（含横向展开的奖励/奖池字段） |
| 表类型 | **横向嵌套表**（`normal_package`、`slot_one`、`slot_more`、`select_package` 为多组「id + 数量 (+ 权重/概率)」） |

### Luban 表头行（固定 4 行）

| 行 | 标记 | 作用 |
|----|------|------|
| 1 | `##var` | 字段名（程序用） |
| 2 | `##type` | 字段类型 |
| 3 | `##group` | 分组（`c,s` 等） |
| 4 | `##` | 中文说明（策划用） |

---

## 核心字段

| 字段名 | 类型 | 说明 | 示例 |
|--------|------|------|------|
| `id` | int | 道具唯一 ID（全表主键） | `10010005` |
| `type` | item.EType | 道具类别，决定逻辑分支与 `excelId` 含义 | `selectPackage` |
| `excelId` | int | **映射 ID**：指向本类别业务表的主键（见下方「excelId 映射」） | `7`（deck → CardDeck） |
| `rare` | int | 稀有度（影响 UI 边框等，与 Card 类似为 1–5） | `5` |
| `stackLimit` | int | 堆叠上限 | `9999` |
| `useType` | int | 使用/入库方式（见「useType」） | `1` |
| `itemName` | string | 道具名（Language 键或展示用，**改文案需联动 Language**） | `自选异画包` |
| `itemDesc` | string | 道具描述 | — |
| `fromDesc` | string | 出处描述 | `运营活动` |
| `itemRerouce` | string | 图标资源名 | `icon-ziyuanbao02` |
| `BpTimeId` | int | 通行证组 ID（通行证类道具） | — |
| `useCount` | int | 使用次数限制 | — |
| `timeLimit` | (list),int | 限时（列表） | — |
| `cannotDelete` | int | 不可分解（1=不可） | `1` |
| `pveId` | int | PVE 相关 ID（如货币类 `moneytype` 会填） | `1` |

### 嵌套奖励字段

| 字段名 | 类型 | 适用 type | 含义 |
|--------|------|-----------|------|
| `normal_package` | list, RewardData | `package` 等 | 固定礼包：多组 **道具 id + 数量** 横向展开 |
| `slot_one` | list, slotOne | `slotA` | 单抽奖池：每组 **id + count + weight（权重）** |
| `slot_more` | list, slotMore | `slotB` | 多抽奖池：每组 **id + count + probability（概率）**（表中暂无实例，枚举已预留） |
| `select_count` | int | `selectPackage` | 自选数量（通常 1） |
| `select_package` | list, RewardData | `selectPackage` | 自选候选列表：**道具 id + 数量** |

**RewardData**（`normal_package` / `select_package` 元素）：

| 子字段 | 说明 |
|--------|------|
| `id` | 发放的 **Item.id**（不是 Card.id） |
| `count` | 数量 |

**slotOne**（`slot_one` 元素）：

| 子字段 | 说明 |
|--------|------|
| `id` | 道具 id |
| `count` | 数量 |
| `weight` | 权重 |

**slotMore**（`slot_more` 元素）：

| 子字段 | 说明 |
|--------|------|
| `id` | 道具 id |
| `count` | 数量 |
| `probability` | 概率 |

### 横向展开填写方式（Excel）

`normal_package` 在表中是 **成对列**：`道具id | 数量 | 道具id | 数量 | …`（第 1 组列名在 `##var` 为 `normal_package`，后续组列名为空但类型行仍为 RewardData 结构）。

**package 示例**（id `10011000`）：

```
normal_package: 510500011×3, 510600011×3, 510100011×3, …（多组固定奖励）
useType: 1
```

**selectPackage 示例**（id `10010005`）：

```
select_count: 1
select_package: 520000971×1, 520000972×1, 520000973×1, 11000000×500
useType: 1
```

**slotA 示例**（id `10030023`，表中唯一）：

```
slot_one: 11000000×100 权重900, 11100005×2 权重1200, …（多档权重抽奖）
useType: 2
```

---

## type（item.EType）完整枚举

定义文件：`item.EType.cs`。配置表里填 **枚举名**（字符串），不是数字。

| 枚举值 | 含义 | 表中条数（约） | id 区间（当前数据） |
|--------|------|----------------|---------------------|
| `n` | 默认 | 0 | — |
| `card` | 卡牌 | 4 | 11300001–11300004 |
| `skin` | 英雄皮肤 | 3 | 12400001–12400003 |
| `scard` | 异画卡 | 3 | 10010008–10010010 |
| `package` | 道具包（固定礼包） | 22 | 10011000–10030026 |
| `slotA` | 单抽奖包 | 1 | 10030023 |
| `slotB` | 多抽奖包 | 0 | （预留） |
| `head` | 玩家头像 | 38 | 12000000–12000037 |
| `moneytype` | 货币 | 13 | 1、110000xx 等 |
| `emoji` | 表情 | 43 | 12100000–12100042 |
| `randomcard` | 随机卡牌 | 7 | 11100000–11100006 |
| `monthlycard` | 月卡 | 1 | 11000006 |
| `sensonlycard` | 季度卡 | 1 | 11000007 |
| `chessboard` | 棋盘 | 4 | 12200000–12200003 |
| `bubble` | 气泡 | 0 | — |
| `cardpack` | 卡包 | 5 | 10000000–10000004 |
| `firstRecharge` | 首充礼包 | 1 | 11000005 |
| `selectPackage` | 自选包 | 12 | 10010005–11100007 |
| `deck` | 预组包 | 17 | 10020000–10020016 |
| `headFrame` | 头像框 | 15 | 12010001–12010015 |
| `cardback` | 牌背 | 16 | 12300000–12300015 |
| `deckskin` | 牌盒 | 0 | — |
| `battlePass` | 高级通行证 | 3 | 11000013–11000019 |
| `battlePassPro` | 豪华通行证 | 3 | 11000014–11000020 |
| `title` | 称号 | 6 | 12500001–12500006 |
| `cardGold` | 金卡 | 1 | 11400001 |
| `eventMoneyType` | 活动货币 | 2 | 11200001–11200002 |
| `testDeck` | 体验卡组 | 8 | 12600001–12600008 |
| `seasonFirstRecharge` | 赛季首充 | 2 | 11000017–11000021 |

**ID 分段习惯**（新增时在同类型区间内取未占用 id，并全局唯一）：

| 前缀/区间 | 常见用途 |
|-----------|----------|
| `1` | 基础货币（如糖果 `moneytype`） |
| `1000xxxx` | 卡包 `cardpack`、自选/礼包 `selectPackage` / `package` |
| `1002xxxx` | 预组 `deck` |
| `1100xxxx` | 充值/通行证/活动货币等 |
| `1110xxxx` | 随机卡 `randomcard` |
| `1120xxxx` | 活动货币 `eventMoneyType` |
| `1130xxxx` | 卡牌道具 `card` |
| `1200xxxx` | 头像 `head` |
| `1201xxxx` | 头像框 `headFrame` |
| `1210xxxx` | 表情 `emoji` |
| `1220xxxx` | 棋盘 `chessboard` |
| `1230xxxx` | 牌背 `cardback` |
| `1240xxxx` | 皮肤 `skin` |
| `1250xxxx` | 称号 `title` |
| `1260xxxx` | 体验卡组 `testDeck` |

代码中特殊道具常量（`SpecialItem`）：`FirstRecharge=11000005`、`MonthCard=11000006`、`SeasonCard=11000007`。

---

## excelId 映射

`excelId` **不是** Item 自己的 id，而是「该 type 对应业务表」里的主键：

| type | 分表（`SoloConfig/Datas/`） | excelId 指向 |
|------|----------------------------|--------------|
| `emoji` | `Emoji.xlsx` | Emoji 表 `id`（通常与 Item.id 相同） |
| `head` / `headFrame` | `ProfilePicture.xlsx` | ProfilePicture 表 `id` |
| `scard` | `CardSkin.xlsx` | CardSkin 表 `id` |
| `cardback` | `CardSkinBack.xlsx` | CardSkinBack 表 `id` |
| `card` | `Card.xlsx` | Card 表 `id` |
| `cardpack` | `CardPool.xlsx` | 卡池 `id` |
| `deck` / `testDeck` | `CardDeck.xlsx` | 预组 / 体验卡组 `id` |
| `skin` | `HeroSkin.xlsx` | HeroSkin 表 `id` |
| `chessboard` | `BoardSkin.xlsx` | BoardSkin 表 `id` |
| `title` | `Title.xlsx` | Title 表 `id` |
| `package` / `selectPackage` / `slotA` | — | 通常为空，奖励写在嵌套字段里 |

**收藏类道具的 ID 关系**：`Item.id` = `Item.excelId` = 分表 `id`（三者保持一致，便于 `TbItem.GetCfgByETypeAndExcelId` 查找）。

查询已有映射：

```json
{
  "target_file": "C:/YYZY/nightoffullmoon/client/config/SoloConfig/Datas/Item.xlsx",
  "action": "read_samples",
  "row_locator": "deck",
  "column_locator": "type",
  "row_count": 3
}
```

代码侧：`TbItem.GetCfgByETypeAndExcelId(EType type, int excelId)`。

---

## useType（使用方式）

| 值 | 含义（据现有数据 + 代码） | 典型 type |
|----|---------------------------|-----------|
| 空 / 0 | 不可主动使用或走默认逻辑 | `moneytype`、`cardpack`、`deck`、`card` |
| `1` | 背包内**手动打开**（礼包/自选） | `package`、`selectPackage` |
| `2` | 抽奖类打开 | `slotA` |
| `4` | **获得后自动使用**，不进背包，仅展示 | `testDeck` 等 |

客户端逻辑（`GameItemController`）：`UseType == 4` 的道具在 `AddGameItems` 时**不会进入 NormalBackpack**。

UI 上可打开的「宝箱」类型（`UISoloItemDetailModel.ChestItemTypeList`）：`selectPackage`、`slotA`、`slotB`、`package`。

---

## 稀有度 rare

与卡牌一致，常用 **1–5**（白→绿→蓝→紫→橙）。影响道具框资源：`ItemConfigExtension.GetItemFrame()` 使用 `kuang_s_{rare}_0`。

---

## 🌐 多语言联动（必做）

`itemName`、`itemDesc`、`fromDesc` 为 **string**，修改展示文案时必须同步 **Language.xlsx**：

| Item 字段 | Language 标识字段 |
|-----------|-------------------|
| `itemName` | `Item_itemName_{id}` |
| `itemDesc` | `Item_itemDesc_{id}` |
| `fromDesc` | `Item_fromDesc_{id}` |

流程见 [language.md](language.md)。**只改 Item 不改 Language = 任务未完成。**

**分表不走 Language**：`Emoji.xlsx`、`ProfilePicture.xlsx` 等分表的名称/描述字段直接填表内字符串，Language 中**没有** `Emoji_itemName_*` 等键。展示文案以 Item 表 + Language 为准。

**仅更新资源路径时**：若只改 `itemRerouce`（名称/描述不变），则**不需要**改 Language。

---

## 与其它表的关系

| 关联 | 说明 |
|------|------|
| **Language.xlsx** | Item 的 `itemName` / `itemDesc` / `fromDesc` 文案（分表本身不走 Language，见下方说明） |
| **Emoji.xlsx** | `type=emoji` 时 `excelId` → 表情 id |
| **ProfilePicture.xlsx** | `type=head` / `headFrame` → 头像 / 头像框 |
| **CardSkin.xlsx** | `type=scard` → 异画卡 |
| **CardSkinBack.xlsx** | `type=cardback` → 牌背 |
| **Card.xlsx** | `type=card` 时 `excelId` → 卡牌 id |
| **CardDeck.xlsx** | `type=deck` / `testDeck` |
| **CardPool.xlsx** | `type=cardpack` |
| **BattlePass.xlsx** | 奖励列中的「道具 id」指向 Item.id |
| **ShopSettings / 活动表** | 售卖或发放时引用 Item.id |
| **嵌套奖励** | `normal_package` / `select_package` / `slot_*` 内的 id 必须是**已存在或同步新增**的 Item.id |

---

## 资源文件路径

新增带图道具时，资源分两处存放：

| 位置 | 路径 | 用途 |
|------|------|------|
| **资源暂存区** | `C:\Users\v-aoyajun\.cursor\Resource` | 策划/美术每次新增道具时，在此**新建一个文件夹**（如 `20260604`），放入本次需要的图片等资源 |
| **Unity 客户端资源** | `C:\YYZY\nightoffullmoon\client\cardv\Assets\ArtPackage\Solo\Image` | 游戏实际引用的资源根目录，按类型分子文件夹 |

**工作流程**：扫描暂存区最新文件夹 → 识别资源类型 → 复制到 Unity 对应子目录 → 同步修改 Item 及分表。

---

## type 与 Unity 资源目录映射

| Item.type | Unity 资源目录（`.../Solo/Image/` 下） | 配置分表 | 资源字段（Item / 分表） |
|-----------|----------------------------------------|----------|-------------------------|
| `emoji` | `Emojis/` | `Emoji.xlsx` | `itemRerouce` / `itemRerouce` |
| `head` | `Head/` | `ProfilePicture.xlsx` | `itemRerouce` / `iconRerouce` |
| `headFrame` | `HeadFrame/` | `ProfilePicture.xlsx` | `itemRerouce` / `iconRerouce` |
| `scard` | `CardSkin/` | `CardSkin.xlsx` | `itemRerouce` / `icon`（及 `iconBg` 等） |
| `cardback` | `CardBack/`、`CardBackDeck/` | `CardSkinBack.xlsx` | `itemRerouce` / `iconRerouce`、`BFRerouce01`~`04` |
| `skin` | `HeroSkin/` | `HeroSkin.xlsx` | 见 HeroSkin 表字段 |
| `chessboard` | `Chessboard/` | `BoardSkin.xlsx` | 见 BoardSkin 表字段 |
| `title` | `TitleIcon/` | `Title.xlsx` | 见 Title 表字段 |
| 通用道具图标 | `Item/` | — | 仅 Item.`itemRerouce` |

**Unity `.meta` 文件**：复制 PNG 后必须生成同名 `.meta`。可复制同目录已有 `.meta` 模板，**替换 `guid:` 为新 UUID**（每个文件 GUID 必须唯一），否则 Unity 导入会冲突。

**资源名与 ID 不一定一一对应**：例如 Item `12100029` 使用 `1v1-biaoqing22`，不能假设 `12100030` 一定对应 `1v1-biaoqing30`。以表内 `itemRerouce` / 分表资源字段为准。

---

## 🔧 工具操作示例

### 查看表结构

```json
{
  "target_file": "C:/YYZY/nightoffullmoon/client/config/SoloConfig/Datas/Item.xlsx",
  "action": "list_fields"
}
```

### 按类型查看样例

```json
{
  "target_file": "C:/YYZY/nightoffullmoon/client/config/SoloConfig/Datas/Item.xlsx",
  "action": "read_samples",
  "row_locator": "selectPackage",
  "column_locator": "type",
  "row_count": 2
}
```

### 修改单个字段（改堆叠上限）

```json
{
  "target_file": "C:/YYZY/nightoffullmoon/client/config/SoloConfig/Datas/Item.xlsx",
  "action": "update_value",
  "row_locator": "10010005",
  "column_locator": "id",
  "field_name": "stackLimit",
  "new_value": 9999
}
```

修改后执行 `verify_value`，若改 string 字段则按 [language.md](language.md) 联动 Language。

---

## 📋 新增道具完整流程

每次在 `Resource` 暂存区放入新文件夹后，按以下顺序操作：

### 1. 扫描暂存区，识别本次资源

- 路径：`C:\Users\v-aoyajun\.cursor\Resource\{日期文件夹}\`
- 根据文件名/数量判断 type（如 `1v1-biaoqing*.png` → 表情；头像/框/异画/牌背等同理）
- **先查表**：是否已有占位条目等待补资源，还是需要全新增行

### 2. 判断「补资源」还是「新增条目」

| 场景 | 判断依据 | 操作 |
|------|----------|------|
| **补资源（占位更新）** | Item/分表已有行，但 `itemRerouce` 指向临时/重复资源（如多个 S3 表情共用 `1v1-biaoqing21`） | 只更新 `itemRerouce`，**不新增 id** |
| **全新增** | 同 type 区间内无对应占位行 | Item + 分表各新增一行，分配新 id，并写 Language |

⚠️ 新增前务必 `read_samples` 确认是否已有占位，避免重复建 id。

### 3. 复制资源到 Unity

1. 将 PNG 复制到 `.../Solo/Image/{对应子目录}/`
2. 为每个 PNG 生成 `.meta`（复制同目录模板，替换唯一 `guid`）
3. Unity 中刷新，确认图标正常显示

### 4. 修改配置表

**补资源**（仅改资源字段）：

| 表 | 字段 |
|----|------|
| `Item.xlsx` | `itemRerouce` |
| 对应分表 | 资源字段（如 Emoji.`itemRerouce`、ProfilePicture.`iconRerouce`） |

**全新增**（需同步多表）：

1. **分表**新增一行（如 `Emoji.xlsx`）→ 填 `id`、名称、描述、资源、`lock` 等
2. **Item.xlsx** 新增一行 → `type`、`excelId`（= 分表 id）、`rare`、`stackLimit`、`itemRerouce` 等
3. **Language.xlsx** 新增三行 → `Item_itemName_{id}`、`Item_itemDesc_{id}`、`Item_fromDesc_{id}`
4. 检查 BattlePass / 商店 / 活动等下游是否需引用新 id

### 5. 验证与导出

1. `read_samples` 核对 Item + 分表资源字段一致
2. `verify_value` 确认落盘成功
3. Luban 重新导出（`tbitem.bytes`、`tbemoji.bytes` 等）
4. 游戏内发放测试

---

## 案例：S3 通行证表情补资源（2026-06-04）

**背景**：暂存区 `Resource/20260604/` 放入 6 张表情图 `1v1-biaoqing30` ~ `1v1-biaoqing35`。

**已有占位**：Item/Emoji 中 `12100037`~`12100042`（S3表情-1 ~ S3表情-6）均已存在，但 `itemRerouce` 全部临时指向 `1v1-biaoqing21`。

**处理方式**：补资源，不新增 id。

| Item/Emoji id | 名称 | 原资源 | 新资源 |
|---------------|------|--------|--------|
| 12100037 | S3表情-1 | `1v1-biaoqing21` | `1v1-biaoqing30` |
| 12100038 | S3表情-2 | `1v1-biaoqing21` | `1v1-biaoqing31` |
| 12100039 | S3表情-3 | `1v1-biaoqing21` | `1v1-biaoqing32` |
| 12100040 | S3表情-4 | `1v1-biaoqing21` | `1v1-biaoqing33` |
| 12100041 | S3表情-5 | `1v1-biaoqing21` | `1v1-biaoqing34` |
| 12100042 | S3表情-6 | `1v1-biaoqing21` | `1v1-biaoqing35` |

**实际操作**：
1. PNG 复制到 `Image/Emojis/`，生成 6 个 `.meta`
2. 同步更新 `Emoji.xlsx` 与 `Item.xlsx` 的 `itemRerouce`
3. Language 未改（名称/描述/出处未变）

**经验总结**：
- 暂存区文件数 = 占位条目数 → 优先考虑补资源，而非新建 id
- 表情类：`Item.id` = `excelId` = `Emoji.id`，两处 `itemRerouce` 必须一致
- 通行证类表情典型字段：`rare=3`、`stackLimit=1`、`fromDesc=高级通行证获取`、`lock=1`

---

## 📋 新增道具检查清单

新增或补全道具时逐项确认：

1. **扫描暂存区** → 识别 type、文件数量、是否对应已有占位  
2. **定策略** → 补资源 vs 新增 id（不确定时先问用户）  
3. **复制 Unity 资源** → 正确子目录 + 唯一 `.meta` GUID  
4. **改 Item** → `type`、`excelId`、`itemRerouce` 及基础字段  
5. **改分表** → Emoji / ProfilePicture / CardSkin / CardSkinBack 等，资源字段与 Item 一致  
6. **Language**（全新增或改文案时）→ `Item_itemName_{id}`、`Item_itemDesc_{id}`、`Item_fromDesc_{id}`  
7. **下游引用** → BattlePass、商店、邮件、活动表  
8. **导出** → Luban 生成 bytes，客户端/服务端一致  
9. **验证** → `read_samples` + `verify_value` + 游戏内发放测试  

---

## ⚠️ 注意事项

- **id 全表唯一**，新增前用 `read_samples` 或按 type 区间搜索避免冲突。  
- **先查占位再新增**：赛季/通行证类道具常预先建好 Item + 分表行，等资源到位后只改 `itemRerouce`。  
- **Item 与分表资源字段必须一致**（如 Item.`itemRerouce` = Emoji.`itemRerouce`）。  
- **嵌套奖励里的 id** 必须是 Item 表中存在的道具 id（或与新道具同批创建）。  
- **type 与嵌套字段必须匹配**（例如 `selectPackage` 不要只填 `normal_package`）。  
- `package` / `selectPackage` / `slotA` / `slotB` 在 UI 中按宝箱处理，`useType` 要与交互一致。  
- `UseType == 4` 的道具不会进背包，仅适合「获得即生效」类（如体验卡组）。  
- **Unity `.meta` GUID 不可重复**，复制 PNG 后必须生成新 meta。  
- 横向嵌套列较多时，优先 `list_fields` 看 `excel_group` / 列分组，再改值（可参考 [battlepass.md](battlepass.md) 的嵌套表说明）。  
- 有任何不确定的 type、useType、excelId 指向、占位/新增策略或 ID 号段，**先问策划/用户再改**。  

---

## 参考样例行（便于对照）

| id | type | excelId | useType | 要点 |
|----|------|---------|---------|------|
| `1` | moneytype | — | — | 基础货币，pveId=1 |
| `10000000` | cardpack | 1 | — | 卡包，excelId=卡池 id |
| `10010005` | selectPackage | — | 1 | 自选包 + select_package |
| `10011000` | package | — | 1 | 固定礼包 normal_package |
| `10020000` | deck | 7 | — | 预组，stackLimit=1 |
| `10030023` | slotA | — | 2 | 权重抽奖 slot_one |
| `11300001` | card | 1030017 | — | 卡牌道具，cannotDelete=1 |
| `12100037` | emoji | 12100037 | — | S3通行证表情占位，补资源后指向真实 `1v1-biaoqing*` |
| `12600008` | testDeck | 12 | 4 | 自动使用体验卡组 |
