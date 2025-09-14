import sublime
import os
import subprocess
import atexit
import stat
import shutil

server_process = None

# get the current window for file creation
window = sublime.active_window()
folders = window.folders()  # list of folders open in this window

if folders:
    current_folder = folders[0]  # usually the first one
    print("Current folder:", current_folder)
else:
    current_folder = os.path.expanduser("~")  # fallback to home

# configure backend paths
def backend_paths():
    plugin_dir = os.path.dirname(__file__)  # CompetitivePlugin folder
    backend_dir = os.path.join(plugin_dir, "backend")  # folder with index.js
    server_script = os.path.join(backend_dir, "index.js")
    install_script = os.path.join(plugin_dir, "install_backend.sh")  # outside backend

    if not os.path.exists(install_script):
        print("install_backend.sh not found at", install_script)

    return backend_dir, server_script, install_script


# start the server
def start_server():
    global server_process
    if server_process:
        print("Backend already running")
        return

    backend_dir, server_script, install_script = backend_paths()
    # Make install script executable
    st = os.stat(install_script)
    os.chmod(install_script, st.st_mode | stat.S_IEXEC)
    # Attempt to install dependencies (safe: returns nonzero if fails)
    try:
        subprocess.call(["bash", install_script])
    except Exception as e:
        print("Failed to run install script:", e)

    # Start node server
    try:
        node_path = shutil.which("node")
        if not node_path:
            print("Node.js not found in PATH")
            return

        # Pass the current folder as an argument to Node
        server_process = subprocess.Popen(
            [node_path, server_script, current_folder],
            cwd=backend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        print("Started Competitive backend (pid {})".format(server_process.pid))
        print(current_folder);
    except Exception as e:
        print("Failed to start backend:", e)
        server_process = None

    # ensure we stop on exit
    atexit.register(stop_server)


def stop_server():
    global server_process
    if server_process:
        try:
            server_process.terminate()
            server_process.wait(timeout=3)
            print("Stopped Competitive backend")
        except Exception:
            server_process.kill()
        server_process = None
    else:
        print("No backend process to stop")
