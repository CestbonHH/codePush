"""待办清单核心逻辑：增、查、完成。"""


class TodoList:
    def __init__(self):
        # 每条待办是一个 dict：{"text": 内容, "done": 是否完成}
        self._items = []

    def add(self, text):
        """新增一条待办，返回它的编号（从 1 开始）。"""
        text = text.strip()
        if not text:
            raise ValueError("待办内容不能为空")
        self._items.append({"text": text, "done": False})
        return len(self._items)

    def list_all(self):
        """返回全部待办（带编号和状态）。"""
        return list(enumerate(self._items, start=1))

    def done(self, index):
        """把指定编号的待办标记为已完成。"""
        if index < 1 or index > len(self._items):
            raise IndexError("编号不存在")
        self._items[index - 1]["done"] = True
