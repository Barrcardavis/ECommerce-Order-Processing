import unittest
from order import Order
from linked_list import SinglyLinkedList

class TestOrderLinkedList(unittest.TestCase):

    # ---------- NORMAL CASES ----------
    def test_append_multiple_orders(self):
        ll = SinglyLinkedList()
        ll.append(Order(1, "Alice", "Laptop"))
        ll.append(Order(2, "Bob", "Phone"))
        ll.append(Order(3, "Charlie", "Keyboard"))

        result = ll.display()
        self.assertEqual(len(result), 3)

    def test_reverse_multiple_orders(self):
        ll = SinglyLinkedList()
        ll.append(Order(1, "A", "Item1"))
        ll.append(Order(2, "B", "Item2"))
        ll.append(Order(3, "C", "Item3"))

        ll.reverse()
        result = ll.display()

        self.assertTrue("Order(3" in result[0])
        self.assertTrue("Order(1" in result[-1])

    def test_display_order(self):
        ll = SinglyLinkedList()
        ll.append(Order(10, "X", "Shoes"))
        ll.append(Order(20, "Y", "Hat"))

        result = ll.display()
        self.assertIn("Order(10", result[0])
        self.assertIn("Order(20", result[1])

    # ---------- EDGE CASES ----------
    def test_reverse_empty_list(self):
        ll = SinglyLinkedList()
        ll.reverse()
        self.assertIsNone(ll.head)

    def test_reverse_single_element(self):
        ll = SinglyLinkedList()
        ll.append(Order(99, "Solo", "Single Item"))
        ll.reverse()
        self.assertEqual(ll.head.order.order_id, 99)

    def test_append_then_reverse_then_append(self):
        ll = SinglyLinkedList()
        ll.append(Order(1, "A", "Item1"))
        ll.reverse()
        ll.append(Order(2, "B", "Item2"))

        result = ll.display()
        self.assertEqual(len(result), 2)

if __name__ == "__main__":
    unittest.main()
