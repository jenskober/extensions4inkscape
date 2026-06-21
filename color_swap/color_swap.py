#!/usr/bin/env python3
'''
based on color_replace.py of Inkscape 1.4
Jens Kober, 2026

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

    pass_rgba = True

    def add_arguments(self, pars):
        pars.add_argument("--tab")
        pars.add_argument(
            "-f",
            "--first_color",
            default=inkex.Color("black"),
            type=inkex.Color,
            help="Swap color",
        )
        pars.add_argument(
            "-t",
            "--second_color",
            default=inkex.Color("red"),
            type=inkex.Color,
            help="With color",
        )
        pars.add_argument(
            "-i",
            "--ignore_opacity",
            default=True,
            type=inkex.Boolean,
            help="Whether color should be swapped regardless of opacity match",
        )

    def modify_color(self, name, color):  # color is rgba
        if self.options.first_color.to_rgb() == color.to_rgb() and (
            self.options.ignore_opacity
            or abs(self.options.first_color.to_rgba().alpha - color.alpha) < 0.01
        ):
            return self.options.second_color.to_rgba()
        elif self.options.second_color.to_rgb() == color.to_rgb() and (
            self.options.ignore_opacity
            or abs(self.options.second_color.to_rgba().alpha - color.alpha) < 0.01
        ):
            return self.options.first_color.to_rgba()
        return color


if __name__ == '__main__':
    SwapColor().run()
