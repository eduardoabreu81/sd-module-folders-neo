import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lib_module_folders import reforge  # noqa: E402


class LabelledTest(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.other = tempfile.mkdtemp()

    def path(self, *parts, root=None):
        return os.path.join(root or self.root, *parts)

    def test_special_first_then_by_folder_then_name(self):
        names = ["Automatic", "None", "zeta.safetensors", "flux2-vae.safetensors", "ae.safetensors", "sdxl_vae.safetensors"]
        paths = {
            "zeta.safetensors": self.path("zeta.safetensors"),
            "flux2-vae.safetensors": self.path("flux", "flux2-vae.safetensors"),
            "ae.safetensors": self.path("flux", "ae.safetensors"),
            "sdxl_vae.safetensors": self.path("SDXL", "sdxl_vae.safetensors"),
        }
        out = reforge.labelled(names, paths, [self.root])
        self.assertEqual(out[:2], [("Automatic", "Automatic"), ("None", "None")])
        # files at the top of the folder first, then subfolders in order, each by file name
        self.assertEqual([label for label, _ in out[2:]], ["zeta.safetensors", "flux/ae.safetensors", "flux/flux2-vae.safetensors", "SDXL/sdxl_vae.safetensors"])

    def test_values_are_reforge_names(self):
        names = ["Automatic", "a.safetensors"]
        out = reforge.labelled(names, {"a.safetensors": self.path("sub", "a.safetensors")}, [self.root])
        self.assertEqual([value for _, value in out], names)

    def test_names_without_a_path_stay_last_unchanged(self):
        out = reforge.labelled(["x", "Automatic", "y"], {"y": self.path("y")}, [self.root])
        self.assertEqual(out, [("Automatic", "Automatic"), ("y", "y"), ("x", "x")])

    def test_deepest_root_wins(self):
        nested = os.path.join(self.root, "extra")
        out = reforge.labelled(["n"], {"n": os.path.join(nested, "deep", "n")}, [self.root, nested])
        self.assertEqual(out, [("deep/n", "n")])

    def test_a_name_that_already_shows_its_folder_is_not_prefixed(self):
        # reForge's text encoder labels: "TE: <folder>/<file stem>"
        names = ["TE: qwen/qwen3_4b", "TE: clip/clip_l"]
        paths = {"TE: qwen/qwen3_4b": self.path("qwen", "qwen3_4b.safetensors"), "TE: clip/clip_l": self.path("clip", "clip_l.safetensors")}
        self.assertEqual(reforge.labelled(names, paths, [self.root]), [("TE: clip/clip_l", "TE: clip/clip_l"), ("TE: qwen/qwen3_4b", "TE: qwen/qwen3_4b")])

    def test_outside_every_root_shows_the_name(self):
        out = reforge.labelled(["n"], {"n": self.path("sub", "n", root=self.other)}, [self.root])
        self.assertEqual(out, [("n", "n")])


if __name__ == "__main__":
    unittest.main()
