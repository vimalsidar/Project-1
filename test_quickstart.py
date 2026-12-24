import unittest
from quickstart import check


class Examples(unittest.TestCase):
    def test_never_executes(self):
        self.assertEqual(check("```python\nraise RuntimeError()\n```"), (1, []))

    def test_location(self):
        count, errors = check("# Guide\n\n~~~py\nx = 3\nif x\n~~~")
        self.assertEqual((count, errors[0][0]), (1, 5))

    def test_literal_fences(self):
        self.assertEqual(check("````md\n```python\nbad !\n```\n````"), (0, []))

    def test_multiple(self):
        self.assertEqual(check("  ~~~Python3\n  x = 1\n  ~~~\n```py\ny = 2\n```"), (2, []))

    def test_unclosed(self):
        self.assertEqual(check("```python\nx = 1"), (0, [(1, "unclosed Python fence")]))

    def test_context(self):
        self.assertTrue(check("```python\nreturn 3\n```")[1])

    def test_skip(self):
        self.assertEqual(check("```python skip\ninvalid !\n```"), (0, []))
        self.assertEqual(check("```text\ninvalid !\n```"), (0, []))
