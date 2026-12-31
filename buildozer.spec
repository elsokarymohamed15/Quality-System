[app]
title = Quality System
package.name = qualitysystem
package.domain = org.mohamed
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,ttf
source.exclude_dirs = python-for-android,.github,.buildozer

version = 1.0
requirements = hostpython3==3.11.9,python3==3.11.9,kivy==2.3.0,arabic-reshaper,python-bidi
orientation = portrait
fullscreen = 0
android.api = 35
android.minapi = 24
android.sdk = 33
android.ndk = 25b
android.build_tools_version = 33.0.2
p4a.source_dir = ./python-for-android



[buildozer]
log_level = 2
warn_on_root = 0
