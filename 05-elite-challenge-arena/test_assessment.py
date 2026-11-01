"""Automated Test Runner for the Elite Beginner Challenge Capstone Assessment."""

import ast
import importlib.util
import inspect
from pathlib import Path
import sys
import unittest

DIR = Path(__file__).resolve().parent


def load_module(name: str, filename: str):
    if name in sys.modules:
        return sys.modules[name]
    file_path = DIR / filename
    spec = importlib.util.spec_from_file_location(name, str(file_path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestQuest1Recursion(unittest.TestCase):
    """Verifies implementations in quest-1-recursion.py."""

    def setUp(self):
        self.q1 = load_module("quest_1_recursion", "quest-1-recursion.py")

    def test_total_safe_positive_and_zero(self):
        self.assertEqual(self.q1.total_safe(4), 10)
        self.assertEqual(self.q1.total_safe(1), 1)
        self.assertEqual(self.q1.total_safe(0), 0)

    def test_total_safe_negative_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.q1.total_safe(-1)
        with self.assertRaises(ValueError):
            self.q1.total_safe(-10)

    def test_total_safe_non_integer_raises_type_error(self):
        with self.assertRaises(TypeError):
            self.q1.total_safe("4")
        with self.assertRaises(TypeError):
            self.q1.total_safe(4.5)
        with self.assertRaises(TypeError):
            self.q1.total_safe(True)

    def test_countdown_sum_values(self):
        self.assertEqual(self.q1.countdown_sum(5), 9)   # 5 + 3 + 1
        self.assertEqual(self.q1.countdown_sum(4), 4)   # 3 + 1
        self.assertEqual(self.q1.countdown_sum(1), 1)
        self.assertEqual(self.q1.countdown_sum(0), 0)
        self.assertEqual(self.q1.countdown_sum(-5), 0)

    def test_countdown_sum_ast_constraints(self):
        source = inspect.getsource(self.q1.countdown_sum)
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, (ast.For, ast.While)):
                self.fail("countdown_sum must not use iterative loops ('for' or 'while')!")
            if isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
                self.fail("countdown_sum must not use comprehensions or generator expressions!")
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in ("sum", "count"):
                    self.fail(f"countdown_sum must not use built-in helper '{node.func.id}()'!")


class TestQuest3HashMap(unittest.TestCase):
    """Verifies SeparateChainingHashMap in quest-3-hash-map.py."""

    def setUp(self):
        self.q3 = load_module("quest_3_hash_map", "quest-3-hash-map.py")
        self.map = self.q3.SeparateChainingHashMap()

    def test_no_dict_or_set_in_source(self):
        source = inspect.getsource(self.q3.SeparateChainingHashMap)
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, (ast.Dict, ast.Set)):
                self.fail("SeparateChainingHashMap must not use literal dicts `{}` or sets `{x}`!")
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in ("dict", "set"):
                    self.fail("SeparateChainingHashMap must not call dict() or set() constructor!")

    def test_put_and_get_basic(self):
        self.map.put("name", "Antigravity")
        self.assertEqual(self.map.get("name"), "Antigravity")
        self.assertIsNone(self.map.get("missing_key"))

    def test_put_and_get_collisions(self):
        # 'cat' and 'act' collide in ASCII sum % 7
        self.map.put("cat", "feline")
        self.map.put("act", "theater")
        self.assertEqual(self.map.get("cat"), "feline")
        self.assertEqual(self.map.get("act"), "theater")

    def test_put_updates_existing_key(self):
        self.map.put("key", 100)
        self.map.put("key", 200)
        self.assertEqual(self.map.get("key"), 200)
        # Bucket count should not have grown duplicate items
        h = self.map._hash("key")
        matching = [pair for pair in self.map.buckets[h] if pair[0] == "key"]
        self.assertEqual(len(matching), 1, "put() must update key in-place, not duplicate entries!")

    def test_delete(self):
        self.map.put("cat", "feline")
        self.map.put("act", "theater")
        self.assertTrue(self.map.delete("cat"))
        self.assertIsNone(self.map.get("cat"))
        self.assertEqual(self.map.get("act"), "theater")
        self.assertFalse(self.map.delete("cat"))
        self.assertFalse(self.map.delete("nonexistent"))


class TestQuest4Decorators(unittest.TestCase):
    """Verifies fixed_logger and count_calls in quest-4-decorators.py."""

    def setUp(self):
        self.q4 = load_module("quest_4_decorators", "quest-4-decorators.py")

    def test_fixed_logger_preserves_return_value(self):
        @self.q4.fixed_logger
        def add(a, b):
            return a + b

        result = add(10, 20)
        self.assertEqual(result, 30, "fixed_logger must return the inner function result!")

    def test_count_calls_tracks_and_preserves_output(self):
        @self.q4.count_calls
        def square(n):
            return n * n

        self.assertEqual(square.calls, 0)
        self.assertEqual(square(3), 9)
        self.assertEqual(square.calls, 1)
        self.assertEqual(square(4), 16)
        self.assertEqual(square.calls, 2)
        self.assertEqual(square(5), 25)
        self.assertEqual(square.calls, 3)

    def test_count_calls_supports_args_and_kwargs(self):
        @self.q4.count_calls
        def greet(name, greeting="Hello"):
            return f"{greeting}, {name}!"

        self.assertEqual(greet("Alice"), "Hello, Alice!")
        self.assertEqual(greet("Bob", greeting="Hi"), "Hi, Bob!")
        self.assertEqual(greet.calls, 2)


if __name__ == "__main__":
    unittest.main()
