#!/usr/bin/env python
"""
Copyright (C) 2007-2011 Rob Antonishen; rob.antonishen@gmail.com

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.

"""
import inkex, os, simplestyle
from pathmodifier import zSort

try:
    from subprocess import Popen, PIPE
    bsubprocess = True
except:
    bsubprocess = False

class RaiseNoFill(inkex.Effect):
    def __init__(self):
        inkex.Effect.__init__(self)

    def effect(self):
        if len(self.selected) > 0:
            self.raise_no_fill()
        else:
            inkex.errormsg(_("There is no selection to raise non-filled objects."))

    def item_raise_no_fill(self,item,objects):
        if item.tag == inkex.addNS('g', 'svg'):
            self.raise_no_fill_group(item)
        else:
            styles = simplestyle.parseStyle(item.get('style'))
            for key, value in styles.iteritems():
                if key == 'fill':
                    if value == 'none':
                        objects.append(item)
                    break

    def apply_raise_no_fill(self,objects,parentnode):
        objects.reverse()
        if parentnode is not None:
            for item in objects:
                parentnode.append(item)

    def raise_no_fill_group(self,group):
        parentnode = group
        objects = []
        for child in parentnode.iterchildren(reversed=False):
            self.item_raise_no_fill(child,objects)
        self.apply_raise_no_fill(objects,parentnode)

    def raise_no_fill(self):
        # avoids putting reordered groups on top
        if len(self.selected) == 1:
            firstobject = self.selected[self.options.ids[0]]
            if firstobject.tag == inkex.addNS('g', 'svg'):
                self.raise_no_fill_group(firstobject)
        else:
            parentnode = self.current_layer
            objects = []
            for id_ in zSort(self.document.getroot(), self.selected.keys()):
                self.item_raise_no_fill(self.selected[id_],objects)
            self.apply_raise_no_fill(objects,parentnode)

if __name__ == '__main__':
    e = RaiseNoFill()
    e.affect()

