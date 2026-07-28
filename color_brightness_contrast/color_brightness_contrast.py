#!/usr/bin/env python3
"""
Adjust brightness and contrast values as in GIMP
https://medium.com/@jsgreenawalt/replicating-gimps-brightness-contrast-adjustment-in-python-e9c962391162
based on color_hsl_adjust and color_brighter of Inkscape v1.4.4
"""

import inkex
import math

class BrightnessContrast(inkex.ColorExtension):
    """Modify the brightness and contrast of each color"""

    def add_arguments(self, pars):
        pars.add_argument("--tab")
        pars.add_argument("-b", "--brightness", type=int, default=0, help="Adjust brightness")
        pars.add_argument("-c", "--contrast", type=int, default=0, help="Adjust contrast")
        
    def modify_value(self, value, brightness, slant):
        # Normalize
        value = value / 255.0

        # Apply brightness adjustment
        value = (1.0 + brightness) * value if brightness < 0.0 else (1.0 - brightness) * value + brightness

        # Apply contrast adjustment (slant)
        value = (value - 0.5) * slant + 0.5

        # Clip and convert back to [0, 255]
        value = min(max(int(round(value * 255.0)), 0), 255)
        
        return value

    def modify_color(self, name, color):
        if self.options.brightness or self.options.contrast:
            brightness = 0.0
            slant = 1.0

            if self.options.brightness:
                brightness = self.options.brightness / 255.0

            if self.options.contrast:
                slant = math.tan((self.options.contrast / 127.0 + 1.0) * math.pi / 4.0)

            color.red = self.modify_value(color.red, brightness, slant)
            color.green = self.modify_value(color.green, brightness, slant)
            color.blue = self.modify_value(color.blue, brightness, slant)

        return color

if __name__ == "__main__":
    BrightnessContrast().run()
