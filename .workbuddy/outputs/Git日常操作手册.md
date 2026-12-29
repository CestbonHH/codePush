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
git branch          # 带 * 的就是当前分支
```

> **为什么先 pull 再建分支？** 如果同事已经往 main 推了新提交，你没拉就分叉，后面合并容易撞车。先同步再分叉，是最省事的习惯。

---

## 第 2 步：修改、暂存与提交

现在你站在功能分支上，可以随便改代码了。来走一遍完整流程：

```bash
# 1) 先看当前工作区状态：哪些文件改了、哪些没被跟踪
git status

# 2) 动手改文件（用编辑器打开 todo.py 加个 delete 方法，或改 README.md 都行）
#    改完再 status 一次，能看到文件变成红色「已修改」

# 3) 把要提交的变化放进暂存区
git add todo.py              # 只暂存某一个文件
git add .                    # 或者一次性暂存全部变化

# 4) 提交：给这次改动拍个快照，存进分支历史
git commit -m "feat: 支持删除待办"
```

提交信息有个约定俗成的写法，`feat:` 表新功能、`fix:` 表修 bug、`docs:` 表改文档，一眼能看出这次干了啥。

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
```

推完去 GitHub 网页，点分支切换下拉框，能看到 `feature/add-delete` 这条新分支，点进去能看到你刚提交的文件和提交说明，就成功了。

之后这条分支再有新提交，直接敲：

```bash
git push
```

---

## 速查表

| 你想做的事 | 命令 |
| --- | --- |
| 看当前状态 | `git status` |
| 看分支 / 切换分支 | `git branch` / `git checkout <分支名>` |
| 从当前分支新建并切换 | `git checkout -b <分支名>` |
| 拉最新代码 | `git pull origin main` |
| 暂存文件 | `git add <文件>` 或 `git add .` |
| 提交 | `git commit -m "说明"` |
| 推送分支 | `git push -u origin <分支名>` |
| 看提交历史 | `git log --oneline` |
| 看未暂存改动 | `git diff` |

## 一句话记住整个流程

> `git pull` → `git checkout -b` → 改代码 → `git add` → `git commit` → `git push`。

顺序别反，main 别动，遇到冲突先 `git status` 看清楚再处理，基本就不会出乱子。
