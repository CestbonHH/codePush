# Git 日常操作手册（codePush 练习场）

> 本目录 `D:\VScodeProject\GitHubcodePush` 里已经放好一个能直接跑的命令行待办清单，作为主分支代码。
> 从 `git init` 到 `git push`，所有命令都留给你亲手敲。下面按顺序照做即可。

先记住一件事：Git 里代码待的地方分三个——**工作区**（你电脑上能看到的文件）、**暂存区**（`git add` 之后的待提交区）、**仓库区**（`git commit` 之后真正存下来的历史）。下面每一步，都是在搬运代码穿过这三个区。

---

## 第 0 步：初始化本地仓库，把主项目推上 main

现在项目文件夹还是"裸"的，没被 Git 管起来。先把它变成仓库，再把这份主代码推到远程当基线。

```bash
# 进入项目目录
cd /d/VScodeProject/GitHubcodePush

# 初始化仓库，并直接把默认分支命名为 main
git init -b main

# 把当前目录所有文件交给 Git 跟踪（.gitignore 里列的会自动跳过）
git add .

# 提交，形成第一条历史记录；引号里是本次提交说明
git commit -m "init: 搭建命令行待办清单主项目"

# 关联远程仓库，origin 是给这个远程起的名字，之后都用 origin 指代它
git remote add origin https://github.com/CestbonHH/codePush.git

# 第一次推送 main 到远程，-u 把本地 main 和远程 main 绑定，以后直接 git push 就行
git push -u origin main
```

做完去浏览器刷新 `https://github.com/CestbonHH/codePush`，能看到 `README.md`、`main.py`、`todo.py` 这几个文件，就说明主分支基线搭好了。

> **卡住怎么办？** 如果 `git push` 停在让你输入用户名密码：GitHub 早就不用账号密码了，要用 **Personal Access Token（个人访问令牌）**。在 GitHub → 右上角头像 → Settings → Developer settings → Personal access tokens → Tokens (classic) 生成一个勾了 `repo` 权限的 token，在提示输密码时把它粘贴进去。想以后免输，执行一次 `git config --global credential.helper manager`，让 Windows 帮你记住。

---

## 第 1 步：同步主分支并创建功能分支

规矩：**永远不要在 main 上直接改代码**。接到新需求，先切回 main 拉最新，再开一条功能分支干活。

```bash
# 切回主分支
git checkout main

# 拉取远程 main 的最新代码，保证你是在最新基线上开工
git pull origin main

# 从当前 main 分出一条功能分支并立刻切过去
# 分支名按习惯起：feature/功能名、fix/修复名
git checkout -b feature/add-delete
```

这里我给的例子是「新增删除待办功能」，你也可以换成自己想练的名字，比如 `feature/export-todo`。

检查一下自己在哪条分支：

```bash
git branch                 # 带 * 的就是当前分支
git branch --show-current  # 只打印当前分支名（注意是 --show-current，只有一个连字符）
```

> **为什么先 pull 再建分支？** 如果同事已经往 main 推了新提交，你没拉就分叉，后面合并容易撞车。先同步再分叉，是最省事的习惯。

---

## 第 2 步：修改、暂存与提交

现在你站在功能分支上，可以随便改代码了。来走一遍完整流程：

```bash
# 1) 先看当前工作区状态：哪些文件改了、哪些没被跟踪
git status

# 2) 动手改文件：改代码、改 README，或者干脆新建几个 .md 文档都算「改动」
#    改完再 status 一次：改过的文件显示红色「已修改」，新建的文件显示红色「未跟踪」
#    新建文件是 Git 里另一种常见状态，正好一并练到

# 3) 把要提交的变化放进暂存区
git add todo.py              # 只暂存某一个文件
git add .                    # 或者一次性暂存全部变化（含新建文件）

# 4) 提交：给这次改动拍个快照，存进分支历史
git commit -m "feat: 支持删除待办"
```

只加文档、没动功能时，用 `docs:` 开头即可，比如 `git commit -m "docs: 学习 github 第一天"`。提交信息有个约定俗成的写法，`feat:` 表新功能、`fix:` 表修 bug、`docs:` 表改文档，一眼能看出这次干了啥。

想看看到底改了哪些行，用这两个：

```bash
git diff            # 看工作区还没暂存的改动
git diff --cached   # 看已经暂存、准备提交的改动
```

查看提交历史：

```bash
git log --oneline   # 一行一条，简洁
```

> **常见坑**：`git commit` 之前忘了 `git add`，会提示"没有暂存的改动"。改动必须先 `add` 进暂存区，`commit` 才认。

---

## 第 3 步：推送分支到远程

本地提交还只在你电脑上，得推到 GitHub 别人才能看到。

```bash
# 第一次推这条分支要带 -u，建立本地分支与远程分支的追踪关系
git push -u origin feature/add-delete

# 更省心的写法：用 HEAD 指代「当前所在分支」，不用手打分支名，杜绝拼错
git push -u origin HEAD
```

推完去 GitHub 网页，点分支切换下拉框，能看到 `feature/add-delete` 这条新分支，点进去能看到你刚提交的文件和提交说明，就成功了。

> **实战踩坑：`error: src refspec ... does not match any`**
> 这句的意思是「本地找不到你写的这条分支」。绝大多数情况是**分支名敲错了**——比如把 `delete` 拼成 `detele`，或把 `--show-current` 写成 `--show--current`。Git 对分支名一个字母都不容错。
> 排查顺序：先 `git branch --show-current` 看真实分支名，再逐字重敲；或者直接 `git push -u origin HEAD` 让 Git 自己认当前分支，绕开手打。另一种少见原因是这条分支还没 `commit` 过（空分支没有可推的引用），先提交再推即可。

之后这条分支再有新提交，直接敲：

```bash
git push
```

---

## 第 4 步：创建 Pull Request（PR）

PR 是「请求把功能分支合并进 main」的正式申请，也是团队做代码审查的入口。分支推上去之后，去 GitHub 网页操作即可（本机没装 `gh` CLI，网页版完全够用）：

1. 打开 `https://github.com/CestbonHH/codePush` → 顶部 `Pull requests` → `New pull request`。
2. **源分支（compare）** 选 `feature/add-delete`，**目标分支（base）** 选 `main`。
3. 填标题和描述：写清**变更摘要**（这次加了什么）、**解决的问题**；如果关联了 Issue，描述里写 `Closes #编号` 会自动关联并关闭它。
4. 如果改动还没做完、只想早点听反馈，点 `Compare & pull request` 旁的 **Draft** 下拉，标成草稿 PR，之后准备好再 `Ready for review`。
5. 点 `Create pull request` 完成。

> 提醒：PR 建得出来，前提是远程已经有 `feature/add-delete` 这条分支（第 3 步 push 成功）。

---

## 第 5 步：代码审查与 CI 检查

PR 创建后，理想流程是「同事留评论 + CI 自动跑测试/构建，全绿才允许合并」。但这个仓库是**单人练习场**：`Actions` 里目前 **0 条工作流**，也没有其他 reviewer，所以「等审查通过、等检查变绿」在这里不会凭空发生。想真体验，自己把这两样补上：

**① 造一个能跑出绿勾的最小 CI**

在项目根目录新建 `.github/workflows/ci.yml`（目录要手动建），内容如下：

```yaml
name: CI

on:
  push:
  pull_request:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.13'
      - name: 语法检查
        run: python -m compileall -q .
      - name: 冒烟测试
        run: printf 'add 测试\nlist\nquit\n' | python main.py
```

提交并推送这个文件（照第 2、3 步走：`git add .` → `git commit -m "ci: 添加最小检查"` → `git push`），然后到 GitHub 的 `Actions` 标签就能看到它跑起来，成功后是一条绿色对勾。之后每次 push 或建 PR 都会自动触发。

**② 走一遍审查动作**

PR 页面 → `Conversation` 里给自己留一条 comment，或点 `Files changed` 对某一行发起 review comment，再 `Approve`，把「审查 → 通过」这个动作亲手过一遍。

> 真实团队里，「审查通过 + CI 全绿」通常由分支保护规则强制卡住，缺一不可合并；个人仓库可到 Settings → Branches 里加保护规则体验这套门禁。

---

## 第 6 步：合并与清理

审查和 CI 都过关后，在 PR 页面底部点 `Merge pull request`，选合并方式：

| 合并方式 | 效果 | 适用 |
| --- | --- | --- |
| **Squash and merge** | 把分支上多个提交压成 1 个，main 历史线性整洁 | 功能分支提交零碎时最常用 |
| **Create a merge commit** | 保留完整分支与合并轨迹 | 需要追溯分支历史时 |
| **Rebase and merge** | 把提交逐个接到 main 顶端，不产生合并节点 | 追求干净线性历史 |

合并后 GitHub 会提示删除源分支，点 `Delete branch` 清理；本地也顺手删掉已合并的分支：

```bash
git checkout main        # 先切回 main
git pull origin main     # 拉下刚合并的结果
git branch -d feature/add-delete   # 删除本地已合并分支（-D 是强制删未合并的）
```

至此，一次完整的「同步 → 建分支 → 改存提 → 推送 → PR → 审查/CI → 合并清理」协作闭环就走完了。

---

## 附录：VSCode 可视化界面操作（不敲命令版）

上面 1–6 步都是命令行写法；VSCode 左侧「源代码管理」面板已把它们做成了按钮，点鼠标即可，而且**不用手打分支名**，能绕开拼错分支的坑。

**先看懂两个 `···` 的区别**（这是最容易点混的地方）：

| 位置 | 管什么 | 有没有拉取/推送 |
| --- | --- | --- |
| **存储库**行的 `···`（`GitHubcodePush  feature/add-delete  ⟳  ···` 最右边） | 仓库级操作 | ✅ 拉取、推送都在这 |
| **更改**行的 `···` | 文件级操作：暂存、丢弃改动、储藏等 | ❌ 没有拉取/推送 |

**操作顺序**（对应上面第 1–3 步）：

1. **提交**：先在「消息」框填说明，点蓝色「提交」按钮（自动暂存全部改动再提交，等于 `git add .` + `git commit`）。
   > 分支名后带星号 `*`（如 `feature/add-delete*`）表示有未提交改动，**必须先提交、星号消失，推送才带得上这些改动**。
2. **拉取 / 推送**：点**存储库**行的 `···`，菜单里按需选：
   - `拉取` = `git pull`
   - `推送` = `git push`
   - `拉取，推送` = 同步（拉 + 推一起做）
   - `抓取` = `git fetch`（只看远程更新、不合并）
3. **更省事的入口**：左下角蓝色状态栏的同步图标 `⇅`，一键「拉取 + 推送」，平时用它最方便。

首次推送功能分支时，VSCode 会问是否「发布分支（Publish Branch）」，点确定即可——背后就是 `git push -u origin HEAD`，自动把分支建到远程并绑定，无需手打分支名。

**命令 ↔ 按钮对照：**

| 命令行 | VSCode 里点哪 |
| --- | --- |
| `git add .` + `git commit` | 填消息 → 蓝色「提交」 |
| `git pull` | 存储库 `···` → 拉取，或状态栏 `⇅` |
| `git push -u origin HEAD` | 存储库 `···` → 推送（首次确认发布分支） |
| `git pull` + `git push` | 状态栏 `⇅` 同步 |

---

## 速查表

| 你想做的事 | 命令 |
| --- | --- |
| 看当前状态 | `git status` |
| 看分支 / 切换分支 | `git branch` / `git checkout <分支名>` |
| 只看当前分支名 | `git branch --show-current` |
| 从当前分支新建并切换 | `git checkout -b <分支名>` |
| 拉最新代码 | `git pull origin main` |
| 暂存文件 | `git add <文件>` 或 `git add .` |
| 提交 | `git commit -m "说明"` |
| 推送分支 | `git push -u origin <分支名>`，或 `git push -u origin HEAD` |
| 看提交历史 | `git log --oneline` |
| 看未暂存改动 | `git diff` |
| 删除已合并的本地分支 | `git branch -d <分支名>` |

## 一句话记住整个流程

- **`M`**：Modified，已修改
- **`U`**：Untracked，未跟踪（新文件，还没加入 Git）
- **`A`**：Added，已添加到暂存区的新文件
- **`D`**：Deleted，已删除
- **`R`**：Renamed，已重命名

> `git pull` → `git checkout -b` → 改代码/建文件 → `git add` → `git commit` → `git push` → 网页建 PR → 审查/CI → 合并删分支。

顺序别反，main 别动，遇到冲突先 `git status` 看清楚再处理，基本就不会出乱子。
