PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def get(self, index):
        if type(index) is not int or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        pos = 0
        while current is not None and pos < index:
            current = current.next
            pos += 1
        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return current.value

    def insert_at(self, index, value):
        if type(index) is not int or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            node = Node(value, self.head)
            self.head = node
            if self.tail is None:
                self.tail = node
            return
        prev = self.head
        pos = 0
        while prev is not None and pos < index - 1:
            prev = prev.next
            pos += 1
        if prev is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        node = Node(value, prev.next)
        prev.next = node
        if prev is self.tail:
            self.tail = node

    def remove_at(self, index):
        if type(index) is not int or index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            value = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return value
        prev = self.head
        pos = 0
        while prev is not None and pos < index - 1:
            prev = prev.next
            pos += 1
        if prev is None or prev.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        target = prev.next
        prev.next = target.next
        if target is self.tail:
            self.tail = prev
        return target.value


def make_list():
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    if not isinstance(text, str):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    code = text.strip().upper()
    if len(code) != 5 or code[:2] != "KH" or not code[2:].isascii() or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    if isinstance(text, bool):
        raise ValueError("Vị trí phải là số nguyên")
    try:
        if isinstance(text, str):
            pos = int(text.strip())
        elif isinstance(text, int):
            pos = text
        else:
            raise ValueError
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")
    if pos < 1 or pos > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return pos


def deposit(customers, text):
    code = check_code(customers, text)
    customers.add_last(code)
    return (code, customers.count())


def prioritize(customers, text, position_text):
    code = check_code(customers, text)
    pos = parse_position(position_text, customers.count() + 1)
    customers.insert_at(pos - 1, code)
    return (code, pos)


def cancel_at(customers, position_text):
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    pos = parse_position(position_text, total)
    code = customers.remove_at(pos - 1)
    return (code, pos)


def page(customers, start_text):
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    start = parse_position(start_text, total)
    current = customers.head
    index = 0
    while current is not None and index < start - 1:
        current = current.next
        index += 1
    result = []
    pos = start
    while current is not None and len(result) < PAGE_SIZE:
        result.append((pos, current.value))
        current = current.next
        pos += 1
    return result
