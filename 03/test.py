import unittest
from squares import *

from main import string_to_grid, has_square, has_rotated_square, count_squares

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
        self.assertEqual( has_square(grid, (1,0), 4), True)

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

    def test_is_rotated_square_1(self):
        grid = string_to_grid(MAP1_1SQ_rotated1)
        self.assertEqual( has_rotated_square(grid, (0,0), 5, 1), True)

    def test_is_rotated_square_2(self):
            grid = string_to_grid(MAP1_1SQ_rotated2)
            self.assertEqual( has_rotated_square(grid, (0,0), 5, 2), True)

    def test_is_rotated_square_3(self):
            grid = string_to_grid(MAP2_1SQ_rotated4)
            self.assertEqual( has_rotated_square(grid, (0,0), 7, 4), True)

    def test_is_rotated_square_4(self):
            grid = string_to_grid(MAP_6SQ_rotated)
            self.assertEqual( has_rotated_square(grid, (1,0), 4, 1), True)
            self.assertEqual( has_rotated_square(grid, (3,1), 4, 1), True)
            self.assertEqual( has_rotated_square(grid, (0,2), 4, 1), True)
            self.assertEqual( has_rotated_square(grid, (2,3), 4, 1), True)

            self.assertEqual( has_rotated_square(grid, (1,1), 5, 3), True)
            self.assertEqual( has_rotated_square(grid, (0,0), 7, 2), True)
    
            


    def test_search_maps_rotated_with_6_squares(self):
        grid = string_to_grid(MAP_6SQ_rotated)
        self.assertEqual(count_squares(grid, count_rotated=True), 6)

    def test_search_maps_rotated_with_5_squares(self):
        grid = string_to_grid(MAP_5SQ_rotated)
        self.assertEqual(count_squares(grid, count_rotated=True), 5)

    def test_search_maps_rotated_with_5_squares(self):
        grid = string_to_grid(MAP_196SQ_rotated)
        self.assertEqual(count_squares(grid, count_rotated=True), 196)

    

if __name__ == '__main__':
    unittest.main()