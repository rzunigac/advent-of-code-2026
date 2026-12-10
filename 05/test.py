import unittest
from textwrap import dedent

from main import *

class TestMyMethods(unittest.TestCase):

    # def test_key_is_num(self):
    #     self.assertEqual(detect_button('1'), ('append', 1) )
    #     self.assertEqual(detect_button('9'), ('append', 9))

    # def test_key_multiply(self):
    #     self.assertEqual(detect_button('*1'), ('multiplication', 1))
    #     self.assertEqual(detect_button('*99'), ('multiplication', 99))
    
    # def test_key_divide(self):
    #     self.assertEqual(detect_button('/1'), ('division', 1))
    #     self.assertEqual(detect_button('/99'), ('division', 99))

    # def test_key_replace(self):
    #     self.assertEqual(detect_button('1->2'), ('replacement', [1,2]))
    #     self.assertEqual(detect_button('2->1'), ('replacement', [2,1]))

    # def test_key_string(self):
    #     self.assertEqual(detect_button('oct'), ('octal', None))
    #     self.assertEqual(detect_button('bksp'), ('remove', None))

    # def test_press_number_starting_at_0(self):
    #     self.assertEqual(microwave('0', '0'), '0')
    #     self.assertEqual(microwave('0', '1'), '1')

    # def test_press_number_starting_at_anything(self):
    #     self.assertEqual(microwave('123', '4'), '1234')
    #     self.assertEqual(microwave('987', '6'), '9876')

    # def test_press_mult_starting_at_anything(self):
    #     self.assertEqual(microwave('1', '*1'), '1')
    #     self.assertEqual(microwave('1', '*2'), '2')
    #     self.assertEqual(microwave('11', '*2'), '22')
    #     self.assertEqual(microwave('2', '*2'), '4')
    #     self.assertEqual(microwave('3', '*3'), '9')

    # def test_press_divide_starting_at_anything(self):
    #     self.assertEqual(microwave('0', '/2'), '0')
    #     self.assertEqual(microwave('1', '/2'), '0')
    #     self.assertEqual(microwave('2', '/2'), '1')
    #     self.assertEqual(microwave('3', '/2'), '1')
    #     self.assertEqual(microwave('4', '/2'), '2')
        
    # def test_press_replace_starting_at_anything(self):
    #     self.assertEqual(microwave('0', '0->1'), '1')
    #     self.assertEqual(microwave('1', '1->8'), '8')
    #     self.assertEqual(microwave('11', '1->8'), '88')
    #     self.assertEqual(microwave('12', '1->8'), '82')
    #     self.assertEqual(microwave('12', '2->8'), '18')
    #     self.assertEqual(microwave('101', '1->8'), '808')
    #     self.assertEqual(microwave('101', '0->8'), '181')
    #     self.assertEqual(microwave('110', '1->8'), '880')
    #     self.assertEqual(microwave('110', '0->8'), '118')

    # def test_press_bksp_starting_at_anything(self):
    #     self.assertEqual(microwave('0', 'bksp'), '0')
    #     self.assertEqual(microwave('1', 'bksp'), '0')
    #     self.assertEqual(microwave('10', 'bksp'), '1')
    #     self.assertEqual(microwave('20', 'bksp'), '2')
    #     self.assertEqual(microwave('55', 'bksp'), '5')
    #     self.assertEqual(microwave('56', 'bksp'), '5')
    #     self.assertEqual(microwave('111', 'bksp'), '11')
    #     self.assertEqual(microwave('123', 'bksp'), '12')

    # def test_press_oct_starting_at_anything(self):
    #     self.assertEqual(microwave('123', 'oct'), '173')
    #     self.assertEqual(microwave('173', 'oct'), '255')

    # def test_string_to_button_list(self):
    #     buttons_string = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    #     buttons = string_to_button_list(buttons_string)
    #     self.assertEqual(buttons[0], '9')
    #     self.assertEqual(buttons[1], '*9')
    #     self.assertEqual(buttons[2], '/2')
    #     self.assertEqual(buttons[3], '1->9')
    #     self.assertEqual(buttons[4], 'oct')
    #     self.assertEqual(buttons[5], 'bksp')

    # def test_create_seq_of_2(self):
    #     buttons_list = ['a', 'b']
    #     seq = create_sequences(buttons_list)
    #     self.assertEqual(len(seq), 2+4+8)

    # def test_create_seq_of_3(self):
    #     buttons_list = ['a', 'b', 'c']
    #     seq = create_sequences(buttons_list)
    #     self.assertEqual(len(seq), 3+9+27)

    # def test_create_seq_of_example(self):
    #     buttons_list = ['9','*9','/2','1->9','oct','bksp']
    #     seq = create_sequences(buttons_list)
    #     self.assertEqual(len(seq), 6+36+216)

    # def test_follow_seq(self):
    #     result = follow_sequence('0', string_to_button_list('[9] [oct] [bksp]'))
    #     self.assertEqual(result, '1')

    #     result = follow_sequence('0', string_to_button_list('[9] [/2] [/2]'))
    #     self.assertEqual(result, '2')

    #     result = follow_sequence('0', string_to_button_list('[9] [/2]'))
    #     self.assertEqual(result, '4')

    #     result = follow_sequence('0', string_to_button_list('[9] [oct] [/2]'))
    #     self.assertEqual(result, '5')

    #     result = follow_sequence('0', string_to_button_list('[9] [*9] [bksp]'))
    #     self.assertEqual(result, '8')

    def test_all_seq(self):
        buttons_list = ['9','*9','/2','1->9','oct','bksp']
        result = run_all_sequences_from_buttons(buttons_list)
        self.assertEqual(len(result), 22)
        self.assertEqual(sum(result), 4268)
        


if __name__ == '__main__':
    unittest.main()