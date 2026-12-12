"""Offline startup, functional, and OOM-guard test suite for rgthree-comfy-offline."""

import asyncio
import importlib
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

import torch


def _ensure_comfy_root():
    for candidate in ("/app/ComfyUI", os.environ.get("COMFYUI_ROOT", "")):
        if candidate and os.path.isdir(candidate) and candidate not in sys.path:
            sys.path.insert(0, candidate)
    if not torch.cuda.is_available():
        from comfy import cli_args
        cli_args.args.cpu = True


class TestOfflineRgthree(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _ensure_comfy_root()
        cls.pkg_dir = Path(__file__).resolve().parent.parent
        cls.parent_dir = str(cls.pkg_dir.parent)
        cls.pkg_name = cls.pkg_dir.name
        if cls.parent_dir not in sys.path:
            sys.path.insert(0, cls.parent_dir)

        import folder_paths  # noqa: F401
        import nodes  # noqa: F401
        import server  # noqa: F401

        cls.pre_requests = "requests" in sys.modules
        with mock.patch("subprocess.Popen", side_effect=AssertionError("Popen at startup!")), \
             mock.patch("subprocess.run", side_effect=AssertionError("run at startup!")), \
             mock.patch("shutil.rmtree", side_effect=AssertionError("rmtree at startup!")):
            cls.mod = importlib.import_module(cls.pkg_name)
        cls.post_requests = "requests" in sys.modules
        cls.mem_mod = importlib.import_module(f"{cls.pkg_name}._offline_memory")

    def test_01_lightweight_offline_startup(self):
        self.assertEqual(self.pre_requests, self.post_requests, "requests must not be imported at startup")
        self.assertEqual(len(self.mod.NODE_CLASS_MAPPINGS), 24)
        for nid, node_cls in self.mod.NODE_CLASS_MAPPINGS.items():
            if hasattr(node_cls, "INPUT_TYPES"):
                schema = node_cls.INPUT_TYPES()
                self.assertIsInstance(schema, dict, f"{nid} INPUT_TYPES failed")

    def test_02_logo_svg_is_strictly_offline(self):
        pyproj_mod = importlib.import_module(f"{self.pkg_name}.py.pyproject")
        svg = asyncio.run(pyproj_mod.get_logo_svg())
        self.assertIn("<svg", svg.lower())

    def test_03_image_resize_fits_and_oom_guard(self):
        from comfy import memory_management, system_memory

        node = self.mod.NODE_CLASS_MAPPINGS["Image Resize (rgthree)"]()
        img = torch.rand((2, 32, 64, 3), dtype=torch.float32)

        for fit in ("crop", "pad", "contain"):
            out, w, h = node.main(img, "pixels", 48, 48, "bilinear", fit)
            self.assertEqual(out.shape[0], 2)
            self.assertEqual(w, out.shape[2])
            self.assertEqual(h, out.shape[1])
            if fit in ("crop", "pad"):
                self.assertEqual((h, w), (48, 48))

        # Tiny percentage must not crash with 0 dimension
        out_pct, wp, hp = node.main(img, "percentage", 1, 1, "bilinear", "contain")
        self.assertGreaterEqual(wp, 1)
        self.assertGreaterEqual(hp, 1)

        # Over-budget upscale refused BEFORE allocation via real check_cpu_allocation
        with mock.patch.object(system_memory, "virtual_memory_available", return_value=1024):
            with self.assertRaises((self.mem_mod.MemoryBudgetExceeded, memory_management.RAMPressureInterrupt)):
                node.main(img, "pixels", 512, 512, "bilinear", "pad")

        # Recovery immediately succeeds
        out_rec, wr, hr = node.main(img, "pixels", 32, 32, "bilinear", "crop")
        self.assertEqual((hr, wr), (32, 32))

    def test_04_inset_crop_and_sdxl_latent_guards(self):
        from comfy import memory_management, system_memory

        crop_node = self.mod.NODE_CLASS_MAPPINGS["Image Inset Crop (rgthree)"]()
        img = torch.rand((1, 64, 64, 3), dtype=torch.float32)
        (cropped,) = crop_node.crop("Pixels", 8, 8, 8, 8, image=img)
        self.assertEqual(tuple(cropped.shape), (1, 48, 48, 3))
        with self.assertRaises(ValueError):
            crop_node.crop("Pixels", 32, 32, 0, 0, image=img)

        sdxl_node = self.mod.NODE_CLASS_MAPPINGS["SDXL Empty Latent Image (rgthree)"]()
        lat, cw, ch = sdxl_node.generate("1024 x 1024  (square)", 2.0, 2)
        self.assertEqual(tuple(lat["samples"].shape), (2, 4, 128, 128))
        self.assertEqual((cw, ch), (2048, 2048))

        with mock.patch.object(system_memory, "virtual_memory_available", return_value=1024):
            with self.assertRaises((self.mem_mod.MemoryBudgetExceeded, memory_management.RAMPressureInterrupt)):
                sdxl_node.generate("1024 x 1024  (square)", 2.0, 64)

    def test_05_power_puter_batch_and_cuda_guard(self):
        from comfy import memory_management, model_management, system_memory

        puter_mod = importlib.import_module(f"{self.pkg_name}.py.power_puter")
        a = torch.rand((2, 16, 16, 3), dtype=torch.float32)
        b = torch.rand((3, 16, 16, 3), dtype=torch.float32)
        batched = puter_mod.batch(a, b)
        self.assertEqual(tuple(batched.shape), (5, 16, 16, 3))

        with mock.patch.object(system_memory, "virtual_memory_available", return_value=1024):
            with self.assertRaises((self.mem_mod.MemoryBudgetExceeded, memory_management.RAMPressureInterrupt)):
                puter_mod.batch(a, b)

        with mock.patch.object(model_management, "get_free_memory", return_value=10 * 1024 * 1024):
            self.mem_mod.check_allocation(8 * 1024 * 1024, torch.device("cuda:0"), "cuda ok")
            with self.assertRaises(self.mem_mod.MemoryBudgetExceeded):
                self.mem_mod.check_allocation(int(9.5 * 1024 * 1024), torch.device("cuda:0"), "cuda oom")


if __name__ == "__main__":
    unittest.main(verbosity=2)
