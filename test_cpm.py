import unittest, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from cpm import Task, schedule

def net():
    return [Task("A","Mobilise",3), Task("B","Foundations",5,["A"]),
            Task("C","Steelwork",4,["B"]), Task("D","Fit-out",6,["B"]),
            Task("E","Commissioning",2,["C","D"])]
class TestCPM(unittest.TestCase):
    def test_duration(self):
        self.assertEqual(schedule(net()).project_duration, 16)
    def test_critical_path(self):
        self.assertEqual(schedule(net()).critical_path, ["A","B","D","E"])
    def test_float_on_noncritical(self):
        rows = {r["id"]: r for r in schedule(net()).rows}
        self.assertEqual(rows["C"]["float"], 2)
    def test_cycle_rejected(self):
        with self.assertRaises(ValueError):
            schedule([Task("A","a",1,["B"]), Task("B","b",1,["A"])])
if __name__ == "__main__":
    unittest.main()
