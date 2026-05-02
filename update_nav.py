import re

nav_services = '''<!-- TopNavBar -->
<nav id="navbar" class="fixed top-0 w-full h-[80px] bg-transparent backdrop-blur-2xl border-b border-white/10 shadow-[0_0_15px_rgba(138,43,226,0.1)] z-50 transition-all duration-500">
<div class="flex justify-between items-center px-8 w-full max-w-container-max mx-auto h-full font-['Space_Grotesk'] tracking-tight">
<a class="text-xl font-bold tracking-tighter text-slate-100 hover:text-primary transition-colors" href="index.html">CINEMATIC EDITOR</a>
<div class="hidden md:flex gap-8 items-center h-full">
<a class="text-slate-400 hover:text-primary transition-colors h-full flex items-center px-2 text-xs uppercase tracking-widest" href="index.html#work">Work</a>
<a class="text-primary border-b-2 border-primary h-full flex items-center px-2 transition-colors text-xs uppercase tracking-widest" href="services.html">Services</a>
<a class="text-slate-400 hover:text-primary transition-colors h-full flex items-center px-2 text-xs uppercase tracking-widest" href="index.html#process">Process</a>
<a class="text-slate-400 hover:text-primary transition-colors h-full flex items-center px-2 text-xs uppercase tracking-widest" href="index.html#about">About</a>
<a class="text-slate-400 hover:text-primary transition-colors h-full flex items-center px-2 text-xs uppercase tracking-widest" href="index.html#contact">Contact</a>
<a class="text-slate-400 hover:text-primary transition-colors h-full flex items-center px-2 text-xs uppercase tracking-widest" href="admin.html">Admin</a>
</div>
<div class="flex items-center gap-4 h-full">
<a class="text-primary hover:bg-primary/10 transition-all duration-300 px-4 py-2 border border-primary rounded text-xs uppercase tracking-widest" href="index.html#contact">Let's Talk</a>
</div>
</div>
</nav>'''

with open('services.html', 'r', encoding='utf-8') as f:
    html = f.read()
html = re.sub(r'<!-- TopNavBar -->.*?<main', nav_services + '\n<main', html, flags=re.DOTALL)
with open('services.html', 'w', encoding='utf-8') as f:
    f.write(html)
    
print("Updated services.html")
