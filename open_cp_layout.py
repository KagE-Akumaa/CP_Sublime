import sublime
import sublime_plugin


class OpenCpLayoutCommand(sublime_plugin.WindowCommand):
    def run(self, cpp_file=None, input_file=None, output_file=None):
        layout = {
            "cols": [0.0, 0.75, 1.0],
            "rows": [0.0, 0.5, 1.0],
            "cells": [
                [0, 0, 1, 2],  # cpp file left (group 0)
                [1, 0, 2, 1],  # input top-right (group 1)
                [1, 1, 2, 2],  # output bottom-right (group 2)
            ],
        }
        self.window.set_layout(layout)

        # Ensure groups exist
        groups = self.window.num_groups()

        if cpp_file:
            v = self.window.open_file(cpp_file)
            self.window.set_view_index(v, 0, 0)  # group 0

        if input_file and groups > 1:
            v = self.window.open_file(input_file)
            self.window.set_view_index(v, 1, 0)  # group 1

        if output_file and groups > 2:
            v = self.window.open_file(output_file)
            self.window.set_view_index(v, 2, 0)  # group 2
