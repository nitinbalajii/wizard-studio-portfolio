import os

base_head = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WIZARD STUDIO - Cinematic Editor</title>
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700;800&display=swap" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        background: "#06010f",
                        surface: "#0d021f",
                        primary: "#a855f7",
                        "primary-glow": "#c084fc",
                        secondary: "#7e22ce"
                    },
                    fontFamily: {
                        sans: ["Manrope", "sans-serif"],
                        display: ["Space Grotesk", "sans-serif"]
                    },
                    backgroundImage: {
                        'purple-glow': 'radial-gradient(circle at top, rgba(126, 34, 206, 0.4) 0%, rgba(6, 1, 15, 1) 50%)',
                        'card-gradient': 'linear-gradient(180deg, rgba(30, 10, 60, 0.8) 0%, rgba(15, 5, 30, 0.8) 100%)'
                    }
                }
            }
        }
    </script>
    <style>
        body {
            background-color: #06010f;
            color: #f3e8ff;
            overflow-x: hidden;
        }
        
        /* Subtle dotted background grid based on reference */
        .bg-grid {
            background-size: 32px 32px;
            background-image: radial-gradient(rgba(255, 255, 255, 0.08) 1.5px, transparent 1.5px);
            position: fixed;
            inset: 0;
            z-index: -2;
            pointer-events: none;
        }

        .bento-card {
            background: linear-gradient(180deg, rgba(40, 15, 80, 0.4) 0%, rgba(20, 5, 40, 0.4) 100%);
            backdrop-filter: blur(24px);
            border: 1px solid rgba(168, 85, 247, 0.2);
            border-top: 1px solid rgba(168, 85, 247, 0.4);
            border-radius: 24px;
            box-shadow: inset 0 1px 20px rgba(168, 85, 247, 0.1), 0 20px 40px rgba(0, 0, 0, 0.5);
            transition: all 0.4s ease;
        }
        .bento-card:hover {
            border-color: rgba(168, 85, 247, 0.6);
            box-shadow: inset 0 1px 20px rgba(168, 85, 247, 0.2), 0 0 30px rgba(126, 34, 206, 0.4);
            transform: translateY(-4px);
        }
        .purple-orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(80px);
            z-index: -1;
            animation: float 10s infinite alternate ease-in-out;
        }
        @keyframes float {
            0% { transform: translateY(0px) scale(1); }
            100% { transform: translateY(-30px) scale(1.1); }
        }
        .btn-primary {
            background: linear-gradient(90deg, #7e22ce, #a855f7);
            color: white;
            border: none;
            box-shadow: 0 0 20px rgba(168, 85, 247, 0.5);
            transition: all 0.3s;
        }
        .btn-primary:hover {
            box-shadow: 0 0 40px rgba(168, 85, 247, 0.8);
            transform: scale(1.05);
        }
        .btn-secondary {
            background: transparent;
            border: 1px solid rgba(168, 85, 247, 0.5);
            color: #d8b4fe;
            transition: all 0.3s;
        }
        .btn-secondary:hover {
            background: rgba(168, 85, 247, 0.1);
            border-color: #a855f7;
        }
        .text-glow {
            text-shadow: 0 0 30px rgba(168, 85, 247, 0.6);
        }
        
        /* YouTube Hover Preview scale fix */
        .yt-iframe-wrapper iframe {
            width: 100%;
            height: 100%;
            pointer-events: none;
        }
    </style>
</head>
<body class="bg-purple-glow bg-no-repeat bg-fixed">

<!-- Structured Background Grid -->
<div class="bg-grid"></div>

<!-- 3D Background Orbs -->
<div class="purple-orb w-[600px] h-[600px] bg-purple-900/30 top-[-200px] left-1/2 -translate-x-1/2"></div>
<div class="purple-orb w-[400px] h-[400px] bg-indigo-900/20 top-[40%] left-[-100px]"></div>
<div class="purple-orb w-[500px] h-[500px] bg-fuchsia-900/20 bottom-[-100px] right-[-100px]"></div>

<!-- Minimal Navbar -->
<nav class="fixed top-0 left-0 w-full h-[80px] z-50 bg-[#06010f]/80 backdrop-blur-xl border-b border-purple-500/10 flex items-center">
    <div class="flex justify-between items-center px-8 w-full max-w-7xl mx-auto h-full">
        <a class="text-xl font-display font-bold text-white tracking-tighter flex items-center gap-2" href="index.html">
            WIZARD STUDIO
        </a>
        <div class="hidden md:flex items-center gap-8 bg-surface/50 px-8 py-3 rounded-full border border-purple-500/20">
            <a class="font-display text-sm text-purple-200 hover:text-white transition-colors" href="index.html">Home</a>
            <a class="font-display text-sm text-purple-200 hover:text-white transition-colors" href="projects.html">Projects</a>
            <a class="font-display text-sm text-purple-200 hover:text-white transition-colors" href="services.html">Services & Process</a>
            <a class="font-display text-sm text-purple-200 hover:text-white transition-colors" href="about.html">About & Contact</a>
        </div>
        <a class="btn-primary font-display text-sm px-6 py-2.5 rounded-full" href="about.html#contact">Let's Talk →</a>
    </div>
</nav>
<main class="min-h-screen">
"""

footer = """
</main>
<footer class="w-full py-16 border-t border-purple-500/10 bg-[#06010f]/90 mt-32 relative z-10">
    <div class="max-w-7xl mx-auto px-8 flex flex-col items-center gap-8">
        <div class="text-xl font-display font-bold text-white flex items-center gap-2">
            WIZARD STUDIO
        </div>
        <div class="flex gap-8">
            <a class="text-purple-300 hover:text-white transition-colors" href="https://www.youtube.com/@networthdecode" target="_blank">YouTube Channel</a>
            <a class="text-purple-300 hover:text-white transition-colors" href="#">Instagram</a>
            <a class="text-purple-300 hover:text-white transition-colors" href="#">LinkedIn</a>
        </div>
        <p class="text-purple-500/50 text-sm">© 2024 Wizard Studio. All Rights Reserved.</p>
    </div>
</footer>

<script>
    // YouTube Hover Preview Logic
    document.querySelectorAll('.video-card').forEach(card => {
        let timer = null;
        
        card.addEventListener('mouseenter', () => {
            // Delay to prevent loading if user is just quickly scrolling past
            timer = setTimeout(() => {
                const vidId = card.getAttribute('data-vid');
                const container = card.querySelector('.video-container');
                if(!container.innerHTML) {
                    // Inject iframe. Autoplay=1, Mute=1, Controls=1, Loop=1
                    container.innerHTML = `<iframe class="w-full h-full object-cover" src="https://www.youtube.com/embed/${vidId}?autoplay=1&mute=1&controls=1&disablekb=1&fs=0&modestbranding=1&rel=0&loop=1&playlist=${vidId}&playsinline=1" frameborder="0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`;
                }
            }, 300); 
        });
        
        card.addEventListener('mouseleave', () => {
            clearTimeout(timer);
            const container = card.querySelector('.video-container');
            // Remove iframe completely to save memory/bandwidth
            container.innerHTML = '';
        });
    });
</script>

</body>
</html>
"""

page_index = """
<!-- Hero Section -->
<section class="relative pt-[160px] pb-32 px-8 w-full flex flex-col items-center text-center z-10 overflow-hidden">
    <!-- Smoky Background Image -->
    <div class="absolute inset-0 z-0">
        <img src="https://lh3.googleusercontent.com/aida-public/AB6AXuBqHfe7TAOJu-PwRqEsXJmQ6G7JxdP3HFJfWWeodn53HI0dceS0shddyguY6exLeAl0vs3TsE8v0-KAnMesPxeac9IjpS0OPHEi0-vi7rGg6F-z5UzSNZJS7R7P1xiEeWwd8VqYJB3_DBr2t8fTivjzTiYBdw5FXmVFVZJayArEDjpH6urm33B9YPiYnx6RH9LdM79KmIoFn4v4SMKjnRhIf51tNTDhFllF9mnhJUjc-yipaBA49dXNtXHrrYPDIWqXCWPTs-Jvh7o" class="w-full h-full object-cover opacity-30 mix-blend-lighten" alt="Cinematic Smoke Background">
        <div class="absolute inset-0 bg-gradient-to-t from-[#06010f] via-transparent to-[#06010f]/80"></div>
    </div>
    
    <div class="relative z-10 max-w-7xl mx-auto flex flex-col items-center">
    <div class="inline-flex items-center gap-2 px-4 py-2 rounded-full border border-purple-500/30 bg-purple-900/20 mb-8 backdrop-blur-md">
        <span class="w-2 h-2 rounded-full bg-fuchsia-400 animate-pulse shadow-[0_0_10px_#e879f9]"></span>
        <span class="font-display text-xs text-purple-200 uppercase tracking-widest">AVAILABLE FOR NEW PROJECTS</span>
    </div>
    
    <h1 class="font-display text-5xl md:text-7xl font-bold text-white mb-6 tracking-tight leading-tight max-w-4xl text-glow">
        Editing That Turns Raw Footage Into Stories
    </h1>
    
    <p class="text-xl text-purple-200/80 mb-12 max-w-2xl font-sans font-light">
        Crafting high-impact narratives for luxury brands, top-tier creators, and commercial productions with cinematic precision.
    </p>
    
    <div class="flex gap-4">
        <a href="projects.html" class="btn-primary px-8 py-4 rounded-full font-display text-lg flex items-center gap-2">Watch Showreel</a>
        <a href="about.html#contact" class="btn-secondary px-8 py-4 rounded-full font-display text-lg">Book a Call</a>
    </div>
    </div> <!-- Close relative z-10 wrapper -->

    <!-- YouTube Featured Video -->
    <div class="mt-24 w-full relative max-w-5xl mx-auto z-10">
        <div class="bento-card p-2 w-full overflow-hidden ring-1 ring-white/10 relative">
            <a href="https://youtu.be/hWD9UfYpwDc" target="_blank" class="video-card block w-full aspect-video rounded-2xl overflow-hidden relative cursor-pointer group" data-vid="hWD9UfYpwDc">
                <img src="https://img.youtube.com/vi/hWD9UfYpwDc/maxresdefault.jpg" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" alt="Showreel Thumbnail">
                <div class="absolute inset-0 bg-black/40 group-hover:bg-transparent transition-colors duration-500"></div>
                <div class="absolute inset-0 flex items-center justify-center opacity-100 group-hover:opacity-0 transition-opacity duration-300">
                    <span class="material-symbols-outlined text-7xl text-white/90 drop-shadow-[0_0_15px_rgba(168,85,247,0.8)]">play_circle</span>
                </div>
                <!-- Dynamic Iframe Container -->
                <div class="video-container yt-iframe-wrapper absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none"></div>
            </a>
        </div>
        <div class="text-center mt-6">
            <p class="text-sm text-purple-300 font-display tracking-widest uppercase">Hover to Preview Showreel</p>
        </div>
    </div>
</section>

<!-- Bento Grid Highlights -->
<section class="py-24 px-8 max-w-7xl mx-auto relative z-10">
    <div class="text-center mb-16">
        <h2 class="text-4xl font-display font-bold text-white mb-4">Post-Production Services</h2>
        <p class="text-purple-200/70">Comprehensive editing solutions tailored for high-end digital content.</p>
    </div>
    
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div class="bento-card p-8 flex flex-col justify-between h-[300px]">
            <div class="w-16 h-16 rounded-full bg-purple-900/50 flex items-center justify-center border border-purple-500/30 mb-6">
                <span class="material-symbols-outlined text-purple-300 text-3xl">movie_edit</span>
            </div>
            <div>
                <h3 class="text-xl font-display font-bold text-white mb-2">Offline Editing</h3>
                <p class="text-sm text-purple-300">Crafting the core narrative from raw footage. Focusing on pacing and rhythm.</p>
            </div>
        </div>
        <div class="bento-card p-8 flex flex-col justify-between h-[300px]">
             <div class="w-16 h-16 rounded-full bg-fuchsia-900/50 flex items-center justify-center border border-fuchsia-500/30 mb-6 shadow-[0_0_20px_rgba(217,70,239,0.3)]">
                <span class="material-symbols-outlined text-fuchsia-300 text-3xl">palette</span>
            </div>
            <div>
                <h3 class="text-xl font-display font-bold text-white mb-2">Color Grading</h3>
                <p class="text-sm text-purple-300">Elevating the visual aesthetic with professional color correction and creative grading.</p>
            </div>
        </div>
        <div class="bento-card p-8 flex flex-col justify-between h-[300px] relative overflow-hidden">
            <div class="absolute top-0 right-0 w-32 h-32 bg-purple-600/20 blur-2xl rounded-full"></div>
            <div class="w-16 h-16 rounded-full bg-indigo-900/50 flex items-center justify-center border border-indigo-500/30 mb-6">
                <span class="material-symbols-outlined text-indigo-300 text-3xl">graphic_eq</span>
            </div>
            <div>
                <h3 class="text-xl font-display font-bold text-white mb-2">Sound Design</h3>
                <p class="text-sm text-purple-300">Immersive audio post-production, layering effects and foley.</p>
            </div>
        </div>
    </div>
</section>
"""

page_projects = """
<!-- Portfolio Hero -->
<section class="pt-[160px] pb-16 px-8 max-w-7xl mx-auto text-center z-10 relative">
    <h1 class="text-6xl font-display font-bold text-white mb-6 tracking-tighter text-glow">
        Featured Work
    </h1>
    <p class="text-xl text-purple-300 mb-6">A curated selection of my most impactful edits for Net Worth Decode.</p>
    <a href="https://www.youtube.com/@networthdecode" target="_blank" class="inline-flex items-center gap-2 bg-red-600/20 text-red-400 border border-red-500/30 px-6 py-2 rounded-full font-display text-sm hover:bg-red-600/40 transition-colors">
        <span class="material-symbols-outlined text-lg">smart_display</span>
        Subscribe to Net Worth Decode
    </a>
</section>

<!-- Stats Row -->
<section class="py-8 px-8 max-w-4xl mx-auto grid grid-cols-4 text-center divide-x divide-purple-500/20 z-10 relative">
    <div>
        <p class="text-4xl font-display font-bold text-fuchsia-400 mb-2">50+</p>
        <p class="text-sm text-purple-300">Projects</p>
    </div>
    <div>
        <p class="text-4xl font-display font-bold text-purple-400 mb-2">10M</p>
        <p class="text-sm text-purple-300">Views Generated</p>
    </div>
    <div>
        <p class="text-4xl font-display font-bold text-indigo-400 mb-2">4K</p>
        <p class="text-sm text-purple-300">Delivery</p>
    </div>
    <div>
        <p class="text-4xl font-display font-bold text-purple-400 mb-2">24h</p>
        <p class="text-sm text-purple-300">Turnaround</p>
    </div>
</section>

<!-- Project Grid -->
<section class="py-16 px-8 max-w-7xl mx-auto z-10 relative">
    <p class="text-center text-sm font-display text-purple-400 uppercase tracking-widest mb-12">Hover to preview / Click to watch on YouTube.</p>
    
    <div class="grid grid-cols-1 md:grid-cols-2 gap-12">
        <!-- Video 1 -->
        <div class="bento-card p-6 flex flex-col gap-6">
            <a href="https://youtu.be/hWD9UfYpwDc" target="_blank" class="video-card block w-full aspect-video rounded-xl overflow-hidden relative cursor-pointer group" data-vid="hWD9UfYpwDc">
                <img src="https://img.youtube.com/vi/hWD9UfYpwDc/maxresdefault.jpg" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" alt="Project 1">
                <div class="absolute inset-0 bg-black/30 group-hover:bg-transparent transition-colors duration-500"></div>
                <div class="absolute inset-0 flex items-center justify-center opacity-100 group-hover:opacity-0 transition-opacity duration-300">
                    <span class="material-symbols-outlined text-6xl text-white/90 drop-shadow-lg">play_circle</span>
                </div>
                <div class="video-container yt-iframe-wrapper absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none"></div>
            </a>
            <div>
                <h2 class="text-2xl font-display font-bold text-white mb-2">The Billion Dollar Secret</h2>
                <p class="text-sm text-purple-300 mb-4">High-retention documentary style edit breaking down massive wealth creation.</p>
                <a href="https://youtu.be/hWD9UfYpwDc" target="_blank" class="text-primary hover:text-fuchsia-400 font-display text-sm tracking-widest uppercase flex items-center gap-1 transition-colors">Watch Full Video <span class="material-symbols-outlined text-sm">arrow_outward</span></a>
            </div>
        </div>
        
        <!-- Video 2 -->
        <div class="bento-card p-6 flex flex-col gap-6">
            <a href="https://youtu.be/uPH3TmIDKIw" target="_blank" class="video-card block w-full aspect-video rounded-xl overflow-hidden relative cursor-pointer group" data-vid="uPH3TmIDKIw">
                <img src="https://img.youtube.com/vi/uPH3TmIDKIw/maxresdefault.jpg" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" alt="Project 2">
                <div class="absolute inset-0 bg-black/30 group-hover:bg-transparent transition-colors duration-500"></div>
                <div class="absolute inset-0 flex items-center justify-center opacity-100 group-hover:opacity-0 transition-opacity duration-300">
                    <span class="material-symbols-outlined text-6xl text-white/90 drop-shadow-lg">play_circle</span>
                </div>
                <div class="video-container yt-iframe-wrapper absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none"></div>
            </a>
            <div>
                <h2 class="text-2xl font-display font-bold text-white mb-2">Behind The Fortune</h2>
                <p class="text-sm text-purple-300 mb-4">Dynamic cuts and immersive sound design to keep viewers engaged for the full duration.</p>
                <a href="https://youtu.be/uPH3TmIDKIw" target="_blank" class="text-primary hover:text-fuchsia-400 font-display text-sm tracking-widest uppercase flex items-center gap-1 transition-colors">Watch Full Video <span class="material-symbols-outlined text-sm">arrow_outward</span></a>
            </div>
        </div>

        <!-- Video 3 -->
        <div class="bento-card p-6 flex flex-col gap-6">
            <a href="https://youtu.be/zH1Kfz-BNU4" target="_blank" class="video-card block w-full aspect-video rounded-xl overflow-hidden relative cursor-pointer group" data-vid="zH1Kfz-BNU4">
                <img src="https://img.youtube.com/vi/zH1Kfz-BNU4/maxresdefault.jpg" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" alt="Project 3">
                <div class="absolute inset-0 bg-black/30 group-hover:bg-transparent transition-colors duration-500"></div>
                <div class="absolute inset-0 flex items-center justify-center opacity-100 group-hover:opacity-0 transition-opacity duration-300">
                    <span class="material-symbols-outlined text-6xl text-white/90 drop-shadow-lg">play_circle</span>
                </div>
                <div class="video-container yt-iframe-wrapper absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none"></div>
            </a>
            <div>
                <h2 class="text-2xl font-display font-bold text-white mb-2">Net Worth Revealed</h2>
                <p class="text-sm text-purple-300 mb-4">Visual storytelling combined with stark graphical overlays detailing financial data.</p>
                <a href="https://youtu.be/zH1Kfz-BNU4" target="_blank" class="text-primary hover:text-fuchsia-400 font-display text-sm tracking-widest uppercase flex items-center gap-1 transition-colors">Watch Full Video <span class="material-symbols-outlined text-sm">arrow_outward</span></a>
            </div>
        </div>

        <!-- Video 4 -->
        <div class="bento-card p-6 flex flex-col gap-6">
            <a href="https://youtu.be/suDSudNaMm8" target="_blank" class="video-card block w-full aspect-video rounded-xl overflow-hidden relative cursor-pointer group" data-vid="suDSudNaMm8">
                <img src="https://img.youtube.com/vi/suDSudNaMm8/maxresdefault.jpg" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" alt="Project 4">
                <div class="absolute inset-0 bg-black/30 group-hover:bg-transparent transition-colors duration-500"></div>
                <div class="absolute inset-0 flex items-center justify-center opacity-100 group-hover:opacity-0 transition-opacity duration-300">
                    <span class="material-symbols-outlined text-6xl text-white/90 drop-shadow-lg">play_circle</span>
                </div>
                <div class="video-container yt-iframe-wrapper absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none"></div>
            </a>
            <div>
                <h2 class="text-2xl font-display font-bold text-white mb-2">The Empire Builder</h2>
                <p class="text-sm text-purple-300 mb-4">Cinematic color grading and fast-paced motion graphics for maximum retention.</p>
                <a href="https://youtu.be/suDSudNaMm8" target="_blank" class="text-primary hover:text-fuchsia-400 font-display text-sm tracking-widest uppercase flex items-center gap-1 transition-colors">Watch Full Video <span class="material-symbols-outlined text-sm">arrow_outward</span></a>
            </div>
        </div>
        
        <!-- Video 5 (Spans full width) -->
        <div class="md:col-span-2 bento-card p-6 flex flex-col md:flex-row gap-8 items-center max-w-5xl mx-auto w-full">
            <a href="https://youtu.be/E5KFMxTyycQ" target="_blank" class="video-card block w-full md:w-3/5 aspect-video rounded-xl overflow-hidden relative cursor-pointer group" data-vid="E5KFMxTyycQ">
                <img src="https://img.youtube.com/vi/E5KFMxTyycQ/maxresdefault.jpg" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" alt="Project 5">
                <div class="absolute inset-0 bg-black/30 group-hover:bg-transparent transition-colors duration-500"></div>
                <div class="absolute inset-0 flex items-center justify-center opacity-100 group-hover:opacity-0 transition-opacity duration-300">
                    <span class="material-symbols-outlined text-6xl text-white/90 drop-shadow-lg">play_circle</span>
                </div>
                <div class="video-container yt-iframe-wrapper absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none"></div>
            </a>
            <div class="w-full md:w-2/5">
                <h2 class="text-3xl font-display font-bold text-white mb-4 leading-tight">Mastering The Game</h2>
                <p class="text-sm text-purple-300 mb-6">A masterclass in YouTube documentary editing. This video perfectly balances deep analysis with highly engaging visual hooks.</p>
                <a href="https://youtu.be/E5KFMxTyycQ" target="_blank" class="btn-primary w-full block text-center py-3 rounded-full font-display text-sm tracking-widest uppercase">Watch Featured Edit</a>
            </div>
        </div>

    </div>
</section>
"""

page_services = """
<!-- Services Hero -->
<section class="pt-[160px] pb-16 px-8 max-w-4xl mx-auto text-center z-10 relative">
    <h1 class="text-5xl md:text-6xl font-display font-bold text-white mb-6 tracking-tight text-glow">
        The Process
    </h1>
    <p class="text-lg text-purple-200/80 mb-10 font-light">
        A streamlined workflow designed to deliver premium results efficiently and collaboratively.
    </p>
</section>

<!-- Dashboard Mockup & Services -->
<section class="py-12 px-8 max-w-7xl mx-auto z-10 relative">
    <div class="bento-card p-2 md:p-8 relative">
        <div class="bg-[#0a0510] border border-purple-500/20 rounded-xl flex flex-col md:flex-row overflow-hidden">
            <!-- Sidebar -->
            <div class="w-full md:w-64 border-r border-purple-500/10 p-6 hidden md:block">
                <h3 class="text-xs text-purple-400 font-display mb-6 tracking-widest uppercase">Post-Production</h3>
                <ul class="space-y-4 text-sm text-purple-200">
                    <li class="flex items-center gap-3 text-white bg-purple-900/30 px-3 py-2 rounded-lg"><span class="material-symbols-outlined text-sm text-primary">movie_edit</span> Offline Editing</li>
                    <li class="flex items-center gap-3 hover:text-white transition-colors px-3 py-2"><span class="material-symbols-outlined text-sm">palette</span> Color Grading</li>
                    <li class="flex items-center gap-3 hover:text-white transition-colors px-3 py-2"><span class="material-symbols-outlined text-sm">graphic_eq</span> Sound Design</li>
                    <li class="flex items-center gap-3 hover:text-white transition-colors px-3 py-2"><span class="material-symbols-outlined text-sm">animation</span> Motion Graphics</li>
                </ul>
            </div>
            
            <!-- Main Content Area (Process) -->
            <div class="flex-1 p-6 md:p-12 relative overflow-hidden">
                <div class="absolute inset-0 bg-[radial-gradient(circle_at_bottom_right,rgba(168,85,247,0.1),transparent)]"></div>
                
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8 relative z-10">
                    <div class="bento-card p-6 bg-[#0d021f]/80 border-l-4 border-l-purple-500">
                        <h4 class="text-sm text-purple-400 mb-2">Phase 1</h4>
                        <p class="text-2xl font-display text-white mb-2">Discovery</p>
                        <p class="text-xs text-purple-300">Understanding your vision, target audience, and project goals before cutting a single frame.</p>
                    </div>
                    
                    <div class="bento-card p-6 bg-[#0d021f]/80 border-l-4 border-l-fuchsia-500">
                        <h4 class="text-sm text-purple-400 mb-2">Phase 2</h4>
                        <p class="text-2xl font-display text-white mb-2">Rough Cut</p>
                        <p class="text-xs text-purple-300">Structuring the narrative and pacing to ensure the core message hits hard.</p>
                    </div>

                    <div class="bento-card p-6 bg-[#0d021f]/80 border-l-4 border-l-indigo-500">
                        <h4 class="text-sm text-purple-400 mb-2">Phase 3</h4>
                        <p class="text-2xl font-display text-white mb-2">Revisions</p>
                        <p class="text-xs text-purple-300">Collaborative tweaking, incorporating VFX, motion graphics, and advanced sound design.</p>
                    </div>

                    <div class="bento-card p-6 bg-[#0d021f]/80 border-l-4 border-l-purple-400">
                        <h4 class="text-sm text-purple-400 mb-2">Phase 4</h4>
                        <p class="text-2xl font-display text-white mb-2">Final Polish</p>
                        <p class="text-xs text-purple-300">Color grading, audio mastering, and exporting in all required formats.</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
"""

page_about = """
<!-- About Hero -->
<section class="pt-[160px] pb-16 px-8 max-w-3xl mx-auto text-center z-10 relative">
    <h1 class="text-5xl md:text-6xl font-display font-bold text-white mb-6 tracking-tight text-glow">
        Behind the Console
    </h1>
    <p class="text-lg text-purple-200/80 mb-12 font-light">
        With over 5 years of experience cutting high-end commercial and digital content, Wizard Studio specializes in creating visual narratives that don't just look cinematic, but evoke genuine emotion.
    </p>
</section>

<section class="px-8 max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-12 z-10 relative mb-24">
    <div class="bento-card p-2 h-[500px] overflow-hidden relative group">
        <img src="https://images.unsplash.com/photo-1574717024653-61fd2cf4d44d?q=80&w=1000&auto=format&fit=crop" class="w-full h-full object-cover filter brightness-75 contrast-125 saturate-50 group-hover:scale-105 transition-transform duration-700" alt="Editor">
        <div class="absolute inset-0 bg-gradient-to-t from-[#06010f] to-transparent"></div>
        <div class="absolute bottom-8 left-8">
            <h3 class="text-3xl font-display font-bold text-white mb-2">The Architect</h3>
            <p class="text-purple-300">Every frame matters.</p>
        </div>
    </div>
    
    <div class="flex flex-col justify-center gap-6">
        <div class="bento-card p-8">
            <span class="material-symbols-outlined text-4xl text-fuchsia-400 mb-4 block">format_quote</span>
            <p class="text-lg text-white font-light italic mb-6">"Wizard Studio's pacing and color grading completely elevated our channel. They delivered a cinematic masterpiece ahead of schedule."</p>
            <div class="flex items-center gap-4">
                <div class="w-10 h-10 rounded-full bg-purple-800"></div>
                <div>
                    <p class="text-sm font-bold text-white">Net Worth Decode</p>
                    <p class="text-xs text-purple-400">YouTube Channel</p>
                </div>
            </div>
        </div>
        
        <div class="grid grid-cols-2 gap-6">
            <div class="bento-card p-6 text-center">
                 <p class="text-xl font-display font-bold text-white mb-2">Premiere Pro</p>
                 <p class="text-xs text-purple-400">Expert</p>
            </div>
            <div class="bento-card p-6 text-center">
                 <p class="text-xl font-display font-bold text-white mb-2">DaVinci Resolve</p>
                 <p class="text-xs text-purple-400">Color Grading</p>
            </div>
            <div class="bento-card p-6 text-center">
                 <p class="text-xl font-display font-bold text-white mb-2">After Effects</p>
                 <p class="text-xs text-purple-400">VFX & Motion</p>
            </div>
            <div class="bento-card p-6 text-center">
                 <p class="text-xl font-display font-bold text-white mb-2">Audition</p>
                 <p class="text-xs text-purple-400">Sound Mixing</p>
            </div>
        </div>
    </div>
</section>

<!-- Contact Form -->
<section class="py-16 px-8 max-w-4xl mx-auto z-10 relative" id="contact">
    <div class="bento-card p-12 text-center relative overflow-hidden">
        <div class="absolute top-0 right-0 w-64 h-64 bg-fuchsia-600/20 blur-[100px] rounded-full"></div>
        <h2 class="text-4xl font-display font-bold text-white mb-4 relative z-10">Ready to Make Your Next Video Stand Out?</h2>
        <p class="text-purple-300 mb-10 relative z-10">Let's discuss your project requirements and see how we can elevate your visual storytelling.</p>
        
        <form class="text-left space-y-6 relative z-10">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                    <label class="block text-xs font-display text-purple-400 mb-2 uppercase tracking-widest">Name</label>
                    <input type="text" class="w-full bg-[#06010f]/50 border border-purple-500/30 rounded-lg p-4 text-white focus:border-fuchsia-400 focus:ring-1 focus:ring-fuchsia-400 outline-none transition-all">
                </div>
                <div>
                    <label class="block text-xs font-display text-purple-400 mb-2 uppercase tracking-widest">Email</label>
                    <input type="email" class="w-full bg-[#06010f]/50 border border-purple-500/30 rounded-lg p-4 text-white focus:border-fuchsia-400 focus:ring-1 focus:ring-fuchsia-400 outline-none transition-all">
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                    <label class="block text-xs font-display text-purple-400 mb-2 uppercase tracking-widest">Project Type</label>
                    <select class="w-full bg-[#06010f]/50 border border-purple-500/30 rounded-lg p-4 text-white focus:border-fuchsia-400 focus:ring-1 focus:ring-fuchsia-400 outline-none transition-all">
                        <option>Commercial</option>
                        <option>YouTube</option>
                        <option>Music Video</option>
                        <option>Documentary</option>
                    </select>
                </div>
                <div>
                    <label class="block text-xs font-display text-purple-400 mb-2 uppercase tracking-widest">Budget</label>
                    <select class="w-full bg-[#06010f]/50 border border-purple-500/30 rounded-lg p-4 text-white focus:border-fuchsia-400 focus:ring-1 focus:ring-fuchsia-400 outline-none transition-all">
                        <option>$1k - $3k</option>
                        <option>$3k - $10k</option>
                        <option>$10k+</option>
                    </select>
                </div>
            </div>
            <div>
                <label class="block text-xs font-display text-purple-400 mb-2 uppercase tracking-widest">Message</label>
                <textarea rows="4" class="w-full bg-[#06010f]/50 border border-purple-500/30 rounded-lg p-4 text-white focus:border-fuchsia-400 focus:ring-1 focus:ring-fuchsia-400 outline-none transition-all"></textarea>
            </div>
            <button type="button" class="w-full btn-primary py-4 rounded-lg font-display text-lg tracking-wide mt-4 shadow-[0_0_30px_rgba(168,85,247,0.4)]">Send Inquiry</button>
        </form>
    </div>
</section>
"""

pages = {
    'index.html': page_index,
    'projects.html': page_projects,
    'services.html': page_services,
    'about.html': page_about
}

for filename, content in pages.items():
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(base_head + content + footer)

print("Applied pristine build: disabled controls, enabled perfect cinematic hover previews, entire card clickable.")
