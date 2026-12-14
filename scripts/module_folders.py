"""Module Folders for Forge Neo: the VAE / Text Encoder dropdown grouped by kind and ordered by folder.

Only the dropdown's labels and order change. The value behind each choice stays what Forge uses, so presets, the API
and loading are untouched. See lib_module_folders/patch.py.
"""

import os
import sys

from modules import paths, script_callbacks, shared

EXT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if EXT_DIR not in sys.path:
    sys.path.insert(0, EXT_DIR)

from lib_module_folders import patch  # noqa: E402

KEY_ENABLED = "module_folders_enabled"


def _enabled():
    return shared.opts.data.get(KEY_ENABLED, True)


HOST = None  # "Forge Neo" or "reForge" once the patch is in; None leaves the WebUI as it is and shows no setting


def on_ui_settings():
    from modules.options import OptionInfo, options_section

    if HOST == "reForge":
        label = "Order the SD VAE and Text Encoder dropdowns by folder, with the folder in front of each name"
    else:
        label = "Group the VAE / Text Encoder dropdown: VAE first, then text encoders, each ordered by folder"
    options = options_section(("module_folders", "Module Folders", "ui"), {
        KEY_ENABLED: OptionInfo(True, label).info("takes effect with the dropdown's refresh button, or on the next page load"),
    })
    for key, info in options.items():
        shared.opts.add_option(key, info)


try:
    from modules_forge import main_entry
except ImportError:
    from lib_module_folders import reforge

    if reforge.available():
        reforge.install(_enabled)
        HOST = "reForge"
    else:
        print("[Module Folders] this is neither Forge Neo nor reForge; nothing changed")
else:
    patch.install(main_entry, shared, paths, _enabled)
    HOST = "Forge Neo"

if HOST is not None:  # no setting that does nothing
    script_callbacks.on_ui_settings(on_ui_settings, name="module_folders")
