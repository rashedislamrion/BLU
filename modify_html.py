import re

with open('/Users/rashedislam/Desktop/BLU/code.html', 'r') as f:
    html = f.read()

# BODY
html = html.replace(
    '<body class="bg-background text-on-background font-body-md overflow-x-hidden selection:bg-primary-container selection:text-white">',
    '<body class="antialiased bg-[#FFFFFF] text-[#1A0A0E] font-body-md overflow-x-hidden selection:bg-[#D4165E] selection:text-white">'
)

# NAVBAR
html = html.replace(
    '<nav class="fixed top-0 z-50 w-full transition-all duration-300 bg-surface/10 backdrop-blur-xl border-b border-white/20">',
    '<nav class="sticky top-0 z-[9999] w-full transition-all duration-300 bg-[rgba(255,255,255,0.92)] backdrop-blur-[20px] border-b border-[rgba(212,22,94,0.10)]">'
)
html = html.replace(
    '<div class="text-display-lg font-display-lg font-black text-primary italic">BLU</div>',
    '<div class="text-display-lg font-display-lg font-black text-[#D4165E] italic">BLU</div>'
)
html = html.replace(
    '<a class="text-primary border-b-2 border-primary scale-95 transition-transform duration-150" href="#">Shop</a>',
    '<a class="text-[#D4165E] font-[500] transition-colors duration-200" href="#">Shop</a>'
)
html = html.replace(
    '<a class="text-on-surface hover:text-primary transition-colors" href="#">Story</a>',
    '<a class="text-[#1A0A0E] font-[500] hover:text-[#D4165E] transition-colors duration-200" href="#">Story</a>'
)
html = html.replace(
    '<a class="text-on-surface hover:text-primary transition-colors" href="#">Reviews</a>',
    '<a class="text-[#1A0A0E] font-[500] hover:text-[#D4165E] transition-colors duration-200" href="#">Reviews</a>'
)
html = html.replace(
    '<button class="hidden md:block text-label-bold font-label-bold uppercase tracking-wider text-on-surface hover:text-primary transition-colors">Login</button>',
    '<button class="hidden md:block text-label-bold font-label-bold uppercase tracking-wider text-[#1A0A0E] font-[500] hover:text-[#D4165E] transition-colors duration-200 cursor-pointer">Login</button>'
)
html = html.replace(
    '<button class="bg-primary-container text-white text-label-bold font-label-bold uppercase px-6 py-3 rounded-DEFAULT hover:bg-primary-container/90 transition-colors shadow-[0_0_15px_rgba(212,22,94,0.3)]">Get BLU</button>',
    '<button class="bg-[#D4165E] text-white text-label-bold font-label-bold uppercase px-6 py-3 rounded-[6px] font-[700] hover:bg-[#b01050] hover:shadow-[0_4px_20px_rgba(212,22,94,0.35)] transition-all duration-300 cursor-pointer">Get BLU</button>'
)

# HERO INTRO
html = html.replace(
    '<div id="intro-overlay" class="absolute inset-0 z-10 flex flex-col items-center justify-center overflow-hidden" style="background: linear-gradient(135deg, #1a0a0e 0%, #3d0a1a 50%, #1a0a0e 100%);">',
    '<div id="intro-overlay" class="absolute inset-0 z-10 flex flex-col items-center justify-center overflow-hidden" style="background: linear-gradient(135deg, #120608 0%, #2d0a18 50%, #120608 100%);">'
)
# Fix blobs
blobs = [
    ('<div class="absolute w-[40vw] h-[40vw] rounded-full bg-[#D4165E] opacity-10 blur-[100px] animate-float-slow" style="top: 10%; left: 20%;"></div>',
     '<div class="absolute w-[40vw] h-[40vw] rounded-full bg-[#D4165E] opacity-[0.10] blur-[100px] animate-float-slow" style="top: 10%; left: 20%;"></div>'),
    ('<div class="absolute w-[30vw] h-[30vw] rounded-full bg-[#D4165E] opacity-10 blur-[80px] animate-float-medium delay-1000" style="bottom: 20%; right: 10%;"></div>',
     '<div class="absolute w-[30vw] h-[30vw] rounded-full bg-[#D4165E] opacity-[0.12] blur-[80px] animate-float-medium delay-1000" style="bottom: 20%; right: 10%;"></div>'),
    ('<div class="absolute w-[25vw] h-[25vw] rounded-full bg-[#D4165E] opacity-10 blur-[60px] animate-float-slow delay-2000" style="top: 30%; right: 30%;"></div>',
     '<div class="absolute w-[25vw] h-[25vw] rounded-full bg-[#D4165E] opacity-[0.08] blur-[60px] animate-float-slow delay-2000" style="top: 30%; right: 30%;"></div>'),
    ('<div class="absolute w-[35vw] h-[35vw] rounded-full bg-[#D4165E] opacity-15 blur-[90px] animate-float-medium delay-500" style="bottom: 10%; left: 10%;"></div>',
     '<div class="absolute w-[35vw] h-[35vw] rounded-full bg-[#D4165E] opacity-[0.12] blur-[90px] animate-float-medium delay-500" style="bottom: 10%; left: 10%;"></div>'),
    ('<div class="absolute w-[20vw] h-[20vw] rounded-full bg-[#D4165E] opacity-10 blur-[70px] animate-float-slow delay-3000" style="top: 50%; left: 50%; transform: translate(-50%, -50%);"></div>',
     '<div class="absolute w-[20vw] h-[20vw] rounded-full bg-[#D4165E] opacity-[0.10] blur-[70px] animate-float-slow delay-3000" style="top: 50%; left: 50%; transform: translate(-50%, -50%);"></div>'),
    ('<div class="absolute w-[45vw] h-[45vw] rounded-full bg-[#D4165E] opacity-8 blur-[110px] animate-float-medium delay-1500" style="top: -10%; right: -10%;"></div>',
     '<div class="absolute w-[45vw] h-[45vw] rounded-full bg-[#D4165E] opacity-[0.07] blur-[110px] animate-float-medium delay-1500" style="top: -10%; right: -10%;"></div>')
]
for old_blob, new_blob in blobs:
    html = html.replace(old_blob, new_blob)

html = html.replace(
    '<div class="font-label-bold uppercase text-[#D4165E] mb-6" style="letter-spacing: 0.3em; font-size: 13px;">\n            ⚡ ELECTROLYTE DRINK · LYCHEE EDITION\n        </div>',
    '<div class="font-label-bold uppercase text-[#D4165E] mb-6 bg-[rgba(212,22,94,0.12)] border border-[rgba(212,22,94,0.3)] rounded-[20px] px-4 py-2" style="letter-spacing: 0.3em; font-size: 13px;">\n            ⚡ ELECTROLYTE DRINK · LYCHEE EDITION\n        </div>'
)
html = html.replace(
    '<h1 class="font-display-xl font-black text-white leading-none mb-6 drop-shadow-2xl" style="font-size: clamp(48px, 8vw, 110px);">',
    '<h1 class="font-display-xl font-black text-[#FFFFFF] leading-none mb-6 drop-shadow-2xl" style="font-size: clamp(48px, 8vw, 110px);">'
)
html = html.replace(
    '<p class="font-body-md text-white/60 max-w-xl mx-auto" style="font-size: clamp(16px, 2vw, 22px);">',
    '<p class="font-body-md text-[rgba(255,255,255,0.55)] max-w-xl mx-auto" style="font-size: clamp(16px, 2vw, 22px);">'
)
html = html.replace(
    '<div class="w-6 h-10 border-2 border-white/40 rounded-full flex justify-center p-1 mb-3">',
    '<div class="w-6 h-10 border-2 border-white rounded-full flex justify-center p-1 mb-3">'
)
html = html.replace(
    '<div class="text-white/80 font-label-bold uppercase" style="font-size: 11px; letter-spacing: 0.4em;">',
    '<div class="text-white font-label-bold uppercase" style="font-size: 11px; letter-spacing: 0.4em;">'
)

# WHY BLU SECTION
html = html.replace(
    '<section class="py-section-gap-mobile md:py-section-gap-desktop px-4 md:px-8 max-w-container-max-width mx-auto">',
    '<section class="py-[80px] bg-[#FDF0F3]">\n<div class="px-4 md:px-8 max-w-container-max-width mx-auto">'
)
html = html.replace(
    '<h2 class="text-headline-lg font-headline-lg text-on-background mb-4">Why BLU?</h2>',
    '<h2 class="text-headline-lg font-headline-lg text-[#1A0A0E] font-[800] mb-4">Why BLU?</h2>'
)
html = html.replace(
    '<div class="w-24 h-1 bg-primary-container mx-auto"></div>',
    '<div class="w-24 h-1 bg-[#D4165E] mx-auto rounded-full"></div>'
)
html = html.replace(
    '<div class="glass-card-dark rounded-xl p-8 flex flex-col items-center text-center group hover:-translate-y-2 transition-transform duration-300">',
    '<div class="bg-[#FFFFFF] border border-[rgba(212,22,94,0.10)] rounded-[16px] shadow-[0_4px_24px_rgba(212,22,94,0.08)] hover:shadow-[0_8px_40px_rgba(212,22,94,0.15)] hover:-translate-y-1 transition-all duration-300 ease p-8 flex flex-col items-center text-center group cursor-pointer">'
)
html = html.replace(
    '<div class="w-16 h-16 rounded-full bg-primary-container/20 flex items-center justify-center mb-6 group-hover:bg-primary-container/30 transition-colors">',
    '<div class="w-16 h-16 rounded-full bg-[rgba(212,22,94,0.08)] flex items-center justify-center mb-6 transition-colors duration-300">'
)
html = html.replace(
    '<span class="material-symbols-outlined text-4xl text-primary-container" style="font-variation-settings: \'FILL\' 1;">bolt</span>',
    '<span class="material-symbols-outlined text-4xl text-[#D4165E]" style="font-variation-settings: \'FILL\' 1;">bolt</span>'
)
html = html.replace(
    '<span class="material-symbols-outlined text-4xl text-primary-container" style="font-variation-settings: \'FILL\' 1;">block</span>',
    '<span class="material-symbols-outlined text-4xl text-[#D4165E]" style="font-variation-settings: \'FILL\' 1;">block</span>'
)
html = html.replace(
    '<span class="material-symbols-outlined text-4xl text-primary-container" style="font-variation-settings: \'FILL\' 1;">eco</span>',
    '<span class="material-symbols-outlined text-4xl text-[#D4165E]" style="font-variation-settings: \'FILL\' 1;">eco</span>'
)
html = html.replace(
    '<h3 class="text-headline-md font-headline-md text-on-background mb-3">Superior Electrolytes</h3>',
    '<h3 class="text-headline-md font-headline-md text-[#1A0A0E] font-[700] mb-3">Superior Electrolytes</h3>'
)
html = html.replace(
    '<h3 class="text-headline-md font-headline-md text-on-background mb-3">Zero Sugar</h3>',
    '<h3 class="text-headline-md font-headline-md text-[#1A0A0E] font-[700] mb-3">Zero Sugar</h3>'
)
html = html.replace(
    '<h3 class="text-headline-md font-headline-md text-on-background mb-3">100% Natural Flavor</h3>',
    '<h3 class="text-headline-md font-headline-md text-[#1A0A0E] font-[700] mb-3">100% Natural Flavor</h3>'
)
html = html.replace(
    '<p class="text-body-md font-body-md text-on-surface-variant">Rapid hydration formula designed for peak performance and recovery.</p>',
    '<p class="text-body-md font-body-md text-[#6B2D42]">Rapid hydration formula designed for peak performance and recovery.</p>'
)
html = html.replace(
    '<p class="text-body-md font-body-md text-on-surface-variant">Clean energy without the crash. Sweetened naturally.</p>',
    '<p class="text-body-md font-body-md text-[#6B2D42]">Clean energy without the crash. Sweetened naturally.</p>'
)
html = html.replace(
    '<p class="text-body-md font-body-md text-on-surface-variant">Real lychee extract for a refreshing, authentic taste experience.</p>',
    '<p class="text-body-md font-body-md text-[#6B2D42]">Real lychee extract for a refreshing, authentic taste experience.</p>'
)

# At the end of why blu section: we added a <div>, so close it.
html = html.replace(
    '</div>\n</section>\n<!-- Flavor Showcase -->',
    '</div>\n</div>\n</section>\n<!-- Flavor Showcase -->'
)


# FEATURED PRODUCT SECTION
html = html.replace(
    '<section class="py-section-gap-mobile md:py-section-gap-desktop bg-surface-container">',
    '<section class="py-[80px] bg-[#FFFFFF]">'
)
html = html.replace(
    '<div class="absolute inset-0 bg-primary-container/10 blur-3xl rounded-full scale-75 group-hover:scale-90 transition-transform duration-700"></div>',
    '<div class="absolute inset-0 bg-[rgba(212,22,94,0.15)] blur-3xl rounded-full scale-75 group-hover:scale-90 transition-transform duration-700"></div>'
)
html = html.replace(
    '<img alt="BLU Lychee Bottle" class="relative z-10 w-full max-w-md mx-auto drop-shadow-2xl rounded-xl object-contain"',
    '<img alt="BLU Lychee Bottle" class="relative z-10 w-full max-w-md mx-auto drop-shadow-xl rounded-[16px] object-contain"'
)
html = html.replace(
    '<div class="absolute top-8 -right-4 md:right-8 z-20 glass-card px-4 py-2 rounded-full border border-white">',
    '<div class="absolute top-8 -right-4 md:right-8 z-20 bg-[#D4165E] text-white px-4 py-2 rounded-[20px] shadow-[0_4px_16px_rgba(212,22,94,0.2)]">'
)
html = html.replace(
    '<span class="text-label-bold font-label-bold text-primary-container uppercase tracking-wide">Lychee Flavor</span>',
    '<span class="text-[12px] font-[700] uppercase tracking-wide">Lychee Flavor</span>'
)
html = html.replace(
    '<span class="text-label-bold font-label-bold text-primary-container tracking-widest uppercase mb-2 block">Featured Product</span>',
    '<span class="text-[#D4165E] font-[700] tracking-widest uppercase mb-2 block" style="letter-spacing: 0.2em;">Featured Product</span>'
)
html = html.replace(
    '<h2 class="text-headline-lg font-headline-lg text-on-background mb-4">The Lychee Rush</h2>',
    '<h2 class="text-headline-lg font-headline-lg text-[#1A0A0E] font-[800] mb-4">The Lychee Rush</h2>'
)
html = html.replace(
    '<p class="text-body-lg font-body-lg text-on-surface-variant">Experience the perfect balance of exotic lychee sweetness and essential electrolytes. Crafted for those who demand both performance and extraordinary taste.</p>',
    '<p class="text-body-lg font-body-lg text-[#6B2D42]">Experience the perfect balance of exotic lychee sweetness and essential electrolytes. Crafted for those who demand both performance and extraordinary taste.</p>'
)
html = html.replace(
    '<div class="flex items-center gap-6 pb-6 border-b border-outline-variant">',
    '<div class="flex items-center gap-6 pb-6 border-b border-[rgba(212,22,94,0.12)]">'
)
html = html.replace(
    '<p class="text-label-bold font-label-bold text-on-surface-variant uppercase">Volume</p>',
    '<p class="text-[12px] font-[700] text-[#B08090] uppercase">Volume</p>'
)
html = html.replace(
    '<p class="text-headline-md font-headline-md text-on-background">250ml</p>',
    '<p class="text-headline-md font-headline-md text-[#1A0A0E] font-[700]">250ml</p>'
)
html = html.replace(
    '<div class="h-12 w-px bg-outline-variant"></div>',
    '<div class="h-12 w-px bg-[rgba(212,22,94,0.12)]"></div>'
)
html = html.replace(
    '<p class="text-label-bold font-label-bold text-on-surface-variant uppercase">Price</p>',
    '<p class="text-[12px] font-[700] text-[#B08090] uppercase">Price</p>'
)
html = html.replace(
    '<p class="text-headline-md font-headline-md text-on-background">৳180</p>',
    '<p class="text-[#D4165E] font-[800] text-[28px]">৳180</p>'
)
html = html.replace(
    '<button class="w-full sm:w-auto bg-primary-container text-white px-12 py-4 rounded-DEFAULT text-label-bold font-label-bold uppercase tracking-wider hover:bg-primary-container/90 hover:shadow-[0_0_20px_rgba(212,22,94,0.4)] transition-all duration-300 flex items-center justify-center gap-3">',
    '<button class="w-full sm:w-auto bg-[#D4165E] text-white px-[32px] py-[14px] rounded-[8px] font-[700] uppercase tracking-wider hover:bg-[#b01050] hover:shadow-[0_6px_24px_rgba(212,22,94,0.4)] transition-all duration-300 ease cursor-pointer flex items-center justify-center gap-3">'
)

# MARQUEE
html = html.replace(
    '<section class="bg-[#1A1A1A] py-6 overflow-hidden flex items-center">',
    '<section class="bg-[#120608] h-[52px] overflow-hidden flex items-center">'
)
html = html.replace(
    '<div class="flex whitespace-nowrap animate-marquee">',
    '<div class="flex whitespace-nowrap animate-marquee items-center h-full">'
)
html = html.replace(
    '<div class="flex items-center text-headline-md font-headline-md text-white tracking-widest uppercase px-4">',
    '<div class="flex items-center text-[#FFFFFF] font-[700] uppercase px-4" style="letter-spacing: 0.15em;">'
)
html = html.replace(
    '<span class="text-primary-container mx-8">·</span>',
    '<span class="text-[#D4165E] mx-8">·</span>'
)

# TESTIMONIALS
html = html.replace(
    '<section class="py-section-gap-mobile md:py-section-gap-desktop bg-tertiary-fixed/30 px-4 md:px-8">',
    '<section class="py-[80px] bg-[#FDF0F3] px-4 md:px-8">'
)
html = html.replace(
    '<h2 class="text-headline-lg font-headline-lg text-on-background mb-4">Community Fuel</h2>',
    '<h2 class="text-headline-lg font-headline-lg text-[#1A0A0E] font-[800] mb-4">Community Fuel</h2>'
)
html = html.replace(
    '<div class="glass-card rounded-xl p-8 relative">',
    '<div class="bg-[#FFFFFF] border border-[rgba(212,22,94,0.08)] rounded-[16px] shadow-[0_2px_16px_rgba(212,22,94,0.06)] p-8 relative hover:-translate-y-1 transition-transform duration-300 ease cursor-pointer">'
)
html = html.replace(
    '<div class="flex text-primary-container mb-4">',
    '<div class="flex text-[#D4165E] mb-4">'
)
html = html.replace(
    '<p class="text-body-lg font-body-lg text-on-surface-variant italic mb-6">"Finally an electrolyte drink that doesn\'t taste artificial. The lychee flavor is incredibly refreshing post-workout."</p>',
    '<p class="text-body-lg font-body-lg text-[#6B2D42] italic mb-6">"Finally an electrolyte drink that doesn\'t taste artificial. The lychee flavor is incredibly refreshing post-workout."</p>'
)
html = html.replace(
    '<p class="text-body-lg font-body-lg text-on-surface-variant italic mb-6">"I\'ve ditched my regular sports drinks for BLU. Zero sugar crash and the energy feels much cleaner."</p>',
    '<p class="text-body-lg font-body-lg text-[#6B2D42] italic mb-6">"I\'ve ditched my regular sports drinks for BLU. Zero sugar crash and the energy feels much cleaner."</p>'
)
html = html.replace(
    '<p class="text-body-lg font-body-lg text-on-surface-variant italic mb-6">"The packaging caught my eye, but the taste kept me coming back. It\'s my go-to for afternoon slumps."</p>',
    '<p class="text-body-lg font-body-lg text-[#6B2D42] italic mb-6">"The packaging caught my eye, but the taste kept me coming back. It\'s my go-to for afternoon slumps."</p>'
)
html = html.replace(
    '<p class="text-label-bold font-label-bold text-on-background">Sarah J.</p>',
    '<p class="text-[#1A0A0E] font-[700]">Sarah J.</p>'
)
html = html.replace(
    '<p class="text-label-bold font-label-bold text-on-background">Mike T.</p>',
    '<p class="text-[#1A0A0E] font-[700]">Mike T.</p>'
)
html = html.replace(
    '<p class="text-label-bold font-label-bold text-on-background">Elena R.</p>',
    '<p class="text-[#1A0A0E] font-[700]">Elena R.</p>'
)
html = html.replace(
    '<p class="text-body-md font-body-md text-on-surface-variant text-sm">Triathlete</p>',
    '<p class="text-[#B08090] text-sm">Triathlete</p>'
)
html = html.replace(
    '<p class="text-body-md font-body-md text-on-surface-variant text-sm">CrossFit Coach</p>',
    '<p class="text-[#B08090] text-sm">CrossFit Coach</p>'
)
html = html.replace(
    '<p class="text-body-md font-body-md text-on-surface-variant text-sm">Yoga Instructor</p>',
    '<p class="text-[#B08090] text-sm">Yoga Instructor</p>'
)

# Avatar
html = html.replace(
    '<img alt="Avatar" class="w-12 h-12 rounded-full object-cover border-2 border-primary-container"',
    '<div class="w-12 h-12 rounded-full p-[2px] bg-gradient-to-br from-[#D4165E] to-[#ff6b9d]"><img alt="Avatar" class="w-full h-full rounded-full object-cover bg-white"'
)
html = html.replace(
    'src="https://lh3.googleusercontent.com/aida-public/AB6AXuAZhhXdtPzp0j8HCGnuUkz1DvnDHStIgK2UFYLYAQaclXIEWLdBwAqeKXfWGcchuXkftsH0GJ97O2p5g1uSDCmTtfZ3213LYL4o-OAaoKV8_APi5Z8VA4lC-Ply2I8zv3lIsEPckdJ8xCQahXKQeIsZWnNa0af9GxxlSi3x1y_ANo5RExKIz55wY0eKpCgaRH9pDF1X9mLOJdeMzIloDatftiRFwxCVmSBWQLZ55yGgR9IKmuyMPtDsVvM2goCu6mCLUE4RitUzguzY"/>',
    'src="https://lh3.googleusercontent.com/aida-public/AB6AXuAZhhXdtPzp0j8HCGnuUkz1DvnDHStIgK2UFYLYAQaclXIEWLdBwAqeKXfWGcchuXkftsH0GJ97O2p5g1uSDCmTtfZ3213LYL4o-OAaoKV8_APi5Z8VA4lC-Ply2I8zv3lIsEPckdJ8xCQahXKQeIsZWnNa0af9GxxlSi3x1y_ANo5RExKIz55wY0eKpCgaRH9pDF1X9mLOJdeMzIloDatftiRFwxCVmSBWQLZ55yGgR9IKmuyMPtDsVvM2goCu6mCLUE4RitUzguzY"/></div>'
)
html = html.replace(
    'src="https://lh3.googleusercontent.com/aida-public/AB6AXuA9RN7zIOpXnwQSwjLVwQnV31veH5RTU14Ysefq40XIUvlkdFqx6Dd2pq3zlxLh1YTT1fscUk_eammjTksER3bMWuvm6EzdpHMTiULIqYmagQEPm3uW8GOWMwJx7_8nip125PawRoTK5ThekRjd7USiK3rI8V-AfJTApE4reAY8JngLcDTT5BzKqFCIdtsd_0COrTtC5czJi2snR1YMbGnajtvRtphqHD9PhlYb1GVKgxweQLiOT7FM_ripM4ZmHO95fcrgPire_SuH"/>',
    'src="https://lh3.googleusercontent.com/aida-public/AB6AXuA9RN7zIOpXnwQSwjLVwQnV31veH5RTU14Ysefq40XIUvlkdFqx6Dd2pq3zlxLh1YTT1fscUk_eammjTksER3bMWuvm6EzdpHMTiULIqYmagQEPm3uW8GOWMwJx7_8nip125PawRoTK5ThekRjd7USiK3rI8V-AfJTApE4reAY8JngLcDTT5BzKqFCIdtsd_0COrTtC5czJi2snR1YMbGnajtvRtphqHD9PhlYb1GVKgxweQLiOT7FM_ripM4ZmHO95fcrgPire_SuH"/></div>'
)
html = html.replace(
    'src="https://lh3.googleusercontent.com/aida-public/AB6AXuCcJrYnB22paNN8hXcUmyXnArOUiKJWrYasFxwz3y2EY2gAckftM5SeOrqjFOnW6pBOvhxE9MQvQx_7l29fVsDsbKbbP-htLTQD7ejYs6BGB7ZVx6LqCAmmgyLW7QP7tChheouJpWrI3oDbDyc4hL0e4xqkQi4Pr3INJIsx2yDFhzFeiFfOa0s34dgouCQxrtZHdSQI3jew6GUuqyyS0_9ojCIxZENI2KTZWhGMc2Q6fjjmeg2RP4go4BZhOhPAHTfuamDIMBpfsmhZ"/>',
    'src="https://lh3.googleusercontent.com/aida-public/AB6AXuCcJrYnB22paNN8hXcUmyXnArOUiKJWrYasFxwz3y2EY2gAckftM5SeOrqjFOnW6pBOvhxE9MQvQx_7l29fVsDsbKbbP-htLTQD7ejYs6BGB7ZVx6LqCAmmgyLW7QP7tChheouJpWrI3oDbDyc4hL0e4xqkQi4Pr3INJIsx2yDFhzFeiFfOa0s34dgouCQxrtZHdSQI3jew6GUuqyyS0_9ojCIxZENI2KTZWhGMc2Q6fjjmeg2RP4go4BZhOhPAHTfuamDIMBpfsmhZ"/></div>'
)


# FOOTER
html = html.replace(
    '<footer class="bg-inverse-surface w-full py-16 border-t border-secondary/30 relative">',
    '<footer class="bg-[#120608] w-full py-[80px] border-t border-[rgba(212,22,94,0.15)] relative">'
)
html = html.replace(
    '<div class="absolute top-0 left-0 w-full h-1 bg-primary-container"></div>',
    '<div class="absolute top-0 left-0 w-full h-1 bg-[#D4165E]"></div>'
)
html = html.replace(
    '<div class="text-headline-md font-headline-md font-black text-secondary-container">',
    '<div class="text-headline-md font-headline-md font-[900] text-[#D4165E]">'
)
html = html.replace(
    '<div class="flex flex-wrap gap-6 md:justify-end text-label-bold font-label-bold text-surface-variant">',
    '<div class="flex flex-wrap gap-6 md:justify-end text-[rgba(255,255,255,0.6)] font-[700]">'
)
html = html.replace(
    '<a class="hover:text-secondary-container hover:opacity-80 transition-all duration-300" href="#">Privacy</a>',
    '<a class="hover:text-[#FFFFFF] transition-colors duration-200" href="#">Privacy</a>'
)
html = html.replace(
    '<a class="hover:text-secondary-container hover:opacity-80 transition-all duration-300" href="#">Terms</a>',
    '<a class="hover:text-[#FFFFFF] transition-colors duration-200" href="#">Terms</a>'
)
html = html.replace(
    '<a class="hover:text-secondary-container hover:opacity-80 transition-all duration-300" href="#">Shipping</a>',
    '<a class="hover:text-[#FFFFFF] transition-colors duration-200" href="#">Shipping</a>'
)
html = html.replace(
    '<a class="hover:text-secondary-container hover:opacity-80 transition-all duration-300" href="#">Contact</a>',
    '<a class="hover:text-[#FFFFFF] transition-colors duration-200" href="#">Contact</a>'
)
html = html.replace(
    '<div class="md:col-span-2 mt-8 pt-8 border-t border-surface-variant/20 text-body-md font-body-md text-surface-variant/60 text-center md:text-left">',
    '<div class="md:col-span-2 mt-8 pt-8 border-t border-[rgba(212,22,94,0.15)] text-body-md font-body-md text-[rgba(255,255,255,0.35)] text-center md:text-left">'
)

with open('/Users/rashedislam/Desktop/BLU/code.html', 'w') as f:
    f.write(html)
print("Done")
