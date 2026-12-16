
"""
Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng khách chờ cắt tóc của salon GlowHair.

Khách đến trước được cắt tóc trước. Mỗi phần tử trong hàng là mã khách (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        # HOAN_THIEN
        node_moi = Node(value)

        if self.head is None:
            self.head = node_moi
            self.tail = node_moi
        else:
            self.tail.next = node_moi
            self.tail = node_moi

        self._size += 1

    def dequeue(self):
        # HOAN_THIEN
        if self.head is None:
            raise IndexError("hàng đợi rỗng")

        gia_tri = self.head.value
        self.head = self.head.next
        self._size -= 1

        if self.head is None:
            self.tail = None

        return gia_tri

    def size(self):
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        # PHA_2
        current = self.head
        truoc = None

        while current is not None:
            if current.value == value:
                if truoc is None:
                    self.head = current.next
                else:
                    truoc.next = current.next

                if current == self.tail:
                    self.tail = truoc

                self._size -= 1

                if self.head is None:
                    self.tail = None

                return True

            truoc = current
            current = current.next

        return False
