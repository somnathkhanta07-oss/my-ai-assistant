
[app]

title = MY AI

package.name = myai
package.domain = org.som

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

[buildozer]

log_level = 2

[app:android]

android.permissions = INTERNET,RECORD_AUDIO
android.archs = arm64-v8a
android.api = 35
android.minapi = 23
android.accept_sdk_license = True
