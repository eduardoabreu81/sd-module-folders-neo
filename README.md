# 🗂️ Module Folders for Forge Neo

<div align="center">

[![Forge Neo](https://img.shields.io/badge/Forge-Neo-blue)](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)
[![reForge](https://img.shields.io/badge/reForge-Gradio_6-blue)](https://github.com/Panchovix/stable-diffusion-webui-reForge)
[![Gradio](https://img.shields.io/badge/Gradio-4.40_%7C_6-orange)](https://gradio.app/)
[![Version](https://img.shields.io/badge/Version-0.2.0-brightgreen)](https://github.com/eduardoabreu81/sd-module-folders-neo)
[![License](https://img.shields.io/badge/License-AGPL--3.0-green.svg)](LICENSE)

> **Extension for [Stable Diffusion WebUI Forge - Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo) and [reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge)**

</div>

With a few models installed, the **VAE / Text Encoder** dropdown turns into one long list, and the same folder names (`flux/`, `h3/`, `qwen/`) show up for both kinds, so a VAE and a text encoder are hard to tell apart at a glance. Module Folders **puts the group in front of every name** (`VAE ·` / `TE ·`) and lists VAEs first, then text encoders, each **ordered by folder** and then by filename.

| Forge Neo | With Module Folders |
| :--- | :--- |
| `flux/clip_l.safetensors` | `VAE · Loose_vae.safetensors` |
| `flux/t5xxl_fp8_e4m3fn.safetensors` | `VAE · flux/ae.safetensors` |
| `h3/qwen3vl_32b_minimax_h3_int4_convrot.safetensors` | `VAE · h3/minimax_h3_audio_vae_fp32.safetensors` |
| `krea/qwen_3_4b.safetensors` | `VAE · h3/minimax_h3_video_vae_fp16.safetensors` |
| `Loose_vae.safetensors` | `VAE · qwen/qwen_image_vae.safetensors` |
| `flux/ae.safetensors` | `VAE · sdxl/sdxl_vae.safetensors` |
| `h3/minimax_h3_audio_vae_fp32.safetensors` | `TE · flux/clip_l.safetensors` |
| `h3/minimax_h3_video_vae_fp16.safetensors` | `TE · flux/t5xxl_fp8_e4m3fn.safetensors` |
| `qwen/qwen_image_vae.safetensors` | `TE · h3/qwen3vl_32b_minimax_h3_int4_convrot.safetensors` |
| `sdxl/sdxl_vae.safetensors` | `TE · krea/qwen_3_4b.safetensors` |

Asked for in [Haoming02/sd-webui-forge-classic#1664](https://github.com/Haoming02/sd-webui-forge-classic/issues/1664).

> [!Note]
> **Forge Neo now orders this list by folder on its own.** Since [`4c37332`](https://github.com/Haoming02/sd-webui-forge-classic/commit/4c37332) (30 Nov 2026), which closed #1664, it sorts by folder (text encoders, then VAEs), then subfolder, then filename, as in the left column above. Before that, it sorted by filename alone, with both kinds mixed. What Module Folders still adds:
>
> | | Forge Neo | Module Folders |
> | :--- | :--- | :--- |
> | **Group in front of each name** | no | `VAE ·` / `TE ·` |
> | **Group order** | text encoders, then VAEs | VAEs, then text encoders |
> | **Folders from `--vae-dirs` / `--text-encoder-dirs` outside `models/`** | placed by their full path, so they can land away from their group | listed with their group |
> | **Forge Neo builds before 30 Nov 2026** | by filename, kinds mixed | grouped and by folder |

> [!Important]
> Only the **text and order** of the dropdown change. The value behind each choice is still the one Forge Neo uses, so your saved presets, the API, infotext and model loading work exactly as before. Turn the extension off and the list is Forge's own again.

---

## 🆕 What's New

### v0.2.0 - Runs On reForge

- **Runs on reForge** - on [reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge) (Panchovix, Gradio 6) the **SD VAE** and **Text Encoder** dropdowns are ordered by folder, and a VAE in a subfolder shows its folder in front of its name; no reForge file is changed
- **The setting says what it does** - same place in Settings, with a label for the WebUI it runs on, and no setting at all where the extension cannot work
- **Forge Neo unchanged** - the VAE / Text Encoder dropdown is grouped as in v0.1.0

Full version history: [Changelog](https://github.com/eduardoabreu81/sd-module-folders-neo/wiki/Changelog) on the wiki.

---

## 🔁 reForge

The extension also runs on **[reForge](https://github.com/Panchovix/stable-diffusion-webui-reForge)** (Panchovix, Gradio 6), which loads its models itself on ComfyUI's code. There the extension adds only what reForge lacks, without changing any reForge file:

- reForge has two dropdowns, **SD VAE** and **Text Encoder**: each is ordered by folder, and a VAE in a subfolder shows its folder in front of its name (reForge's text encoder names already show theirs)
- The setting is in the same place, with a label that says what it does there

---

## 📦 Installation

1. Open Forge Neo or reForge and go to **Extensions** → **Install from URL**
2. Paste:

```text
https://github.com/eduardoabreu81/sd-module-folders-neo
```

3. Click **Install** and restart the WebUI

---

## ⚙️ Settings

In **Settings** → **Module Folders**:

- **Group the VAE / Text Encoder dropdown** (on by default): off gives Forge's own list back.

The change shows up with the dropdown's **refresh** button (🔄) or on the next page load.

Forge's own **Settings** → **UI Alternatives** → **Show filenames without folder in the VAE / Text Encoder dropdown** still decides whether the folder is shown: with it on, the labels read `VAE · ae.safetensors`; the order stays grouped and by folder either way. That setting needs **Reload UI**.

---

## 🔍 How it works

- A file is a **VAE** or a **text encoder** by the folder it was found in: `models/VAE` and `--vae-dirs`, or `models/text_encoder` and `--text-encoder-dirs`. A text encoder folder kept inside the VAE folder still counts as text encoders.
- Inside each group, files at the top of the folder come first, then each subfolder in alphabetical order (case-insensitive), then the files inside it.
- The **Hires VAE / Text Encoder** dropdown follows the same order, without the group labels.
- On a current Forge Neo, each group follows the same folder-then-filename rule as Forge's own list. The differences are the labels, VAEs coming first, where folders from outside `models/` go (see the table above), and numbers: Forge compares them by value (`v2` before `v10`), the extension letter by letter.

**Not covered:** two files with the same name in different folders. Forge Neo lists modules by filename, so only one of them shows up, with or without this extension.

Under the hood, the extension wraps Forge Neo's `refresh_models()` (`modules_forge/main_entry.py`): Forge builds its list as usual, then the extension reorders it and returns `(label, value)` pairs for the dropdown. If anything goes wrong there, Forge's own list is used and a warning is printed. No Forge Neo file is modified.

---

## 🧪 Tests

```bash
python -m pytest -q tests
```

---

## 📄 License

[AGPL-3.0](LICENSE)

---

<div align="center">

Made with ❤️ for the Stable Diffusion community

**[Report Bug](https://github.com/eduardoabreu81/sd-module-folders-neo/issues)** • **[Request Feature](https://github.com/eduardoabreu81/sd-module-folders-neo/issues)** • **[☕ Ko-fi](https://ko-fi.com/eduardoabreu81)**

</div>
