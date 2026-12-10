"""Linked-list operations for the CellphoneS pre-order queue."""


class Node:
    """One customer in the pre-order list."""

    def __init__(self, data):
        self.data = data
        self.next = None

    @property
    def ma_khach(self):
        return self.data


class PreorderList:
    """Singly linked customer list with head and tail pointers.

    Public positions are one-based, matching the positions shown to staff.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def get(self, position):
        """Return the node at a one-based position."""
        self._check_position(position, 1, self._size)
        current = self.head
        for _ in range(position - 1):
            current = current.next
        return current

    def contains(self, customer_id):
        current = self.head
        while current is not None:
            if current.data == customer_id:
                return True
            current = current.next
        return False

    def insert_at(self, position, customer_id):
        """Insert a customer at a one-based position and return its node."""
        self._check_position(position, 1, self._size + 1)
        node = customer_id if isinstance(customer_id, Node) else Node(customer_id)
        if node.next is not None:
            raise ValueError("Node to insert must not already link to another node.")
        if isinstance(customer_id, Node):
            current = self.head
            while current is not None:
                if current is node:
                    raise ValueError("Node is already in this list.")
                current = current.next

        if position == 1:
            node.next = self.head
            self.head = node
            if self._size == 0:
                self.tail = node
        elif position == self._size + 1:
            self.tail.next = node
            self.tail = node
        else:
            previous = self.get(position - 1)
            node.next = previous.next
            previous.next = node

        self._size += 1
        return node

    def append(self, customer_id):
        """Append a customer and return its one-based position."""
        self.insert_at(self._size + 1, customer_id)
        return self._size

    def remove_at(self, position):
        """Remove and return the node at a one-based position."""
        self._check_position(position, 1, self._size)
        if position == 1:
            removed = self.head
            self.head = removed.next
            if self._size == 1:
                self.tail = None
        else:
            previous = self.get(position - 1)
            removed = previous.next
            previous.next = removed.next
            if position == self._size:
                self.tail = previous

        removed.next = None
        self._size -= 1
        return removed

    def page(self, start_position, page_size=3):
        """Return numbered lines for up to page_size customers."""
        self._check_position(start_position, 1, self._size)
        if not isinstance(page_size, int) or page_size < 1:
            raise ValueError("page_size must be a positive integer.")

        current = self.get(start_position)
        page_text = ""
        position = start_position
        count = 0
        while current is not None and count < page_size:
            if count > 0:
                page_text += "\n"
            page_text += f"{position}. {current.data}"
            current = current.next
            position += 1
            count += 1
        return page_text

    @staticmethod
    def _check_position(position, minimum, maximum):
        if isinstance(position, bool) or not isinstance(position, int):
            raise TypeError("Position must be an integer.")
        if position < minimum or position > maximum:
            raise IndexError(
                f"Position must be between {minimum} and {maximum}."
            )


def to_text(preorder_list):
    """Render a linked list (or its head node) as an arrow-separated string."""
    current = (
        preorder_list.head
        if isinstance(preorder_list, PreorderList)
        else preorder_list
    )
    text = ""
    while current is not None:
        if text:
            text += " -> "
        text += str(current.data)
        current = current.next
    if text:
        text += " -> "
    return text + "None"


def make_list():
    """Build the sample list KH101 through KH105."""
    preorder_list = PreorderList()
    for customer_id in ("KH101", "KH102", "KH103", "KH104", "KH105"):
        preorder_list.append(customer_id)
    return preorder_list
