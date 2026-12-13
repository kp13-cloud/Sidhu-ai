[app]

# (str) Title of your application
title = Sidhu AI

# (str) Package name
package.name = sidhuai

# (str) Package domain (needed for android packaging)
package.domain = com.sidhu.ai

# (str) Source files to include
source.include_exts = py,json,md,txt

# (list) Application requirements
requirements = python3

# (str) Supported orientations
orientation = portrait

# (list) Permissions
android.permissions = INTERNET

# (int) Target Android API
android.api = 33

# (int) Minimum API
android.minapi = 21

# (str) Android NDK version
android.ndk = 25b

# (str) Android SDK version
android.sdk = 33

# (str) The android archs
android.archs = arm64-v8a, armeabi-v7a

[buildozer]
log_level = 2
warn_root = 1
