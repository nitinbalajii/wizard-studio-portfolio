import os
import re

file_path = 'build_purple_aesthetic.py'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update CSS styles (remove scale and pointer-events: none)
old_css = """        /* YouTube Hover Preview scale fix */
        .yt-iframe-wrapper iframe {
            transform: scale(1.35); /* Zooms in slightly to hide YouTube player UI edges */
            pointer-events: none;
        }"""
new_css = """        /* YouTube Hover Preview fix */
        .yt-iframe-wrapper iframe {
            width: 100%;
            height: 100%;
            pointer-events: auto;
        }"""
content = content.replace(old_css, new_css)

# 2. Update JS to set controls=1
content = content.replace('controls=0', 'controls=1')

# 3. Process video cards to add redirect link and remove pointer-events-none
# The video cards have data-vid="ID"
def replace_video_card(match):
    vid = match.group(1)
    card_html = match.group(0)
    
    # Remove pointer-events-none
    card_html = card_html.replace('pointer-events-none', '')
    
    # Add the redirect overlay
    overlay = f'\n                <a href="https://youtu.be/{vid}" target="_blank" class="absolute inset-x-0 top-0 bottom-[50px] z-20 cursor-pointer" title="Watch on YouTube"></a>\n            </div>'
    
    # Replace the closing </div> of the video-card with the overlay + closing div
    card_html = re.sub(r'\s*</div>\s*$', overlay, card_html)
    
    return card_html

# Regex to find the entire video-card div block
# It starts with <div class="video-card ... data-vid="XYZ"> and ends with the matching </div>
# Since regex for balanced tags is hard, we can just replace specific strings.
# But actually, the inner structure is fixed.
content = re.sub(r'<div class="video-container yt-iframe-wrapper absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none"></div>\s*</div>',
                 lambda m: m.group(0).replace('pointer-events-none', '')[:-6] + '\n                <!-- Redirect overlay leaving bottom 50px for controls -->\n                <a href="https://youtu.be/" target="_blank" class="redirect-overlay absolute inset-x-0 top-0 bottom-[50px] z-20 cursor-pointer"></a>\n            </div>',
                 content)

# Now we need to inject the correct video IDs into the hrefs we just created.
# We can find all data-vid="ID" and the nearest redirect-overlay to fix its href.
# Better way: iterate through all vids
vids = ['hWD9UfYpwDc', 'uPH3TmIDKIw', 'zH1Kfz-BNU4', 'suDSudNaMm8', 'E5KFMxTyycQ']
for vid in vids:
    # Find the block starting with data-vid="VID" and replace the next empty youtu.be/ link
    pattern = f'data-vid="{vid}"(.*?)(href="https://youtu.be/")'
    content = re.sub(pattern, f'data-vid="{vid}"\\1href="https://youtu.be/{vid}"', content, flags=re.DOTALL)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated script to enable controls and clickable redirects.")
