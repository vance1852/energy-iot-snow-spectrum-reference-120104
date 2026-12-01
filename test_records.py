import unittest
from read_input import read_input


class RecordsTest(unittest.TestCase):
    def test_scene_inputs(self):
        '旧参考雪从清扫意向以后才实际消失。'
        _, r = read_input()
        self.assertLess(r['events'][3]['tick'],r['events'][6]['tick'])
        self.assertEqual(r['events'][4]['state'],'snow')
        self.assertLess(r['events'][8]['span'][1],r['events'][9]['tick'])
