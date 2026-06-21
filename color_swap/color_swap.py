#!/usr/bin/env python
'''
based on color_replace.py of Inkscape 0.92.2
Jens Kober 2017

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
import coloreffect

import inkex

class C(coloreffect.ColorEffect):
  def __init__(self):
    coloreffect.ColorEffect.__init__(self)
    self.OptionParser.add_option("-f", "--first_color", action="store", type="string", dest="first_color", default="000000", help="First color to swap")
    self.OptionParser.add_option("-s", "--second_color", action="store", type="string", dest="second_color", default="000000", help="Second color to swap")

  def colmod(self,r,g,b):
    this_color = '%02x%02x%02x' % (r, g, b)

    fir = self.options.first_color.strip('"').replace('#', '').lower()
    sec = self.options.second_color.strip('"').replace('#', '').lower()
       
    #inkex.debug(this_color+"|"+fir+"|"+sec)
    if this_color == fir:
      return sec
    elif this_color == sec:
      return fir
    else:
      return this_color

c = C()
c.affect()
