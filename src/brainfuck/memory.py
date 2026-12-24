class Memory:
    class Node:
        prev: Memory.Node|None = None
        next: Memory.Node|None = None
        value: int = 0

        def __init__(self, value: int = 0) -> None:
            self.value = value
            self.prev = None
            self.next = None
            return

    length : int = 0
    pointer : Memory.Node
    pointer_index : int = 0
    left_node : Memory.Node
    right_node : Memory.Node
    max_length : int|None = None
    max_number : int|None = None
    error_handring = "raise"  # "raise" or "skip" or "force"

    def __init__(self, max_length: int|None = None,
                max_number: int|None = None,
                error_handring: str = "raise"
                ) -> None:
        self.max_length = max_length
        self.max_number = max_number
        if error_handring in ["raise", "skip", "force"]:
            self.error_handring = error_handring
        else:
            raise ValueError("error_handring must be 'raise', 'skip' or 'force'")

        self.pointer = Memory.Node()
        self.pointer_index = 0
        self.left_node = self.pointer
        self.right_node = self.pointer
        self.length = 1
        return

    def add(self, n: int) -> int:
        """現在のポインタにnを加える。足して0を下回る場合はエラーの設定に従って動作する。
        返り値は加算後の値。"""
        if n + self.pointer.value >= 0:
            if self.max_number is not None and n + self.pointer.value > self.max_number:
                if self.error_handring == "raise":
                    raise ValueError("Memory value exceeded max_number")
                elif self.error_handring == "skip":
                    return self.pointer.value
                elif self.error_handring == "force":
                    pass
            self.pointer.value += n
            return self.pointer.value

        if self.error_handring == "raise":
            raise ValueError("Memory value cannot be negative")
        elif self.error_handring == "skip":
            return self.pointer.value
        elif self.error_handring == "force":
            self.pointer.value += n
            return self.pointer.value

        return self.pointer.value

    def sub(self, n: int) -> int:
        """現在のポインタからnを引く。引いて0を下回る場合はエラーの設定に従って動作する。
        返り値は減算後の値。"""
        return self.add(-n)

    def increment(self) -> int:
        """現在のポインタの値を1増やす。返り値は増加後の値。"""
        return self.add(1)

    def decrement(self) -> int:
        """現在のポインタの値を1減らす。返り値は減少後の値。"""
        return self.sub(1)

    def move_right(self) -> None:
        """ポインタを右に1つ移動する。"""
        if self.pointer.next is None:
            if self.max_length is not None and self.length >= self.max_length:
                if self.error_handring == "raise":
                    raise ValueError("Memory length exceeded max_length")
                elif self.error_handring == "skip":
                    return
                elif self.error_handring == "force":
                    pass
            new_node = Memory.Node()
            new_node.prev = self.pointer
            self.pointer.next = new_node
            self.pointer = new_node
            self.pointer_index += 1
            self.right_node = new_node
            self.length += 1
            return
        else:
            self.pointer = self.pointer.next
            self.pointer_index += 1
            return

    def move_left(self) -> None:
        """ポインタを左に1つ移動する。"""
        if self.pointer.prev is None:
            if self.error_handring == "raise":
                raise ValueError("Memory length exceeded max_length")
            elif self.error_handring == "skip":
                return
            elif self.error_handring == "force":
                new_node = Memory.Node()
                new_node.next = self.pointer
                self.pointer.prev = new_node
                self.pointer = new_node
                self.pointer_index -= 1
                self.left_node = new_node
                self.length += 1
                return
        else:
            self.pointer = self.pointer.prev
            self.pointer_index -= 1
            return

    def move(self, direction: int) -> None:
        """ポインタをdirectionの値だけ移動する。正の値なら右に、負の値なら左に移動する。"""
        if direction > 0:
            for _ in range(direction):
                self.move_right()
        elif direction < 0:
            for _ in range(-direction):
                self.move_left()

    def __str__(self) -> str:
        """メモリの状態を文字列で返す。"""
        result = []
        current_node = self.left_node
        while current_node is not None:
            if current_node == self.pointer:
                result.append(f"[{current_node.value}]")
            else:
                result.append(str(current_node.value))
            current_node = current_node.next
        return ",".join(result)

    def memory_list(self) -> tuple[list[int], int]:
        """メモリの状態を返す。return (memory_list, pointer_index)"""
        result = []
        current_node = self.left_node
        while current_node is not None:
            result.append(current_node.value)
            current_node = current_node.next
        return (result, self.pointer_index)
