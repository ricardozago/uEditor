import pystray
from PIL import Image
import threading
import os
import queue
import clipboard_handler as ch
from gui import GuiManager

def get_icon_path():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, "favicon.ico")

def on_quit(icon, gui_manager):
    icon.stop()
    gui_manager.close()

def run_icon(icon):
    icon.run()

def main():
    gui_queue = queue.Queue()
    gui_manager = GuiManager(gui_queue)

    image = Image.open(get_icon_path())

    # Create the icon without a menu first
    icon = pystray.Icon("uEditor", image, "uEditor")

    # Now create the menu, which can safely reference the icon
    menu = pystray.Menu(
        pystray.MenuItem("Reverse Text", ch.reverse_text),
        pystray.MenuItem("UPPERCASE", ch.to_uppercase),
        pystray.MenuItem("lowercase", ch.to_lowercase),
        pystray.MenuItem("Capitalize", ch.capitalize_text),
        pystray.MenuItem("Title Case", ch.title_case_text),
        pystray.MenuItem("Remove Formatting", ch.remove_formatting),
        pystray.MenuItem("Clear Clipboard", ch.clear_clipboard),
        pystray.MenuItem("Edit Text", lambda: gui_queue.put(gui_manager.show_editor_window)),
        pystray.MenuItem("Save As...", lambda: gui_queue.put(gui_manager.save_as)),
        pystray.MenuItem("Show Clipboard", lambda: gui_queue.put(gui_manager.show_clipboard_content)),
        pystray.MenuItem("About", lambda: gui_queue.put(gui_manager.show_about_window)),
        pystray.MenuItem("Quit", lambda: on_quit(icon, gui_manager))
    )

    # Assign the menu to the icon
    icon.menu = menu

    icon_thread = threading.Thread(target=run_icon, args=(icon,))
    icon_thread.start()

    gui_manager.run()

if __name__ == "__main__":
    main()
