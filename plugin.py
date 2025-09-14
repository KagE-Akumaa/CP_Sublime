import sublime
import sublime_plugin
from . import backend_runner  # relative import works inside Packages/<name>


def plugin_loaded():
    print("CompetitivePlugin: plugin_loaded()")
    # Don't auto-start if you prefer manual start via menu/command palette.
    # backend_runner.start_server()


def plugin_unloaded():
    print("CompetitivePlugin: plugin_unloaded()")
    backend_runner.stop_server()


class StartBackendServerCommand(sublime_plugin.ApplicationCommand):
    def run(self):
        backend_runner.start_server()
        sublime.status_message("Competitive backend started")


class StopBackendServerCommand(sublime_plugin.ApplicationCommand):
    def run(self):
        backend_runner.stop_server()
        sublime.status_message("Competitive backend stopped")
