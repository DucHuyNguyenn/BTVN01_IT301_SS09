import io
import unittest
from unittest.mock import patch

import main
from dat_coc import PreorderList, make_list, to_text


class PreorderListTests(unittest.TestCase):
    def test_sample_and_final_page(self):
        preorder_list = make_list()

        self.assertEqual(
            to_text(preorder_list),
            "KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None",
        )
        self.assertEqual(preorder_list.page(4), "4. KH104\n5. KH105")

    def test_insert_and_remove_keep_head_and_tail_consistent(self):
        preorder_list = PreorderList()
        preorder_list.insert_at(1, "KH001")
        self.assertIs(preorder_list.head, preorder_list.tail)

        preorder_list.insert_at(1, "KH002")
        preorder_list.insert_at(2, "KH003")
        preorder_list.insert_at(4, "KH004")
        self.assertEqual(
            to_text(preorder_list),
            "KH002 -> KH003 -> KH001 -> KH004 -> None",
        )
        self.assertEqual(preorder_list.tail.data, "KH004")

        self.assertEqual(preorder_list.remove_at(4).data, "KH004")
        self.assertEqual(preorder_list.tail.data, "KH001")
        preorder_list.remove_at(1)
        preorder_list.remove_at(1)
        preorder_list.remove_at(1)
        self.assertIsNone(preorder_list.head)
        self.assertIsNone(preorder_list.tail)
        self.assertEqual(len(preorder_list), 0)

    def test_invalid_positions_are_rejected(self):
        preorder_list = make_list()

        with self.assertRaises((TypeError, IndexError)):
            preorder_list.get(0)
        with self.assertRaises((TypeError, IndexError)):
            preorder_list.insert_at(7, "KH106")
        with self.assertRaises((TypeError, IndexError)):
            preorder_list.remove_at(6)

    def test_cli_continues_after_bad_input_and_checks_duplicate_first(self):
        inputs = iter(("3", "kh101", "2", "wrong", "1", "x", "5"))
        output = io.StringIO()
        with patch("builtins.input", side_effect=lambda _prompt: next(inputs)):
            with patch("sys.stdout", new=output):
                main.main()

        result = output.getvalue()
        self.assertIn("Mã khách KH101 đã tồn tại.", result)
        self.assertIn(
            "Mã khách không hợp lệ. Vui lòng nhập theo dạng KH001.",
            result,
        )
        self.assertIn("Lựa chọn không hợp lệ.", result)
        self.assertNotIn("Vị trí chèn:", result)
        self.assertIn("Đã thoát chương trình.", result)


if __name__ == "__main__":
    unittest.main()
