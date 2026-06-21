#!/usr/bin/env python
'''
based on color_replace.py of Inkscape 1.0beta2
Jens Kober, 2020

This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program; if not, write to the Free Software
Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301, USA.
'''

import inkex

class SwapColor(inkex.ColorExtension):
    """Swap color in SVG with another"""
    def add_arguments(self, pars):
        pars.add_argument("--tab")
        pars.add_argument('-f', "--first_color",\
            default=inkex.Color("black"), type=inkex.Color, help="Swap color")
        pars.add_argument('-t', "--second_color",\
            default=inkex.Color("red"), type=inkex.Color, help="With color")

    def modify_color(self, name, color):
        if color == self.options.first_color:
            return self.options.second_color
        elif color == self.options.second_color:
            return self.options.first_color
        else:
            return color

if __name__ == '__main__':
    SwapColor().run()
