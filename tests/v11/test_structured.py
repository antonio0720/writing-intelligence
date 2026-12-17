"""Integration tests for the local Python and arithmetic review paths."""
import ast
import unittest

from studio.structured import math_review, rewrite_comments


class Comments(unittest.TestCase):
    def test_replay(self):
        source = ('# In order to utilize this.\r\n'
                  'café = "# utilize"  # Prior to loading.\r\n'
                  'print(café)\r\n')
        report = rewrite_comments(source)
        draft = report["draft"]
        self.assertEqual(draft, '# To use this.\r\ncafé = "# utilize"  # Before loading.\r\nprint(café)\r\n')
        self.assertEqual(ast.dump(ast.parse(source)), ast.dump(ast.parse(draft)))
        self.assertEqual(report["language"], "python")
        self.assertTrue(report["ast_unchanged"] and report["code_tokens_unchanged"])
        for edit in reversed(report["edits"]):
            a, b = edit["start"], edit["end"]
            self.assertEqual(source[a:b], edit["original"])
            source = source[:a] + edit["replacement"] + source[b:]
        self.assertEqual(draft, source)
        self.assertEqual(rewrite_comments(draft)["status"], "UNCHANGED")

    def test_protected(self):
        text = ('#!/usr/bin/env python3\n# coding: utf-8\n'
                '"""Example\n# utilize\n"""\n'
                'name = f"# utilize {1}"  # noqa: utilize\n'
                'x = 1  # type: ignore  # utilize\n'
                '# pragma: utilize\n# fmt: utilize\n# pylint: utilize\n'
                '# ~~~\n# utilize\n# ~~~\n# "utilize"\n')
        self.assertEqual(rewrite_comments(text)["draft"], text)

    def test_invalid(self):
        for source in ("def test(", "  ", "-" * 10000 + "1", "x=1\n" * 70000):
            with self.assertRaises(ValueError):
                rewrite_comments(source)

    def test_no_execution(self):
        source = "raise AssertionError()  # Utilize caution"
        self.assertEqual(rewrite_comments(source)["draft"], "raise AssertionError()  # Use caution")


class Arithmetic(unittest.TestCase):
    def test_precedence_and_exactness(self):
        for expr, result in [("0.1 + 0.2", "3/10"), ("(-3 + 7) * +4", "16"),
                             ("-2 ** 2", "-4"), ("2 ** -3", "1/8"),
                             ("-5 // 2", "-3"), ("-5 % 2", "1"), ("1 / 3", "1/3")]:
            with self.subTest(expr=expr):
                entry = math_review(expr)["expressions"][0]
                self.assertEqual(entry["result"], result)
                self.assertIn("BinOp", entry["parsed"])

    def test_regions(self):
        text = "π $ 3 + 4 $ and $$\n 9 / 4 \n$$"
        entries = math_review(text)["expressions"]
        self.assertEqual([e["result"] for e in entries], ["7", "9/4"])
        for e in entries:
            self.assertEqual(e["expression"], text[e["start"]:e["end"]])

    def test_reject(self):
        for expr in ("", "x", "True", "2^3", "3e1000", "2<<3", "2()", "1,2", "1/0",
                     "().__class__", "1 # comment", "2 ** 0.5", "2**33", "(2**32)**32",
                     "2**2**32", "9" * 65, "+" * 130 + "3", "3+" * 500 + "2",
                     "$1$ and $2/0$", "$1$$", "$1", "$$ $$", "$1$ " * 65):
            with self.subTest(expr=expr), self.assertRaises(ValueError):
                math_review(expr)
