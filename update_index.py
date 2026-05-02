import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Navbar
new_nav = '''<!-- TopNavBar -->
<nav id="navbar" class="fixed top-0 w-full h-[80px] z-50 bg-background/80 backdrop-blur-[20px] shadow-none backdrop-saturate-150 border-b border-primary/20 hidden md:flex transition-all duration-500">
<div class="flex justify-between items-center px-8 w-full max-w-container-max mx-auto h-full">
<a class="text-xl font-bold text-white tracking-tighter hover:text-primary transition-all duration-300" href="index.html">CINEMATIC EDITOR</a>
<div class="flex items-center gap-6">
<a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="index.html#work">Work</a>
<a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="services.html">Services</a>
<a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="index.html#process">Process</a>
<a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="index.html#about">About</a>
<a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-white/60 hover:text-primary transition-all duration-300" href="index.html#contact">Contact</a>
<a class="font-['Space_Grotesk'] uppercase tracking-widest text-xs text-primary/80 hover:text-primary transition-all duration-300" href="admin.html">Admin</a>
</div>
<a class="magnetic-btn font-['Space_Grotesk'] uppercase tracking-widest text-xs text-primary hover:text-primary-fixed transition-all duration-300" href="index.html#contact">Let's Talk</a>
</div>
</nav>'''

html = re.sub(r'<!-- TopNavBar -->.*?<main>', new_nav + '\n<main>', html, flags=re.DOTALL)

# 2. Add Animations CSS
css_additions = '''
        /* Custom Animations */
        @keyframes fadeUp {
            from { opacity: 0; transform: translateY(40px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .reveal {
            opacity: 0;
            transform: translateY(40px);
            transition: all 0.8s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .reveal.active {
            opacity: 1;
            transform: translateY(0);
        }
        .delay-100 { transition-delay: 100ms; }
        .delay-200 { transition-delay: 200ms; }
        .delay-300 { transition-delay: 300ms; }
        .delay-400 { transition-delay: 400ms; }
        
        .magnetic-btn {
            display: inline-block;
            transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }
        
        /* Navbar shrink */
        .nav-scrolled {
            height: 60px !important;
            background-color: rgba(10, 5, 16, 0.95) !important;
        }

        #scroll-progress {
            position: fixed;
            top: 0;
            left: 0;
            height: 3px;
            background: theme('colors.primary');
            width: 0%;
            z-index: 100;
            box-shadow: 0 0 10px theme('colors.primary');
        }
'''
html = html.replace('</style>', css_additions + '</style>')

# 3. Add scroll progress bar
html = html.replace('<div class="film-grain"></div>', '<div id="scroll-progress"></div>\n<div class="film-grain"></div>')

# 4. Add missing sections
new_sections = '''
<!-- Process Section -->
<section class="py-section-gap px-margin-mobile md:px-8 max-w-container-max mx-auto reveal" id="process">
    <div class="text-center mb-16">
        <h2 class="font-headline-lg text-headline-lg text-white mb-4">The Process</h2>
        <p class="font-body-lg text-body-lg text-on-surface-variant max-w-2xl mx-auto">A streamlined workflow designed to deliver premium results efficiently and collaboratively.</p>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
        <div class="glass-card p-8 rounded-xl border border-primary/10 reveal delay-100 text-center relative hover:border-primary/50 hover:-translate-y-2 transition-all">
            <div class="w-12 h-12 rounded-full bg-primary/20 mx-auto flex items-center justify-center mb-4 text-primary text-xl font-bold">1</div>
            <h3 class="text-white font-headline-md text-xl mb-2">Discovery</h3>
            <p class="text-on-surface-variant text-sm">Understanding your vision, target audience, and project goals before cutting a single frame.</p>
        </div>
        <div class="glass-card p-8 rounded-xl border border-primary/10 reveal delay-200 text-center relative hover:border-primary/50 hover:-translate-y-2 transition-all">
            <div class="w-12 h-12 rounded-full bg-primary/20 mx-auto flex items-center justify-center mb-4 text-primary text-xl font-bold">2</div>
            <h3 class="text-white font-headline-md text-xl mb-2">Rough Cut</h3>
            <p class="text-on-surface-variant text-sm">Structuring the narrative and pacing to ensure the core message hits hard.</p>
        </div>
        <div class="glass-card p-8 rounded-xl border border-primary/10 reveal delay-300 text-center relative hover:border-primary/50 hover:-translate-y-2 transition-all">
            <div class="w-12 h-12 rounded-full bg-primary/20 mx-auto flex items-center justify-center mb-4 text-primary text-xl font-bold">3</div>
            <h3 class="text-white font-headline-md text-xl mb-2">Revisions</h3>
            <p class="text-on-surface-variant text-sm">Collaborative tweaking, incorporating VFX, motion graphics, and advanced sound design.</p>
        </div>
        <div class="glass-card p-8 rounded-xl border border-primary/10 reveal delay-400 text-center relative hover:border-primary/50 hover:-translate-y-2 transition-all">
            <div class="w-12 h-12 rounded-full bg-primary/20 mx-auto flex items-center justify-center mb-4 text-primary text-xl font-bold">4</div>
            <h3 class="text-white font-headline-md text-xl mb-2">Final Polish</h3>
            <p class="text-on-surface-variant text-sm">Color grading, audio mastering, and exporting in all required formats.</p>
        </div>
    </div>
</section>

<!-- About Section -->
<section class="py-section-gap px-margin-mobile md:px-8 max-w-container-max mx-auto border-t border-primary/20 reveal" id="about">
    <div class="grid grid-cols-1 md:grid-cols-2 gap-12 items-center">
        <div class="reveal delay-100">
            <div class="glass-card rounded-xl overflow-hidden border border-primary/30 p-2 shadow-[0_0_30px_rgba(72,0,129,0.2)]">
                <img src="https://images.unsplash.com/photo-1574717024653-61fd2cf4d44d?q=80&w=1000&auto=format&fit=crop" alt="Editor working" class="w-full h-auto rounded-lg filter contrast-125 brightness-90 grayscale-[20%]">
            </div>
        </div>
        <div class="reveal delay-200">
            <h2 class="font-headline-lg text-headline-lg text-white mb-6">The Architect Behind the Edit.</h2>
            <p class="font-body-lg text-body-lg text-on-surface-variant mb-6">With over 5 years of experience cutting high-end commercial and digital content, I specialize in creating visual narratives that don't just look cinematic, but evoke genuine emotion.</p>
            <p class="font-body-lg text-body-lg text-on-surface-variant mb-8">My philosophy is simple: Every frame matters. From pacing to color science, I treat every project like an award-winning film.</p>
            <div class="flex flex-wrap gap-4">
                <span class="glass-card px-4 py-2 rounded text-xs font-label-sm text-primary-fixed border border-primary/20">Premiere Pro</span>
                <span class="glass-card px-4 py-2 rounded text-xs font-label-sm text-primary-fixed border border-primary/20">DaVinci Resolve</span>
                <span class="glass-card px-4 py-2 rounded text-xs font-label-sm text-primary-fixed border border-primary/20">After Effects</span>
                <span class="glass-card px-4 py-2 rounded text-xs font-label-sm text-primary-fixed border border-primary/20">Audition</span>
            </div>
        </div>
    </div>
</section>

<!-- Testimonials Section -->
<section class="py-section-gap px-margin-mobile md:px-8 bg-surface-variant/20 border-y border-primary/20 reveal">
    <div class="max-w-container-max mx-auto text-center">
        <h2 class="font-headline-lg text-headline-lg text-white mb-16">Client Experiences</h2>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8 text-left">
            <div class="glass-card p-8 rounded-xl border border-primary/10 reveal delay-100 hover:border-primary/30 transition-colors">
                <div class="text-primary mb-4 text-3xl">"</div>
                <p class="text-on-surface-variant mb-6">The pacing and color grading completely elevated our campaign. They delivered a cinematic masterpiece ahead of schedule.</p>
                <div class="flex items-center gap-4">
                    <div class="w-10 h-10 rounded-full bg-primary/20"></div>
                    <div>
                        <p class="text-white font-bold text-sm">Sarah Jenkins</p>
                        <p class="text-xs text-primary">Director, OMNI Corp</p>
                    </div>
                </div>
            </div>
            <div class="glass-card p-8 rounded-xl border border-primary/10 reveal delay-200 hover:border-primary/30 transition-colors">
                <div class="text-primary mb-4 text-3xl">"</div>
                <p class="text-on-surface-variant mb-6">Absolutely mind-blowing edits. They understand internet culture and retention tactics better than anyone else.</p>
                <div class="flex items-center gap-4">
                    <div class="w-10 h-10 rounded-full bg-primary/20"></div>
                    <div>
                        <p class="text-white font-bold text-sm">Marcus V.</p>
                        <p class="text-xs text-primary">Creator, 2M Subs</p>
                    </div>
                </div>
            </div>
            <div class="glass-card p-8 rounded-xl border border-primary/10 reveal delay-300 hover:border-primary/30 transition-colors">
                <div class="text-primary mb-4 text-3xl">"</div>
                <p class="text-on-surface-variant mb-6">The sound design alone brought tears to my eyes. A true professional who cares deeply about the craft.</p>
                <div class="flex items-center gap-4">
                    <div class="w-10 h-10 rounded-full bg-primary/20"></div>
                    <div>
                        <p class="text-white font-bold text-sm">Elena Rostova</p>
                        <p class="text-xs text-primary">Indie Filmmaker</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Final CTA / Contact Section -->
<section class="py-section-gap px-margin-mobile md:px-8 max-w-4xl mx-auto reveal" id="contact">
    <div class="glass-card p-12 rounded-2xl border border-primary/30 shadow-[0_0_50px_rgba(72,0,129,0.15)] text-center relative overflow-hidden">
        <div class="absolute inset-0 bg-gradient-to-b from-primary/10 to-transparent"></div>
        <div class="relative z-10">
            <h2 class="font-display-xl text-5xl text-white mb-4">Ready to Make Your Next Video Stand Out?</h2>
            <p class="text-on-surface-variant mb-10 max-w-xl mx-auto">Let's discuss your project requirements and see how we can elevate your visual storytelling.</p>
            <form class="text-left space-y-4 max-w-2xl mx-auto">
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-xs font-label-sm text-primary mb-1">NAME</label>
                        <input type="text" class="w-full bg-surface-variant/50 border border-outline-variant rounded p-3 text-white focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-colors" placeholder="John Doe">
                    </div>
                    <div>
                        <label class="block text-xs font-label-sm text-primary mb-1">EMAIL</label>
                        <input type="email" class="w-full bg-surface-variant/50 border border-outline-variant rounded p-3 text-white focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-colors" placeholder="john@example.com">
                    </div>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-xs font-label-sm text-primary mb-1">PROJECT TYPE</label>
                        <select class="w-full bg-surface-variant/50 border border-outline-variant rounded p-3 text-white focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-colors">
                            <option>Commercial</option>
                            <option>YouTube</option>
                            <option>Music Video</option>
                            <option>Documentary</option>
                        </select>
                    </div>
                    <div>
                        <label class="block text-xs font-label-sm text-primary mb-1">BUDGET</label>
                        <select class="w-full bg-surface-variant/50 border border-outline-variant rounded p-3 text-white focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-colors">
                            <option>$1k - $3k</option>
                            <option>$3k - $10k</option>
                            <option>$10k+</option>
                        </select>
                    </div>
                </div>
                <div>
                    <label class="block text-xs font-label-sm text-primary mb-1">MESSAGE</label>
                    <textarea rows="4" class="w-full bg-surface-variant/50 border border-outline-variant rounded p-3 text-white focus:border-primary focus:ring-1 focus:ring-primary outline-none transition-colors" placeholder="Tell me about your vision..."></textarea>
                </div>
                <button type="button" class="w-full glow-btn py-4 rounded font-label-sm text-white mt-4 tracking-widest">SEND INQUIRY</button>
            </form>
        </div>
    </div>
</section>
'''
html = html.replace('</main>', new_sections + '</main>')

# 5. Add JavaScript for animations and navbar
js_script = '''
<script>
    // Scroll Progress
    window.addEventListener('scroll', () => {
        const winScroll = document.body.scrollTop || document.documentElement.scrollTop;
        const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scrolled = (winScroll / height) * 100;
        document.getElementById('scroll-progress').style.width = scrolled + '%';
        
        // Navbar shrink
        const navbar = document.getElementById('navbar');
        if (winScroll > 50) {
            navbar.classList.add('nav-scrolled');
        } else {
            navbar.classList.remove('nav-scrolled');
        }
    });

    // Intersection Observer for Reveal Animations
    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.1
    };
    
    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    document.querySelectorAll('.reveal').forEach(el => {
        observer.observe(el);
    });
    
    // Add reveal classes to existing sections
    document.querySelectorAll('section').forEach((section, index) => {
        if(!section.classList.contains('reveal')) {
            section.classList.add('reveal');
        }
    });

    // Magnetic Button Effect
    const magneticBtns = document.querySelectorAll('.magnetic-btn');
    magneticBtns.forEach(btn => {
        btn.addEventListener('mousemove', (e) => {
            const position = btn.getBoundingClientRect();
            const x = e.pageX - position.left - position.width / 2;
            const y = e.pageY - position.top - position.height / 2;
            btn.style.transform = `translate(${x * 0.3}px, ${y * 0.5}px)`;
        });
        btn.addEventListener('mouseout', (e) => {
            btn.style.transform = 'translate(0px, 0px)';
        });
    });
</script>
'''
html = html.replace('</body>', js_script + '</body>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html")
