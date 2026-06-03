#!/usr/bin/env python3
"""Generate all project pages for Frost Construction."""

import os

BASE = "/Users/adamchamberlain/Documents/Nefolo/Claude/frost-construction"

PROJECTS = [
    {
        "slug": "project-maidenhead-garage",
        "title": "Garage Conversion & Block Paved Driveway",
        "location": "Maidenhead, Berkshire",
        "type": "Garage Conversion",
        "date": "July 2023",
        "desc": "Frost Construction transformed a redundant garage into a stylish, fully habitable living area whilst simultaneously overhauling the front of the property with a new block-paved driveway. The conversion was designed to integrate seamlessly with the existing home — matching materials, finishes and proportions throughout. The driveway provides a durable, low-maintenance surface that dramatically lifts the property's kerb appeal.",
        "hero": "maidenhead-garage-1.jpg",
        "images": ["maidenhead-garage-2.jpg","maidenhead-garage-3.jpg","maidenhead-garage-4.jpg","maidenhead-garage-5.jpg","maidenhead-garage-6.jpg"],
        "prev": None,
        "next": "project-caversham",
    },
    {
        "slug": "project-caversham",
        "title": "Two Storey Extension & Home Renovation",
        "location": "Caversham, Reading",
        "type": "Extension · Renovation",
        "date": "July 2023",
        "desc": "A comprehensive two-storey extension paired with a full internal renovation transformed this Caversham semi into a spacious, light-filled family home. Our team managed all structural work, a complete interior redesign, new kitchen installation and modifications throughout to improve natural light and flow. The result is a home that feels entirely new whilst sitting naturally on the existing street.",
        "hero": "caversham-1.jpg",
        "images": ["caversham-2.jpg","caversham-3.jpg","caversham-4.jpg","caversham-5.jpg","caversham-6.jpg"],
        "prev": "project-maidenhead-garage",
        "next": "project-wargrave",
    },
    {
        "slug": "project-wargrave",
        "title": "Apartment Renovation",
        "location": "Wargrave, Berkshire",
        "type": "Renovation",
        "date": "June 2023",
        "desc": "A full apartment renovation in the heart of Wargrave, turning a dated flat into a contemporary, bright living space. The scope included a complete interior refurbishment, new kitchen and bathroom installations, and bespoke joinery designed to maximise every inch of space. Premium finishes were specified throughout, with close attention paid to detail — the kind of result you notice the moment you walk through the door.",
        "hero": "wargrave-1.jpg",
        "images": ["wargrave-2.jpg","wargrave-3.jpg","wargrave-4.jpg","wargrave-5.jpg","wargrave-6.jpg"],
        "prev": "project-caversham",
        "next": "project-cookham",
    },
    {
        "slug": "project-cookham",
        "title": "Whole House Restoration",
        "location": "Cookham, Berkshire",
        "type": "Renovation · Restoration",
        "date": "June 2023",
        "desc": "A full restoration of a beautiful period property in Cookham, blending traditional craftsmanship with contemporary building methods. Structural repairs, complete interior refurbishment, new plumbing and electrics, and custom finishes were delivered throughout — all whilst preserving the original character and charm of the building. The result is a home that feels as it always should have: timeless.",
        "hero": "cookham-1.jpg",
        "images": ["cookham-2.jpg","cookham-3.jpg","cookham-4.jpg","cookham-5.jpg","cookham-6.jpg"],
        "prev": "project-wargrave",
        "next": "project-marlow",
    },
    {
        "slug": "project-marlow",
        "title": "Two Storey Extension",
        "location": "Marlow, Buckinghamshire",
        "type": "Extension",
        "date": "June 2023",
        "desc": "A two-storey rear extension that adds substantial, well-considered living space to a family home in Marlow. Designed to integrate naturally with the existing property, the extension provides a new ground-floor kitchen and dining area alongside a large additional bedroom above. Clean lines, quality materials and careful detailing throughout make this feel like it was always part of the original build.",
        "hero": "marlow-1.jpg",
        "images": ["marlow-2.jpg","marlow-3.jpg","marlow-4.jpg","marlow-5.jpg","marlow-6.jpg"],
        "prev": "project-cookham",
        "next": "project-maidenhead-office",
    },
    {
        "slug": "project-maidenhead-office",
        "title": "Garage Conversion — Home Office",
        "location": "Maidenhead, Berkshire",
        "type": "Garage Conversion",
        "date": "June 2023",
        "desc": "An unused garage converted into a dedicated, professional-grade home office. The project included full insulation, bespoke joinery, a considered lighting scheme and high-quality finishing throughout. The space now feels calm, focused and entirely fit for purpose — a world away from the cold, cluttered garage it replaced.",
        "hero": "maidenhead-office-1.jpg",
        "images": ["maidenhead-office-2.jpg","maidenhead-office-3.jpg","maidenhead-office-4.jpg","maidenhead-office-5.jpg","maidenhead-office-6.jpg"],
        "prev": "project-marlow",
        "next": "project-fifield",
    },
    {
        "slug": "project-fifield",
        "title": "Kitchen & Family Room Extension",
        "location": "Fifield, Berkshire",
        "type": "Extension · Kitchen",
        "date": "June 2023",
        "desc": "A stunning kitchen and family room extension that opens the back of this Fifield home into a generous, light-drenched open-plan space. Modern kitchen installation, bespoke joinery, and carefully placed glazing bring the outside in and give the family a space they genuinely live in. The extension integrates so naturally with the original house that you'd never know it wasn't always there.",
        "hero": "fifield-1.jpg",
        "images": ["fifield-2.jpg","fifield-3.jpg","fifield-4.jpg"],
        "prev": "project-maidenhead-office",
        "next": None,
    },
]

NAV_HTML = """  <nav id="navbar">
    <a href="index.html" class="nav-logo">
      <img src="images/logo-red.png" id="navLogo" alt="Frost Construction" style="height:38px;width:auto;">
    </a>
    <ul class="nav-links">
      <li><a href="index.html#services">Services</a></li>
      <li><a href="index.html#about">About</a></li>
      <li><a href="projects.html">Projects</a></li>
      <li><a href="index.html#testimonials">Reviews</a></li>
      <li><a href="index.html#areas">Areas</a></li>
      <li><a href="index.html#contact" class="nav-cta">Get a Quote</a></li>
    </ul>
    <div class="hamburger" id="hamburger" onclick="toggleMenu()">
      <span></span><span></span><span></span>
    </div>
  </nav>
  <div class="mobile-menu" id="mobileMenu">
    <a href="index.html" onclick="toggleMenu()">Home</a>
    <a href="projects.html" onclick="toggleMenu()">Projects</a>
    <a href="index.html#contact" onclick="toggleMenu()">Get a Quote</a>
  </div>"""

FOOTER_HTML = """  <footer>
    <div class="footer-inner">
      <div class="footer-brand">
        <img src="images/logo-red.png" alt="Frost Construction" style="height:34px;width:auto;filter:brightness(0) invert(1);">
        <p>Premium building services across Berkshire. Est. 2016 by Gavin Frost.<br>St John Frost Group Ltd · Reg. 10493831</p>
      </div>
      <div class="footer-links">
        <a href="index.html">Home</a>
        <a href="projects.html">Projects</a>
        <a href="index.html#about">About</a>
        <a href="index.html#contact">Contact</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2025 St John Frost Group Ltd · All rights reserved</p>
      <p>Back-office &amp; client tools by <a href="https://agentrify.com" target="_blank" rel="noopener">Agentrify</a> · UK AI automation</p>
    </div>
  </footer>"""

SHARED_CSS = """
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    :root {
      --red: #CC0000; --red-light: #e60000;
      --bg: #ffffff; --bg-alt: #f7f5f2; --bg-warm: #f0ede8;
      --dark: #1a1a1a; --text: #3a3a3a; --muted: #6b6b6b; --faint: #9a9a9a;
      --border: #e2dfd9; --border-light: #ece9e4;
      --transition: 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    html { scroll-behavior: smooth; }
    body { font-family: 'Inter', sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; overflow-x: hidden; }
    ::-webkit-scrollbar { width: 4px; }
    ::-webkit-scrollbar-track { background: var(--bg-alt); }
    ::-webkit-scrollbar-thumb { background: var(--red); border-radius: 2px; }

    /* NAV */
    nav { position: fixed; top:0; left:0; right:0; z-index:1000; padding:1.5rem 2rem; display:flex; align-items:center; justify-content:space-between; transition: background var(--transition), padding var(--transition), box-shadow var(--transition); }
    nav.scrolled { background:rgba(255,255,255,0.97); padding:0.9rem 2rem; box-shadow:0 1px 0 var(--border); backdrop-filter:blur(12px); }
    .nav-logo { display:flex; align-items:center; text-decoration:none; }
    .nav-links { display:flex; align-items:center; gap:2rem; list-style:none; }
    .nav-links a { text-decoration:none; color:rgba(255,255,255,0.85); font-size:0.82rem; font-weight:500; letter-spacing:0.08em; text-transform:uppercase; transition:color var(--transition); position:relative; }
    nav.scrolled .nav-links a { color:var(--muted); }
    .nav-links a::after { content:''; position:absolute; bottom:-4px; left:0; right:100%; height:1px; background:var(--red); transition:right var(--transition); }
    .nav-links a:hover { color:white; }
    nav.scrolled .nav-links a:hover { color:var(--dark); }
    .nav-links a:hover::after { right:0; }
    .nav-cta { background:var(--red)!important; color:white!important; padding:0.55rem 1.4rem; letter-spacing:0.06em!important; }
    .nav-cta::after { display:none!important; }
    .nav-cta:hover { background:var(--red-light)!important; }
    .hamburger { display:none; flex-direction:column; gap:5px; cursor:pointer; padding:4px; }
    .hamburger span { display:block; width:24px; height:2px; background:white; transition:all var(--transition); }
    nav.scrolled .hamburger span { background:var(--dark); }
    .hamburger.open span:nth-child(1) { transform:translateY(7px) rotate(45deg); }
    .hamburger.open span:nth-child(2) { opacity:0; }
    .hamburger.open span:nth-child(3) { transform:translateY(-7px) rotate(-45deg); }
    .mobile-menu { position:fixed; top:0; left:0; right:0; bottom:0; background:rgba(255,255,255,0.98); backdrop-filter:blur(20px); z-index:999; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:2.5rem; transform:translateX(100%); transition:transform 0.4s cubic-bezier(0.4,0,0.2,1); }
    .mobile-menu.open { transform:translateX(0); }
    .mobile-menu a { text-decoration:none; color:var(--dark); font-size:2rem; font-weight:700; transition:color var(--transition); }
    .mobile-menu a:hover { color:var(--red); }

    /* PROJECT HERO */
    .project-hero { position:relative; height:70vh; min-height:480px; overflow:hidden; }
    .project-hero img { width:100%; height:100%; object-fit:cover; display:block; }
    .project-hero-overlay { position:absolute; inset:0; background:linear-gradient(to top, rgba(15,15,15,0.75) 0%, rgba(15,15,15,0.1) 60%); }
    .project-hero-content { position:absolute; bottom:3rem; left:0; right:0; max-width:1200px; margin:0 auto; padding:0 2rem; }
    .project-breadcrumb { display:inline-flex; align-items:center; gap:0.5rem; color:rgba(255,255,255,0.7); font-size:0.78rem; letter-spacing:0.06em; margin-bottom:1rem; text-decoration:none; transition:color var(--transition); }
    .project-breadcrumb:hover { color:white; }
    .project-breadcrumb svg { width:14px; height:14px; }
    .project-hero h1 { font-family:'Cormorant Garamond', serif; font-size:clamp(2.2rem,5vw,4rem); font-weight:300; color:white; line-height:1.1; }

    /* META BAR */
    .project-meta { background:var(--dark); padding:1.5rem 2rem; }
    .project-meta-inner { max-width:1200px; margin:0 auto; display:flex; gap:3rem; flex-wrap:wrap; }
    .meta-item strong { display:block; font-size:0.68rem; letter-spacing:0.15em; text-transform:uppercase; color:var(--faint); margin-bottom:0.2rem; }
    .meta-item span { font-size:0.9rem; color:white; }
    .meta-divider { width:1px; background:rgba(255,255,255,0.1); }

    /* CONTENT */
    .project-body { max-width:1200px; margin:0 auto; padding:5rem 2rem; }
    .project-desc { font-size:1.1rem; color:var(--muted); line-height:1.9; max-width:740px; margin-bottom:4rem; font-weight:300; }

    /* GALLERY */
    .gallery-label { font-size:0.72rem; font-weight:600; letter-spacing:0.2em; text-transform:uppercase; color:var(--red); margin-bottom:1.5rem; display:flex; align-items:center; gap:0.75rem; }
    .gallery-label::before { content:''; width:28px; height:1px; background:var(--red); }
    .gallery-grid { display:grid; grid-template-columns:repeat(3, 1fr); gap:8px; }
    .gallery-grid.cols-2 { grid-template-columns:repeat(2, 1fr); }
    .gallery-item { overflow:hidden; cursor:pointer; aspect-ratio:4/3; }
    .gallery-item img { width:100%; height:100%; object-fit:cover; display:block; transition:transform 0.6s cubic-bezier(0.4,0,0.2,1); }
    .gallery-item:hover img { transform:scale(1.05); }

    /* LIGHTBOX */
    .lightbox { display:none; position:fixed; inset:0; background:rgba(0,0,0,0.95); z-index:9999; align-items:center; justify-content:center; }
    .lightbox.active { display:flex; }
    .lightbox img { max-width:90vw; max-height:90vh; object-fit:contain; }
    .lightbox-close { position:absolute; top:1.5rem; right:1.5rem; color:white; font-size:2rem; cursor:pointer; line-height:1; opacity:0.7; transition:opacity var(--transition); background:none; border:none; }
    .lightbox-close:hover { opacity:1; }
    .lightbox-prev, .lightbox-next { position:absolute; top:50%; transform:translateY(-50%); color:white; font-size:2rem; cursor:pointer; background:none; border:none; opacity:0.6; padding:1rem; transition:opacity var(--transition); }
    .lightbox-prev:hover, .lightbox-next:hover { opacity:1; }
    .lightbox-prev { left:1rem; }
    .lightbox-next { right:1rem; }

    /* PROJECT NAV */
    .project-nav { border-top:1px solid var(--border); padding:3rem 2rem; }
    .project-nav-inner { max-width:1200px; margin:0 auto; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:1rem; }
    .project-nav-link { text-decoration:none; display:flex; align-items:center; gap:0.75rem; color:var(--muted); font-size:0.85rem; transition:color var(--transition); }
    .project-nav-link:hover { color:var(--dark); }
    .project-nav-link svg { width:18px; height:18px; }
    .project-nav-link strong { display:block; font-size:0.78rem; letter-spacing:0.08em; text-transform:uppercase; color:var(--faint); margin-bottom:0.15rem; }
    .project-nav-link span { font-size:0.95rem; font-weight:600; color:var(--dark); }
    .all-projects-btn { text-decoration:none; font-size:0.78rem; font-weight:600; letter-spacing:0.1em; text-transform:uppercase; color:var(--red); border:1px solid var(--red); padding:0.55rem 1.2rem; transition:all var(--transition); }
    .all-projects-btn:hover { background:var(--red); color:white; }

    /* CTA STRIP */
    .project-cta { background:var(--bg-warm); padding:5rem 2rem; text-align:center; }
    .project-cta h2 { font-family:'Cormorant Garamond', serif; font-size:clamp(2rem,4vw,3rem); font-weight:300; color:var(--dark); margin-bottom:1rem; }
    .project-cta p { color:var(--muted); margin-bottom:2rem; font-size:1rem; }
    .btn-red { display:inline-flex; align-items:center; gap:0.5rem; padding:0.9rem 2.2rem; background:var(--red); color:white; text-decoration:none; font-size:0.82rem; font-weight:600; letter-spacing:0.1em; text-transform:uppercase; transition:all var(--transition); }
    .btn-red:hover { background:var(--red-light); transform:translateY(-2px); box-shadow:0 8px 30px rgba(204,0,0,0.35); }

    /* FOOTER */
    footer { background:var(--dark); padding:3rem 2rem 1.5rem; }
    .footer-inner { max-width:1200px; margin:0 auto; display:flex; align-items:flex-start; justify-content:space-between; gap:2rem; padding-bottom:2rem; border-bottom:1px solid rgba(255,255,255,0.08); flex-wrap:wrap; margin-bottom:1.5rem; }
    .footer-brand p { color:rgba(255,255,255,0.4); font-size:0.82rem; line-height:1.7; margin-top:0.75rem; }
    .footer-links { display:flex; gap:2rem; flex-wrap:wrap; }
    .footer-links a { text-decoration:none; color:rgba(255,255,255,0.4); font-size:0.85rem; transition:color var(--transition); }
    .footer-links a:hover { color:white; }
    .footer-bottom { max-width:1200px; margin:0 auto; display:flex; justify-content:space-between; flex-wrap:wrap; gap:0.5rem; }
    .footer-bottom p { color:rgba(255,255,255,0.25); font-size:0.75rem; }
    .footer-bottom a { color:rgba(255,255,255,0.4); text-decoration:underline; text-underline-offset:3px; }
    .footer-bottom a:hover { color:white; }

    /* RESPONSIVE */
    @media (max-width:768px) {
      .nav-links { display:none; }
      .hamburger { display:flex; }
      .gallery-grid { grid-template-columns:1fr 1fr; }
      .project-meta-inner { gap:1.5rem; }
      .meta-divider { display:none; }
      .project-nav-inner { flex-direction:column; align-items:flex-start; }
    }
    @media (max-width:480px) {
      .gallery-grid { grid-template-columns:1fr; }
      .project-hero { height:55vh; }
    }
"""

SHARED_JS = """
    const navbar = document.getElementById('navbar');
    const navLogo = document.getElementById('navLogo');
    const RED_LOGO = 'images/logo-red.png';
    const BLACK_LOGO = 'images/logo-black.png';
    window.addEventListener('scroll', () => {
      const scrolled = window.scrollY > 60;
      navbar.classList.toggle('scrolled', scrolled);
      if (navLogo) navLogo.src = scrolled ? BLACK_LOGO : RED_LOGO;
    }, { passive: true });
    function toggleMenu() {
      document.getElementById('hamburger').classList.toggle('open');
      document.getElementById('mobileMenu').classList.toggle('open');
      document.body.style.overflow = document.getElementById('mobileMenu').classList.contains('open') ? 'hidden' : '';
    }

    // Lightbox
    const allImgs = [...document.querySelectorAll('.gallery-item img')];
    const heroImg = document.querySelector('.project-hero img');
    const lbImgs = heroImg ? [heroImg, ...allImgs.map(i => i.src)] : allImgs.map(i => i.src);
    let currentLb = 0;
    const lb = document.getElementById('lightbox');
    const lbImg = document.getElementById('lbImg');
    function openLightbox(src) {
      currentLb = lbImgs.indexOf(src);
      if (currentLb < 0) currentLb = 0;
      lbImg.src = src;
      lb.classList.add('active');
      document.body.style.overflow = 'hidden';
    }
    function closeLightbox() { lb.classList.remove('active'); document.body.style.overflow = ''; }
    function lbPrev() { currentLb = (currentLb - 1 + lbImgs.length) % lbImgs.length; lbImg.src = lbImgs[currentLb]; }
    function lbNext() { currentLb = (currentLb + 1) % lbImgs.length; lbImg.src = lbImgs[currentLb]; }
    document.querySelectorAll('.gallery-item').forEach(item => {
      item.addEventListener('click', () => openLightbox(item.querySelector('img').src));
    });
    if (heroImg) heroImg.style.cursor = 'pointer';
    if (heroImg) heroImg.addEventListener('click', () => openLightbox(heroImg.src));
    document.addEventListener('keydown', e => {
      if (!lb.classList.contains('active')) return;
      if (e.key === 'Escape') closeLightbox();
      if (e.key === 'ArrowLeft') lbPrev();
      if (e.key === 'ArrowRight') lbNext();
    });
"""

def gallery_cols(n):
    return "cols-2" if n <= 2 else ""

def project_nav_html(p):
    prev_html = ""
    next_html = ""
    if p["prev"]:
        prev_project = next(x for x in PROJECTS if x["slug"] == p["prev"])
        prev_html = f"""<a href="{p['prev']}.html" class="project-nav-link">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 12H5M12 5l-7 7 7 7"/></svg>
        <div><strong>Previous</strong><span>{prev_project['title']}</span></div>
      </a>"""
    else:
        prev_html = '<div></div>'

    if p["next"]:
        next_project = next(x for x in PROJECTS if x["slug"] == p["next"])
        next_html = f"""<a href="{p['next']}.html" class="project-nav-link" style="text-align:right;flex-direction:row-reverse;">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
        <div><strong>Next</strong><span>{next_project['title']}</span></div>
      </a>"""
    else:
        next_html = '<div></div>'

    return f"""<div class="project-nav">
    <div class="project-nav-inner">
      {prev_html}
      <a href="projects.html" class="all-projects-btn">All Projects</a>
      {next_html}
    </div>
  </div>"""

def gallery_html(images, cols_class):
    items = "\n        ".join(
        f'<div class="gallery-item"><img src="images/{img}" alt="" loading="lazy"></div>'
        for img in images
    )
    return f'<div class="gallery-grid {cols_class}">\n        {items}\n      </div>'

def generate_project_page(p):
    cols_class = gallery_cols(len(p["images"]))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{p['title']} – {p['location']} | Frost Construction</title>
  <meta name="description" content="Frost Construction — {p['title']} in {p['location']}.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&display=swap" rel="stylesheet">
  <style>{SHARED_CSS}
  </style>
</head>
<body>

{NAV_HTML}

  <!-- HERO -->
  <section class="project-hero">
    <img src="images/{p['hero']}" alt="{p['title']} – {p['location']}">
    <div class="project-hero-overlay"></div>
    <div class="project-hero-content">
      <a href="projects.html" class="project-breadcrumb">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 12H5M12 5l-7 7 7 7"/></svg>
        All Projects
      </a>
      <h1>{p['title']}</h1>
    </div>
  </section>

  <!-- META -->
  <div class="project-meta">
    <div class="project-meta-inner">
      <div class="meta-item"><strong>Location</strong><span>{p['location']}</span></div>
      <div class="meta-divider"></div>
      <div class="meta-item"><strong>Type</strong><span>{p['type']}</span></div>
      <div class="meta-divider"></div>
      <div class="meta-item"><strong>Completed</strong><span>{p['date']}</span></div>
    </div>
  </div>

  <!-- BODY -->
  <div class="project-body">
    <p class="project-desc">{p['desc']}</p>
    <div class="gallery-label">Project Photography</div>
    {gallery_html(p['images'], cols_class)}
  </div>

  {project_nav_html(p)}

  <!-- CTA -->
  <div class="project-cta">
    <h2>Inspired by this project?</h2>
    <p>Get in touch for a free, no-obligation quote on your own home.</p>
    <a href="index.html#contact" class="btn-red">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
      Start Your Project
    </a>
  </div>

  <!-- LIGHTBOX -->
  <div class="lightbox" id="lightbox" onclick="closeLightbox()">
    <button class="lightbox-close" onclick="closeLightbox()">&#x2715;</button>
    <button class="lightbox-prev" onclick="event.stopPropagation();lbPrev()">&#8592;</button>
    <img id="lbImg" src="" alt="" onclick="event.stopPropagation()">
    <button class="lightbox-next" onclick="event.stopPropagation();lbNext()">&#8594;</button>
  </div>

{FOOTER_HTML}

  <script>
    {SHARED_JS}
  </script>
</body>
</html>
"""

# Generate all project pages
for p in PROJECTS:
    path = os.path.join(BASE, f"{p['slug']}.html")
    html = generate_project_page(p)
    with open(path, "w") as f:
        f.write(html)
    print(f"✓ {p['slug']}.html")

# Generate projects listing page
listing_cards = ""
for p in PROJECTS:
    type_tags = " · ".join(f'<span class="tag">{t.strip()}</span>' for t in p["type"].split("·"))
    listing_cards += f"""
    <a href="{p['slug']}.html" class="project-card">
      <div class="project-card-img">
        <img src="images/{p['hero']}" alt="{p['title']}" loading="lazy">
        <div class="project-card-overlay">
          <span>View Project →</span>
        </div>
      </div>
      <div class="project-card-info">
        <div class="project-tags">{type_tags}</div>
        <h3>{p['title']}</h3>
        <p class="project-loc">
          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/></svg>
          {p['location']}
        </p>
      </div>
    </a>"""

listing_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Projects | Frost Construction</title>
  <meta name="description" content="View all Frost Construction projects — extensions, renovations, garage conversions and more across Berkshire.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Bebas+Neue&family=Cormorant+Garamond:wght@300;400&display=swap" rel="stylesheet">
  <style>{SHARED_CSS}
    /* LISTING PAGE */
    .listing-hero {{ padding: 10rem 2rem 5rem; background: var(--bg-alt); text-align:center; border-bottom:1px solid var(--border-light); }}
    .listing-label {{ display:inline-flex; align-items:center; gap:0.75rem; font-size:0.72rem; font-weight:600; letter-spacing:0.2em; text-transform:uppercase; color:var(--red); margin-bottom:1rem; }}
    .listing-label::before,.listing-label::after {{ content:''; width:28px; height:1px; background:var(--red); }}
    .listing-hero h1 {{ font-family:'Bebas Neue', sans-serif; font-size:clamp(3rem,7vw,5.5rem); color:var(--dark); letter-spacing:0.03em; line-height:1; margin-bottom:1rem; }}
    .listing-hero p {{ color:var(--muted); font-size:1rem; max-width:480px; margin:0 auto; }}
    .listing-grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(340px,1fr)); gap:2px; background:var(--border-light); max-width:1200px; margin:0 auto; padding:4rem 2rem; }}
    .project-card {{ text-decoration:none; background:var(--bg); display:flex; flex-direction:column; transition:box-shadow var(--transition); }}
    .project-card:hover {{ box-shadow:0 8px 40px rgba(0,0,0,0.12); }}
    .project-card-img {{ overflow:hidden; position:relative; aspect-ratio:4/3; }}
    .project-card-img img {{ width:100%; height:100%; object-fit:cover; display:block; transition:transform 0.6s cubic-bezier(0.4,0,0.2,1); }}
    .project-card:hover .project-card-img img {{ transform:scale(1.05); }}
    .project-card-overlay {{ position:absolute; inset:0; background:rgba(0,0,0,0.5); display:flex; align-items:center; justify-content:center; opacity:0; transition:opacity var(--transition); }}
    .project-card:hover .project-card-overlay {{ opacity:1; }}
    .project-card-overlay span {{ color:white; font-size:0.85rem; font-weight:600; letter-spacing:0.1em; text-transform:uppercase; }}
    .project-card-info {{ padding:1.5rem; }}
    .project-tags {{ display:flex; gap:0.4rem; flex-wrap:wrap; margin-bottom:0.6rem; }}
    .tag {{ font-size:0.7rem; font-weight:600; letter-spacing:0.1em; text-transform:uppercase; color:var(--red); background:rgba(204,0,0,0.06); padding:0.2rem 0.6rem; }}
    .project-card-info h3 {{ font-size:1.05rem; font-weight:700; color:var(--dark); margin-bottom:0.4rem; line-height:1.3; }}
    .project-loc {{ display:flex; align-items:center; gap:0.3rem; font-size:0.8rem; color:var(--faint); }}
    @media (max-width:768px) {{
      .listing-grid {{ grid-template-columns:1fr; padding:2rem 1.25rem; }}
    }}
  </style>
</head>
<body>

{NAV_HTML}

  <div class="listing-hero">
    <div class="listing-label">Portfolio</div>
    <h1>Our Projects</h1>
    <p>A selection of recent builds, extensions, conversions and renovations across Berkshire and the Thames Valley.</p>
  </div>

  <div class="listing-grid">
    {listing_cards}
  </div>

{FOOTER_HTML}

  <script>
    const navbar = document.getElementById('navbar');
    const navLogo = document.getElementById('navLogo');
    const RED_LOGO = 'images/logo-red.png';
    const BLACK_LOGO = 'images/logo-black.png';
    window.addEventListener('scroll', () => {{
      const scrolled = window.scrollY > 60;
      navbar.classList.toggle('scrolled', scrolled);
      if (navLogo) navLogo.src = scrolled ? BLACK_LOGO : RED_LOGO;
    }}, {{ passive: true }});
    function toggleMenu() {{
      document.getElementById('hamburger').classList.toggle('open');
      document.getElementById('mobileMenu').classList.toggle('open');
      document.body.style.overflow = document.getElementById('mobileMenu').classList.contains('open') ? 'hidden' : '';
    }}
  </script>
</body>
</html>
"""

with open(os.path.join(BASE, "projects.html"), "w") as f:
    f.write(listing_page)
print("✓ projects.html")
print("Done!")
