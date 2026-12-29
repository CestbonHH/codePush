"""命令行待办清单入口。"""

from todo import TodoList


def run():
    todos = TodoList()
    print("简易待办清单已启动，输入 help 查看指令，quit 退出。")

    while True:
        raw = input("> ").strip()
        if not raw:
            continue

        # 拆出指令名和参数，只按第一个空格切一次，保留内容里的空格
        parts = raw.split(" ", 1)
        cmd = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ""

        if cmd == "quit":
            print("已退出。")
            break
        elif cmd == "help":
            print("add <内容> | list | done <编号> | quit")
        elif cmd == "add":
            try:
                n = todos.add(arg)
                print(f"已添加第 {n} 条：{arg}")
            except ValueError as e:
                print(f"添加失败：{e}")
        elif cmd == "list":
            items = todos.list_all()
            if not items:
                print("（空）")
            for n, item in items:
                mark = "x" if item["done"] else " "
                print(f"  [{mark}] {n}. {item['text']}")
        elif cmd == "done":
            try:
                todos.done(int(arg))
                print(f"第 {arg} 条已完成")
            except (ValueError, IndexError) as e:
                print(f"操作失败：{e}")
        else:
            print(f"未知指令：{cmd}")


if __name__ == "__main__":
    run()
