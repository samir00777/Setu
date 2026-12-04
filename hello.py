import os
import subprocess

bat_path = "open_yt.bat"

bat_content = """@echo off
start https://www.youtube.com
"""

# Create the .bat file
with open(bat_path, "w", newline="\r\n") as f:
    f.write(bat_content)

print("Created:", os.path.abspath(bat_path))

# Run it
subprocess.run([bat_path], shell=True)