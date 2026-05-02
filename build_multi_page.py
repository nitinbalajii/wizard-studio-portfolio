import re

# Base head and styles (without the buggy reveal JS)
base_head = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CINEMATIC EDITOR</title>
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        "background": "#0a0510",
                        "surface": "#0a0510",
                        "on-background": "#e5e2e1",
                        "primary": "#8a2be2",
                        "primary-fixed": "#dcb8ff",
                        "surface-variant": "#221533",
                        "on-surface-variant": "#cfc2d7",
                        "outline-variant": "#4c4354"
                    },
                    fontFamily: {
                        "body-lg": ["Manrope"],
                        "body-md": ["Manrope"],
                        "label-sm": ["Space Grotesk"],
                        "headline-md": ["Space Grotesk"],
                        "display-xl": ["Space Grotesk"],
                        "headline-lg": ["Space Grotesk"]
                    }
                }
            }
        }
    </script>
    <style>
        body {
            background-color: #0a0510;
            color: #e5e2e1;
        }
        .film-grain {
            position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; pointer-events: none; z-index: 9999; opacity: 0.04;
            background-image: url('data:image/svg+xml;utf8,<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><filter id="noiseFilter"><feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" stitchTiles="stitch"/></filter><rect width="100%" height="100%" filter="url(%23noiseFilter)"/></svg>');
        }
        .glass-card {
            background-color: rgba(138, 43, 226, 0.05); backdrop-filter: blur(20px);
            border: 1px solid rgba(138, 43, 226, 0.15);
        }
        .glow-btn {
            border: 2px solid #6700b5; box-shadow: 0 0 20px rgba(103, 0, 181, 0.4); background: transparent;
        }
        .glow-btn:hover {
            box-shadow: 0 0 30px rgba(103, 0, 181, 0.7); background: rgba(103, 0, 181, 0.2);
        }
        /* Reliable Load Animation */
        .fade-in { animation: fadeIn 0.8s ease-out forwards; }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .magnetic-btn {
            display: inline-block; transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }
    </style>
</head>
<body class="bg-background text-on-background font-body-md antialiased selection:bg-primary selection:text-white pt-[80px]">
<div class="film-grain"></div>
"""

# Unified Navbar
navbar = """
<nav class="fixed top-0 left-0 w-full h-[80px] z-50 bg-[#0a0510]/95 backdrop-blur-[20px] border-b border-primary/20 flex items-center">
    <div class="flex justify-between items-center px-8 w-full max-w-7xl mx-auto h-full">
        <a class="text-xl font-bold text-white tracking-tighter hover:text-primary transition-all duration-300" href="index.html">CINEMATIC EDITOR</a>
        <div class="hidden md:flex items-center gap-6">
            <a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="index.html">Home</a>
            <a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="projects.html">Projects</a>
            <a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="services.html">Services</a>
            <a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="process.html">Process</a>
            <a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="about.html">About</a>
            <a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="contact.html">Contact</a>
            <a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-primary/80 hover:text-primary transition-all duration-300" href="admin.html">Admin</a>
        </div>
        <a class="magnetic-btn font-['Space_Grotesk'] uppercase tracking-widest text-xs text-primary border border-primary/50 px-4 py-2 rounded hover:bg-primary/10 transition-all duration-300" href="contact.html">Let's Talk</a>
    </div>
</nav>
<main class="fade-in">
"""

footer = """
</main>
<footer class="w-full py-12 border-t border-primary/20 bg-background/95 mt-24">
    <div class="max-w-7xl mx-auto px-8 flex flex-col md:flex-row justify-between items-center gap-8">
        <div class="text-lg font-black text-white">CINEMATIC EDITOR</div>
        <div class="flex gap-6">
            <a class="font-['Space_Grotesk'] text-[10px] tracking-widest uppercase text-white/50 hover:text-primary transition-colors duration-500" href="#">Instagram</a>
            <a class="font-['Space_Grotesk'] text-[10px] tracking-widest uppercase text-white/50 hover:text-primary transition-colors duration-500" href="#">Vimeo</a>
            <a class="font-['Space_Grotesk'] text-[10px] tracking-widest uppercase text-white/50 hover:text-primary transition-colors duration-500" href="#">LinkedIn</a>
        </div>
        <div class="font-['Space_Grotesk'] text-[10px] tracking-widest uppercase text-primary-fixed/50">
            © 2024 CINEMATIC REEL. ALL RIGHTS RESERVED.
        </div>
    </div>
</footer>
<script>
    const magneticBtns = document.querySelectorAll('.magnetic-btn');
    magneticBtns.forEach(btn => {
        btn.addEventListener('mousemove', (e) => {
            const position = btn.getBoundingClientRect();
            const x = e.pageX - position.left - position.width / 2;
            const y = e.pageY - window.scrollY - position.top - position.height / 2;
            btn.style.transform = `translate(${x * 0.3}px, ${y * 0.5}px)`;
        });
        btn.addEventListener('mouseout', (e) => {
            btn.style.transform = 'translate(0px, 0px)';
        });
    });
</script>
</body>
</html>
"""

# Extract content from index.html (the old massive one)
with open('index.html', 'r', encoding='utf-8') as f:
    full_html = f.read()

def extract_section(regex_pattern):
    match = re.search(regex_pattern, full_html, re.DOTALL)
    if match:
        # remove buggy reveal classes
        clean = match.group(0).replace('reveal', '').replace('delay-100', '').replace('delay-200', '').replace('delay-300', '').replace('delay-400', '')
        return clean
    return ""

# Sections
hero_section = extract_section(r'<!-- Hero Section -->.*?</section>')
portfolio_filters = extract_section(r'<!-- Portfolio Filter Tabs -->.*?</section>')
featured_work = extract_section(r'<!-- Featured Work -->.*?</section>')
before_after = extract_section(r'<!-- Before & After Breakdown -->.*?</section>')
services_section = extract_section(r'<!-- Services Grid -->.*?</section>')
process_section = extract_section(r'<!-- Process Section -->.*?</section>')
about_section = extract_section(r'<!-- About Section -->.*?</section>')
testimonials_section = extract_section(r'<!-- Testimonials Section -->.*?</section>')
contact_section = extract_section(r'<!-- Final CTA / Contact Section -->.*?</section>')

# Generate Pages
pages = {
    'index.html': hero_section + '\\n' + before_after,
    'projects.html': portfolio_filters + '\\n' + featured_work,
    'services.html': services_section,
    'process.html': process_section,
    'about.html': about_section + '\\n' + testimonials_section,
    'contact.html': contact_section
}

for filename, content in pages.items():
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(base_head + navbar + content + footer)

# Handle admin.html specially (replace its nav with a back button)
with open('admin.html', 'r', encoding='utf-8') as f:
    admin_html = f.read()

# Replace top app bar and side nav if needed, or just leave it since admin is usually separate. We just add the fixed top navbar.
# Actually admin has a complex layout (`flex h-screen`). We can just update its "View Site" link.
admin_html = admin_html.replace('href="index.html#work"', 'href="projects.html"')
admin_html = admin_html.replace('href="services.html"', 'href="services.html"')
admin_html = admin_html.replace('href="index.html#process"', 'href="process.html"')
admin_html = admin_html.replace('href="index.html#about"', 'href="about.html"')
admin_html = admin_html.replace('href="index.html#contact"', 'href="contact.html"')

with open('admin.html', 'w', encoding='utf-8') as f:
    f.write(admin_html)

print("Multi-page build completed successfully.")
