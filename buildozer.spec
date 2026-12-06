[app]

title = Neon Music
package.name = neonmusic
package.domain = org.neon

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,json

version = 0.1

requirements = python3,kivy==2.3.0,pyjnius,android,arabic-reshaper

orientation = portrait
fullscreen = 0

android.permissions = READ_EXTERNAL_STORAGE,READ_MEDIA_AUDIO,WAKE_LOCK,FOREGROUND_SERVICE

android.api = 33
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True

# نسخه‌ی پایدار python-for-android (پایتون 3.11)؛ نسخه‌ی جدید master پایتون 3.14 می‌سازد و خراب می‌شود
p4a.branch = v2024.01.21

[buildozer]

log_level = 2
warn_on_root = 1
