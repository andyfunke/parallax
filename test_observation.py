from itertools import product
import unittest
from parallax import Circuit, CONTROLLER, Epoch


class Logic(unittest.TestCase):
    def test_controller(self):
        for bits in product((False, True), repeat=6):
            facts = dict(zip(("Z", "K", "O", "V", "S", "actual"), bits))
            out, fired = Circuit(CONTROLLER, facts).update({})
            self.assertEqual(fired, ())
            self.assertEqual(out, dict(converged=all(bits[:3]), ascend=all(bits[:5]),
                                       premature=bits[-1] and not all(bits[:5])))

    def test_all_transitions(self):
        shared = ("and", "A", ("or", "B", "C"))
        rules = {"x": shared, "y": ("or", ("and", ("or", "C", "B"), "A"), "D"),
                 "z": ("not", "A"), "w": ("and", "D", "D")}
        rows = [dict(zip("ABCD", row)) for row in product((False, True), repeat=4)]
        for x, y in product(rows, repeat=2):
            c = Circuit(rules, x)
            self.assertEqual(c.size, 4)
            out, fired = c.update({k: v for k, v in y.items() if v != x[k]})
            a, b, d_c, d = y.values()
            truth = (a and b) or (a and d_c)
            self.assertEqual(out, dict(x=truth, y=truth or d, z=not a, w=d))
            self.assertEqual(out, Circuit(rules, y).update({})[0])
            self.assertEqual(tuple(sorted(set(fired))), fired)
            if all(x[k] == y[k] for k in "ABC"):
                self.assertEqual(fired, () if x == y else (2,))

    def test_invalid(self):
        c = Circuit({"f": "a"}, {"a": False})
        for delta in ({"a": True, "b": False}, {"a": 1}):
            with self.assertRaises(ValueError):
                c.update(delta)
            self.assertFalse(c.update({})[0]["f"])
        with self.assertRaises(ValueError):
            Circuit({"f": ["and", "a"]}, {"a": True})


class Tunnel(unittest.TestCase):
    def setUp(self):
        self.e = Epoch("e", "r", {"a": (None, "A"), "b": ("a", "B"), "c": ("a", "C")})
        self.begin("a")
        self.e.seal()

    def step(self, key, action, **kw):
        self.e.observe("e", "r", key, key.upper(), action, **kw)

    def begin(self, key):
        self.step(key, "send")
        self.step(key, "start")

    def finish(self, key, passed=True):
        self.step(key, "finish", passed=passed, evidence="read-" + key)
        self.assertFalse(self.e.report()["ascend"])
        self.step(key, "ack")

    def test_overlap(self):
        self.step("b", "send")
        self.begin("c")
        self.finish("c")
        self.assertEqual(self.e.report()["states"]["b"], "in_flight")
        self.assertTrue(self.e.report(actual=True)["premature"])
        self.step("b", "start")
        self.finish("b")
        self.finish("a")
        self.assertTrue(self.e.report()["ascend"])
        self.assertEqual(len(self.e.events), 12)
        self.e.invalidate()
        self.assertFalse(self.e.report()["ascend"])

    def test_remote_veto(self):
        for k in "bc":
            self.begin(k)
            self.finish(k, k == "c")
        self.finish("a")
        self.assertTrue(self.e.report()["converged"])
        self.assertFalse(self.e.report()["ascend"])

    def test_missing(self):
        with self.assertRaises(ValueError):
            self.finish("a")
        self.assertFalse(self.e.report()["ascend"])

    def test_conflicts(self):
        for rc, node, action in [("old", "B", "send"), ("r", "C", "send"),
                                 ("r", "B", "ack"), ("r", "B", "send")]:
            e = Epoch("e", "r", {"b": (None, "B")})
            e.observe("e", "r", "b", "B", "send")
            with self.assertRaises(ValueError):
                e.observe("e", rc, "b", node, action)
            self.assertFalse(e.report()["ascend"])
        for plan in ({}, {"a": ("a", "A")}, {"a": ("b", "A")}):
            with self.assertRaises(ValueError):
                Epoch("e", "r", plan)
