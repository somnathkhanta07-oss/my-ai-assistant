
[app]

title = MY AI

package.name = myai
package.domain = org.som

source.dir = .
source.include_exts = py

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO

android.archs = arm64-v8a

android.api = 35
android.minapi = 23
android.build_tools_version = 35.0.0

android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
