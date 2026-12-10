import unittest
from textwrap import dedent

from main import *

class TestMyMethods(unittest.TestCase):

    def test_code_all_wildcard_has_smaller_pattern(self):
        self.assertEqual(has_pattern_of_length('?', 1), True)
        self.assertEqual(has_pattern_of_length('????', 1), True) 
        self.assertEqual(has_pattern_of_length('????', 2), True) 

    def test_code_all_wildcard_has_bigger_pattern(self):
        self.assertEqual(has_pattern_of_length('?', 2), True)
        self.assertEqual(has_pattern_of_length('????', 5), True) 
        self.assertEqual(has_pattern_of_length('????', 6), True)

    def test_all_codes_has_pattern_max_size_pattern(self):
        pat = 'as'
        self.assertEqual(has_pattern_of_length(pat, len(pat)), True)
        self.assertEqual(has_pattern_of_length(pat, len(pat)-1), False)

        pat = 'asd'
        self.assertEqual(has_pattern_of_length(pat, len(pat)), True)
        self.assertEqual(has_pattern_of_length(pat, len(pat)-1), False)

        pat = 'asdf'
        self.assertEqual(has_pattern_of_length(pat, len(pat)), True)
        self.assertEqual(has_pattern_of_length(pat, len(pat)-1), False)

        pat = 'asdfg'
        self.assertEqual(has_pattern_of_length(pat, len(pat)), True)
        self.assertEqual(has_pattern_of_length(pat, len(pat)-1), False)

    def test_example_has_pattern_of_three(self):
        self.assertEqual(has_pattern_of_length('rgbrgbrgbr', 2), False)
        self.assertEqual(has_pattern_of_length('rgbrgbrgbr', 3), True)

    def test_example_has_pattern_of_two(self):
        self.assertEqual(has_pattern_of_length('?rv', 1), False)
        self.assertEqual(has_pattern_of_length('?rv', 2), True)

    def test_example_has_pattern_of_two(self):
        self.assertEqual(has_pattern_of_length('o??v???y', 1), False)
        self.assertEqual(has_pattern_of_length('o??v???y', 2), False)
        self.assertEqual(has_pattern_of_length('o??v???y', 3), False)
        self.assertEqual(has_pattern_of_length('o??v???y', 4), False)
        self.assertEqual(has_pattern_of_length('o??v???y', 5), True)

    def test_example_has_pattern_of_four(self):
        self.assertEqual(has_pattern_of_length('??bg?v??', 1), False)
        self.assertEqual(has_pattern_of_length('??bg?v??', 2), False)
        self.assertEqual(has_pattern_of_length('??bg?v??', 3), False)
        self.assertEqual(has_pattern_of_length('??bg?v??', 4), True)

    def test_example_has_pattern_of_four(self):
        self.assertEqual(has_pattern_of_length('??b?????', 1), True)

    def test_example_list_has_16(self):
        example = dedent("""\
                    rgbrgbrgbr
                    ?rv
                    o??v???y
                    ??bg?v??
                    ??b?????
                    ???""")
        self.assertEqual(number_of_instructions(example), 16)

    def test_example_big_code_has_16(self):
        example = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
        self.assertEqual(number_of_instructions(example), 16)


if __name__ == '__main__':
    unittest.main()