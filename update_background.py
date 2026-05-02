import os
import re

file_path = 'build_purple_aesthetic.py'
with open(file_path, 'r', encoding='utf-8') as f:
    script_content = f.read()

# 1. Update the background grid CSS to be a dotted pattern
old_grid_css = """        /* New structured background to prevent emptiness */
        .bg-grid {
            background-size: 40px 40px;
            background-image: linear-gradient(to right, rgba(168, 85, 247, 0.05) 1px, transparent 1px),
                              linear-gradient(to bottom, rgba(168, 85, 247, 0.05) 1px, transparent 1px);
            position: fixed;
            inset: 0;
            z-index: -2;
            pointer-events: none;
        }"""

new_grid_css = """        /* Subtle dotted background grid based on reference */
        .bg-grid {
            background-size: 32px 32px;
            background-image: radial-gradient(rgba(255, 255, 255, 0.08) 1.5px, transparent 1.5px);
            position: fixed;
            inset: 0;
            z-index: -2;
            pointer-events: none;
        }"""

script_content = script_content.replace(old_grid_css, new_grid_css)

# 2. Add the smoky background image to the hero section in page_index
old_hero_start = """<!-- Hero Section -->
<section class="relative pt-20 pb-32 px-8 max-w-7xl mx-auto flex flex-col items-center text-center z-10">"""

new_hero_start = """<!-- Hero Section -->
<section class="relative pt-20 pb-32 px-8 w-full flex flex-col items-center text-center z-10 overflow-hidden">
    <!-- Smoky Background Image -->
    <div class="absolute inset-0 z-0">
        <img src="https://lh3.googleusercontent.com/aida-public/AB6AXuBqHfe7TAOJu-PwRqEsXJmQ6G7JxdP3HFJfWWeodn53HI0dceS0shddyguY6exLeAl0vs3TsE8v0-KAnMesPxeac9IjpS0OPHEi0-vi7rGg6F-z5UzSNZJS7R7P1xiEeWwd8VqYJB3_DBr2t8fTivjzTiYBdw5FXmVFVZJayArEDjpH6urm33B9YPiYnx6RH9LdM79KmIoFn4v4SMKjnRhIf51tNTDhFllF9mnhJUjc-yipaBA49dXNtXHrrYPDIWqXCWPTs-Jvh7o" class="w-full h-full object-cover opacity-30 mix-blend-lighten" alt="Cinematic Smoke Background">
        <div class="absolute inset-0 bg-gradient-to-t from-[#06010f] via-transparent to-[#06010f]/80"></div>
    </div>
    
    <div class="relative z-10 max-w-7xl mx-auto flex flex-col items-center">"""

script_content = script_content.replace(old_hero_start, new_hero_start)

# Close the new div wrapper at the end of the hero section text/buttons
old_hero_mid = """    <div class="flex gap-4">
        <a href="projects.html" class="btn-primary px-8 py-4 rounded-full font-display text-lg flex items-center gap-2">Watch Showreel</a>
        <a href="about.html#contact" class="btn-secondary px-8 py-4 rounded-full font-display text-lg">Book a Call</a>
    </div>"""

new_hero_mid = """    <div class="flex gap-4">
        <a href="projects.html" class="btn-primary px-8 py-4 rounded-full font-display text-lg flex items-center gap-2">Watch Showreel</a>
        <a href="about.html#contact" class="btn-secondary px-8 py-4 rounded-full font-display text-lg">Book a Call</a>
    </div>
    </div> <!-- Close relative z-10 wrapper -->"""

script_content = script_content.replace(old_hero_mid, new_hero_mid)


with open(file_path, 'w', encoding='utf-8') as f:
    f.write(script_content)

print("Updated script to include dotted background and smoky hero image.")
