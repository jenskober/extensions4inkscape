#!/usr/bin/env python3
"""
Adjust lightness and contrast values like the Inkscape filter
based on color_hsl_adjust and color_brighter of Inkscape v1.4.4

https://gitlab.com/inkscape/inkscape/-/blob/master/src/extension/internal/filter/color.h#L1178

[R']   [a b c d e]   [R]
[G']   [f g h i j]   [G]
[B'] = [k l m n o] * [B]
[A']   [p q r s t]   [A]
[1 ]   [0 0 0 0 1]   [1]
"""

import inkex

class LightnessContrast(inkex.ColorExtension):
    """Modify the lightness and contrast of each color"""

    pass_rgba = True

    def add_arguments(self, pars):
        pars.add_argument("--tab")
        pars.add_argument("-l", "--lightness", type=float, default=0, help="Adjust lightness")
        pars.add_argument("-c", "--contrast", type=float, default=0, help="Adjust contrast")
        
    def modify_value(self, value, alpha, contrast, lightness, contrast5):
        # Normalize
        value = value / 255.0

        value = contrast * value + lightness * alpha + contrast5

        # Clip and convert back to [0, 255]
        value = min(max(int(round(value * 255.0)), 0), 255)

        return value

    def modify_color(self, name, color):
        if self.options.lightness or self.options.contrast:
            if self.options.contrast > 0.0:
                contrast = (1.0 + self.options.contrast / 10.0);
                contrast5 = (- self.options.contrast / 20.0);
            else:
                contrast = (1.0 + self.options.contrast / 100.0);
                contrast5 = (- self.options.contrast / 200.0);

            lightness = ((1.0 - contrast5) * self.options.lightness / 100.0);

            color.red = self.modify_value(color.red, color.alpha, contrast, lightness, contrast5)
            color.green = self.modify_value(color.green, color.alpha, contrast, lightness, contrast5)
            color.blue = self.modify_value(color.blue, color.alpha, contrast, lightness, contrast5)

        return color

if __name__ == "__main__":
    LightnessContrast().run()
