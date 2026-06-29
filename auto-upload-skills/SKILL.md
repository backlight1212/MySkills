---
name: auto-upload-skills
description: 将 ~/.cursor/skills/ 下的 skill 目录自动上传到指定 GitHub 仓库。按 skill 目录分别提交，上传前先检测是否有实际变更，没有变更则跳过。
---

# Auto Upload Skills

将 `~/.cursor/skills/` 下的 skill 目录自动上传到 GitHub 仓库，每个 skill 作为一个独立 commit，并附上详细变更说明。

## 目标仓库

`https://github.com/backlight1212/MySkills.git`

## 使用方式

当用户提到以下任一方式时，使用本 skill：

- "上传 skill 到 GitHub"
- "sync skills"
- "上传我的 skill"
- 触发关键词：upload skills, 同步 skill, push skills

## 执行步骤

### 1. 确认前置条件

- 已安装并登录 `gh` CLI。
- 当前目录设为 `~/.cursor/skills/`。
- 目标远程仓库为 `https://github.com/backlight1212/MySkills.git`。

### 2. 获取当前 skill 列表

列出 `~/.cursor/skills/` 下所有子目录，作为待处理 skill 列表。

### 3. 初始化临时仓库

1. 在用户临时目录创建临时 git 仓库。
2. 将目标远程仓库克隆到临时目录。
3. 进入该临时目录。

### 4. 逐个 skill 检测并上传

对每个 skill 目录，执行以下流程：

1. 复制 skill 目录到临时仓库根目录。
2. 运行 `git add <skill-name>`。
3. 运行 `git status --porcelain` 检查是否有实际变更。
4. 如果输出为空，说明无变更，跳过该 skill。
5. 如果存在变更：
   - 生成 commit message：`feat: add skill <skill-name>`。
   - 生成详细的 commit body，包含：
     - 本次实际修改的文件列表
     - 各文件的主要变更类型：新增(A)、修改(M)、删除(D)
     - 可附简要描述
   - 执行 `git commit -m "..." -m "..."`。
6. 恢复临时仓库到干净状态（保留 commit 历史）。

### 5. 推送

1. 运行 `git remote -v` 确认远程地址。
2. 执行 `git push origin main`（或当前分支）。
3. 若分支不存在，按用户要求处理。

### 6. 输出结果

总结以下信息：

- 成功上传的 skill 列表及其 commit message
- 跳过的 skill 列表（无变更）
- 失败列表及原因

## 注意事项

- 必须按 skill 目录分别提交，禁止合并多个 skill 到同一 commit。
- commit message 固定格式为：`feat: add skill <skill-name>`。
- commit body 需包含实际变更的文件清单及变更类型。
- 若 git push 需要身份验证，依赖 `gh` 已登录。
- 上传前**必须**检查变更，未变更 skill 不得重复上传。
