import unittest
from main import travel_distance, move_to, run_program, rearrange_program

class TestMyMethods(unittest.TestCase):

    def test_distance(self):
        self.assertEqual(travel_distance('o', 'r'), 1)
        self.assertEqual(travel_distance('v', 'r'), 5)

        self.assertEqual(travel_distance('v', 'b'), 1)

        self.assertEqual(travel_distance('r', 'v'), 1)
        self.assertEqual(travel_distance('y', 'g'), 5)

        self.assertEqual(travel_distance('r', 'r'), 6)


    def test_start_and_orange(self):
        current, travel = move_to('o')
        self.assertEqual(current, 'o')
        self.assertEqual(travel, 1)

    def test_not_start(self):
        current, travel = move_to('y', 'g', 50)
        self.assertEqual(current, 'y')
        self.assertEqual(travel, 55)

    def test_program_example_1(self):
        current, travel = run_program('obbvb')
        self.assertEqual(current, 'b')
        self.assertEqual(travel, 16)

    def test_program_example_2(self):
        current, travel = run_program('roygbv')
        self.assertEqual(travel, 11)

    def test_program_example_3(self):
        current, travel = run_program('vbgyor')
        self.assertEqual(travel, 30)

    def test_program_example_4(self):
        current, travel = run_program('vvvvvv')
        self.assertEqual(travel, 35)

    def test_rearrange(self):
        self.assertEqual(rearrange_program('rybryb'), 'rrbbyy')
        self.assertEqual(rearrange_program('vrvbvg'), 'rvvvbg')

    def test_rearrange_example_1(self):
        r_program = rearrange_program('groovyyoyo')
        current, travel = run_program(r_program)
        self.assertEqual(travel, 55)

    def test_rearrange_example_2(self):
        r_program = rearrange_program('roygbvroygbvroygbv')
        current, travel = run_program(r_program)
        self.assertEqual(travel, 103)


if __name__ == '__main__':
    unittest.main()