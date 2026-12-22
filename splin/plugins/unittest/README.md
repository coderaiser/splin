# unittest

## apply-assert-equal

Python 3.12 removed the old names.

### ❌ Incorrect

```py
class A(TestCase):
    def test(self):
        self.assertEquals(1, 1)
        self.assert_(a)
```

### ✅ Correct

```py
class A(TestCase):
    def test(self):
        self.assertEqual(1, 1)
        self.assertTrue(a)
```
