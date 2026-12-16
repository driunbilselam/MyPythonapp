
[app]

title = My Python App
package.name = mypythonapp
package.domain = org.rubel

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0

requirements = python3,kivy==2.3.0
p4a.branch = v2024.01.21
android.ndk = 25b
android.archs = arm64-v8a
orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 23
android.archs = arm64-v8a

android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
