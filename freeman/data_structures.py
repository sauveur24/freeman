"""Custom data structure implementations."""

from typing import Generic, List, Optional, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    """A simple stack (LIFO) implementation."""

    def __init__(self) -> None:
        self._items: List[T] = []

    def push(self, item: T) -> None:
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self) -> T:
        """Pop an item from the stack."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        """Peek at the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the stack."""
        self._items.clear()


class Queue(Generic[T]):
    """A simple queue (FIFO) implementation."""

    def __init__(self) -> None:
        self._items: List[T] = []

    def enqueue(self, item: T) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> T:
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> T:
        """Peek at the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the queue."""
        self._items.clear()


class LinkedListNode(Generic[T]):
    """A node in a singly linked list."""

    def __init__(
        self, data: T, next_node: Optional["LinkedListNode[T]"] = None
    ) -> None:
        self.data = data
        self.next = next_node


class LinkedList(Generic[T]):
    """A singly linked list implementation."""

    def __init__(self) -> None:
        self.head: Optional[LinkedListNode[T]] = None
        self._size = 0

    def append(self, data: T) -> None:
        """Append data to the end of the list."""
        new_node = LinkedListNode(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data: T) -> None:
        """Prepend data to the beginning of the list."""
        new_node = LinkedListNode(data, self.head)
        self.head = new_node
        self._size += 1

    def delete(self, data: T) -> bool:
        """Delete the first occurrence of data. Returns True if found."""
        if self.head is None:
            return False
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return True
        current = self.head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data: T) -> bool:
        """Check if data exists in the list."""
        current = self.head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self) -> List[T]:
        """Convert linked list to a Python list."""
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def size(self) -> int:
        """Return the number of elements in the list."""
        return self._size

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0

    def reverse(self) -> None:
        """Reverse the linked list in place."""
        prev = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
