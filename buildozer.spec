[app]

# (str) Title of your application
title = Sidhu AI

# (str) Package name
package.name = sidhuai

# (str) Package domain (needed for android packaging)
package.domain = com.sidhu.ai

# (str) Source files to include (let's include python files and json logs)
source.include_exts = py,json,md,txt

# (list) Source files to exclude (optional)
source.exclude_exts = spec

# (list) List of inclusion glob patterns
source.include_patterns = assets/*,images/*

# (list) Application requirements
# Note: Python3, python for android core dependencies
requirements = python3,kivy

# (str) Supported orientations (portrait, landscape or all)
orientation = portrait

# (list) Permissions
android.permissions = INTERNET

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK / AAB will support.
android.minapi = 21

# (str) Android SDK version to use
android.sdk = 30

# (str) Android NDK version to use
android.ndk = 23b

# (str) The android archs to build for, can be armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a, armeabi-v7a

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (withcommand output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_root = 1
