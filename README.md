# EagleX

**EagleX** is an Android APK inspection and patching toolkit maintained by **EAGLESTORM9738**.

## Install on Termux

```bash
termux-setup-storage
pkg update -y && pkg upgrade -y
pkg install python -y
pip install EagleX
```

> `pip install EagleX` works after this project is published to PyPI under the `EagleX` distribution name. Until then, install directly from this GitHub repository:

```bash
pip install git+https://github.com/EAGLESTORM9738/EagleX.git
```

## Usage

```bash
EagleX -h
```

Patch an APK:

```bash
EagleX -i YourApkPath.apk
```

Merge a split APK package (`.apks`, `.apkm`, or `.xapk`):

```bash
EagleX -m YourApkPath.apks
```

Show available patch options:

```bash
EagleX -O
```

## Notes

- Use only on APKs you own or are authorized to test and modify.
- Some patching features may affect app security or integrity. Review the output before installing it.
- Supporting tools and binary assets are downloaded from their respective upstream projects; an internet connection may be required.
- This repository retains the original MIT license and upstream copyright notice.

## Credits and license

EagleX is a rebranded and modified distribution of the MIT-licensed ApkPatcher project by **Techno India**. The original `LICENSE` is retained as required by its terms. Please review the upstream project and its dependencies before redistribution.
