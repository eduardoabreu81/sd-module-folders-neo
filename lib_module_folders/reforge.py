"""Module Folders on reForge (Panchovix): its SD VAE and Text Encoder dropdowns, each ordered by folder.

reForge has two dropdowns instead of Forge Neo's one, so there is nothing to group by kind; what is left is the folder:
both lists show bare file names in the order the files were found. Here each one is ordered by subfolder, then file
name, and a file in a subfolder shows the folder in front of its name. The value behind each choice stays exactly what
reForge puts there (the name), so saved settings, presets and the API are untouched.

shared_items.sd_vae_items / sd_text_encoder_items are read through the module on every call (shared_options' lambdas),
so wrapping them there is enough. Any error falls back to reForge's own list.
"""

import logging
import os

from lib_module_folders import grouping

logger = logging.getLogger("module_folders")

ATTR_ORIGINAL = "_module_folders_original"
SPECIAL = ("Automatic", "None")


def available():
    try:
        import modules.shared_items  # noqa: F401
        import modules_forge.unet_patcher  # noqa: F401
    except Exception:
        return False
    return True


def _relative(path, roots):
    """The path relative to the deepest root it is under, or its file name."""
    best = None
    for root in roots:
        if root and grouping._is_under(path, root):
            rel = os.path.relpath(path, root)
            if best is None or len(rel) < len(best):
                best = rel
    return (best or os.path.basename(path)).replace("\\", "/")


def labelled(names, paths, roots):
    """(label, value) pairs: the special choices first, then each name ordered by its subfolder and file name; a name
    in a subfolder is labelled folder/name. paths: name -> absolute path (names without one keep their place last)."""
    special = [n for n in names if n in SPECIAL]
    known, unknown = [], []
    for name in names:
        if name in SPECIAL:
            continue
        path = paths.get(name)
        if path is None:
            unknown.append(name)
            continue
        rel = _relative(path, roots)
        known.append((grouping._sort_key(rel), name, rel))
    known.sort()
    out = [(n, n) for n in special]
    for _, name, rel in known:
        folder = os.path.dirname(rel)
        # reForge's text encoder names already carry their folder ("TE: clip/clip_l"): only the order changes there
        shown = name if not folder or f"{folder}/" in name.replace("\\", "/") else f"{folder}/{name}"
        out.append((shown, name))
    out += [(n, n) for n in unknown]
    return out


def _existing(dirs):
    return [d for d in dict.fromkeys(dirs) if d and os.path.isdir(d)]


def _vae_paths():
    from modules import model_dirs, sd_vae

    # models/VAE (sd_vae.vae_path) plus --vae-dir and the extra VAE folders of the settings
    return dict(sd_vae.vae_dict), _existing([getattr(sd_vae, "vae_path", None), *model_dirs.vae_dirs()])


def _text_encoder_paths():
    from modules import model_dirs, paths_internal, sd_text_encoder

    paths = {}
    for option in sd_text_encoder.text_encoder_options:
        info = getattr(option, "te_info", None)
        filename = getattr(info, "filename", None)
        if filename:
            paths.setdefault(option.label, filename)
    # the folder names reForge's model index reads text encoders from, plus --text-encoders-dir and the settings' extras
    defaults = [os.path.join(paths_internal.models_path, name) for name in ("text_encoder", "text_encoders", "clip")]
    return paths, _existing([*defaults, *model_dirs.text_encoders_dirs()])


def _wrap(original, paths_and_roots, enabled):
    def items():
        names = original()
        try:
            if not enabled():
                return names
            paths, roots = paths_and_roots()
            return labelled(list(names), paths, roots)
        except Exception as exc:  # never break reForge's model lists
            logger.warning("Module Folders: keeping reForge's own list (%s: %s)", type(exc).__name__, exc)
            return names

    setattr(items, ATTR_ORIGINAL, original)
    return items


def install(enabled):
    from modules import shared_items

    for name, paths_and_roots in (("sd_vae_items", _vae_paths), ("sd_text_encoder_items", _text_encoder_paths)):
        current = getattr(shared_items, name, None)
        if current is None:
            logger.warning("Module Folders: this reForge has no shared_items.%s; that list stays as it is", name)
            continue
        original = getattr(current, ATTR_ORIGINAL, current)
        setattr(shared_items, name, _wrap(original, paths_and_roots, enabled))
    return True
