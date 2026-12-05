import unittest
from squares import *

from main import string_to_grid, has_square, count_squares

class TestMyMethods(unittest.TestCase):

    def test_grid_creation_example_1(self):
        grid = string_to_grid(MAP1_1SQ)

        self.assertEqual(len(grid), 3)

        self.assertEqual(grid['rows'], 5)
        self.assertEqual(grid['cols'], 5)

        self.assertEqual(grid['data'][(0,0)], '#')
        self.assertEqual(grid['data'][(0,4)], '#')
        self.assertEqual(grid['data'][(4,0)], '#')
        self.assertEqual(grid['data'][(4,4)], '#')

    def test_has_bigger_square_return_false(self):
        grid = string_to_grid(MAP1_1SQ)

        # square from 0,0 but bigger 
        self.assertEqual( has_square(grid, (0,0), grid['rows']+1), False)
        # square from 1,1 with same lenght
        self.assertEqual( has_square(grid, (1,1), grid['rows']), False)

    def test_position_is_out_of_bounds(self):
        grid = string_to_grid(MAP1_1SQ)
        self.assertEqual( has_square(grid, (9,9), 2), False)

    def test_position_is_ground(self):
        grid = string_to_grid(MAP1_1SQ)

        # If i search on ground is false no matter the size
        self.assertEqual( has_square(grid, (0,1), 1), False)
        self.assertEqual( has_square(grid, (0,1), 2), False)
        self.assertEqual( has_square(grid, (1,0), 1), False)
        self.assertEqual( has_square(grid, (1,0), 2), False)

    def test_is_square(self):
        grid = string_to_grid(MAP1_1SQ)
        self.assertEqual( has_square(grid, (0,0), 5), True)

        grid = string_to_grid(MAP2_1SQ)
        self.assertEqual( has_square(grid, (0,1), 4), True)

    def test_search_maps_with_1_square(self):
        grid = string_to_grid(MAP1_1SQ)
        self.assertEqual(count_squares(grid), 1)

        grid = string_to_grid(MAP2_1SQ)
        self.assertEqual(count_squares(grid), 1)

        grid = string_to_grid(MAP3_1SQ)
        self.assertEqual(count_squares(grid), 1)

        grid = string_to_grid(MAP4_1SQ)
        self.assertEqual(count_squares(grid), 1)

    def test_search_maps_with_2_square(self):
        grid = string_to_grid(MAP1_2SQ)
        self.assertEqual(count_squares(grid), 2)

        grid = string_to_grid(MAP2_2SQ)
        self.assertEqual(count_squares(grid), 2)

        grid = string_to_grid(MAP3_2SQ)
        self.assertEqual(count_squares(grid), 2)

        grid = string_to_grid(MAP4_2SQ)
        self.assertEqual(count_squares(grid), 2)

    def test_search_maps_with_5_square(self):
        grid = string_to_grid(MAP1_5SQ)
        self.assertEqual(count_squares(grid), 5)

    def test_search_maps_with_30_square(self):
            grid = string_to_grid(MAP1_30SQ)
            self.assertEqual(count_squares(grid), 30)

if __name__ == '__main__':
    unittest.main()