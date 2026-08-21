import os
import subprocess

html_path = "C:/Users/event/Documents/projects/marketing/noctomorph/site/index.html"
png_path = "C:/Users/event/Documents/projects/marketing/noctomorph/site/website_preview.png"

cmd = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "--headless",
    "--disable-gpu",
    f"--screenshot={png_path}",
    "--window-size=1600,2400",
    f"file:///{html_path}"
]

res = subprocess.run(cmd, capture_output=True, text=True)
if os.path.exists(png_path):
    print(f"Screenshot rendered: {png_path} ({os.path.getsize(png_path)} bytes)")
else:
    print(f"Failed to render: {res.stderr}")
