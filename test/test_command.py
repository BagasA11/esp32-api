"""
This module test utility of all command controller
"""
from unittest import TestCase
from unittest.mock import patch, MagicMock
from service import command as cmd

HELP_FLAG = [
    'list', 'on', 'off', 'add', 'update', 'delete','enum'
]

HELP_MESSAGES = {
    'list': "silahkan  kirim 'LED list' untuk melihat daftar lampu",
    'on': "silahkan kirim 'LED on <id>' untuk manyalakan lampu",
    'off': "silahkan kirim 'LED off <id>' untuk mematikan lampu",
    'delete': "silahkan kirim 'LED delete <id>' untuk menghapus lampu dari daftar",
    'enum': "silahkan kirim 'LED pin enum' untuk melihat opsi pin yang tersedia",
    'add': "silahkan kirim 'LED add <pin-enum>' untuk menambah lampu ke dalam daftar.\n<pin-enum> merupakan opsi pin yang tersedia",
    'update': "silahkan kirim 'LED update <pin-enum>' untuk mengubah pin lampu dalam daftar.\n<pin-enum> merupakan opsi pin yang tersedia"

}

class TestCommand(TestCase):

    def test_help(self):
        "It should correct message output"
        for flag in HELP_FLAG:
            message = cmd.help(flag)
            self.assertEqual(message, HELP_MESSAGES[flag])
    
    @patch('cmd.enum')
    def led_enum(self, mock_enum):
        """It should return available enum pin"""
        # enum are returned from esp32/nodemcu
        # return must be string ""
        # make get request -> return ie "[d24, d25, d26]"
        output = "berikut adalah daftar pin yang tersedia:\n"
        output+= "`[d24, d25, d26]`"
        mock_enum.return_value = output
        message = cmd.enum()
        self.assertEqual(message, output)
        

