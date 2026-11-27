import json, html, pathlib
P=pathlib.Path(__file__).parent
PUBLIC_REPOS='https://github.com/s-creator01?tab=repositories'
projects=json.loads((P/'projects.json').read_text())
esc=lambda s:html.escape(str(s),quote=True)
external=lambda url,label,cls='':f'<a class="{cls}" href="{esc(url)}" target="_blank" rel="noopener noreferrer">{label} <span aria-hidden="true">↗</span></a>'
PROJECT_CATEGORIES = {'superpotli': 'apps', 'remind': 'apps', 'stech': 'apps', 'craft': 'tools', 'learn': 'learning'}
def output(path, content):
 dest = P / path / 'index.html' if path else P / 'index.html'
 dest.parent.mkdir(parents=True, exist_ok=True)
 dest.write_text(content)

def layout(title, desc, body, *, support=False):
 support_current = ' aria-current="page"' if support else ''
 return f'''<!doctype html>
<html lang="en">
<head>
 <meta charset="utf-8">
 <meta name="viewport" content="width=device-width,initial-scale=1">
 <title>{esc(title)} | S Projects</title>
 <meta name="description" content="{esc(desc)}">
 <meta property="og:type" content="website">
 <meta property="og:title" content="{esc(title)} | S Projects">
 <meta property="og:description" content="{esc(desc)}">
 <meta name="twitter:card" content="summary">
 <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
 <link rel="stylesheet" href="/assets/style.css">
 <script src="/assets/main.js" defer></script>
</head>
<body>
 <a class="skip" href="#main">Skip to content</a>
 <header class="site-header wrap">
  <a class="brand" href="/" aria-label="S Projects home"><span class="brand-mark" aria-hidden="true">S</span><span>S Projects</span></a>
  <div class="site-controls">
   <button class="theme-toggle" type="button" aria-label="Switch to dark theme" aria-pressed="false">
    <span class="theme-toggle-icon" aria-hidden="true">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M20.8 14.2A8.3 8.3 0 0 1 9.8 3.2 8.5 8.5 0 1 0 20.8 14.2Z"/></svg></span>
    <span class="theme-toggle-label" aria-hidden="true">Dark mode</span>
   </button>
   <a class="support-link" href="/support/"{support_current}>Support</a>
  </div>
 </header>
 <main id="main">{body}</main>
 <footer class="site-footer wrap">
  <a class="brand small" href="/"><span class="brand-mark" aria-hidden="true">S</span><span>S Projects</span></a>
  <a class="footer-support" href="/support/">Support</a>
 </footer>
</body>
</html>'''

def write(path, title, desc, body):
 output(path, layout(title, desc, body, support=path == 'support'))

def redirect(path, destination):
 url = esc(destination)
 output(path, f'''<!doctype html>
<html lang="en">
<head>
 <meta charset="utf-8">
 <meta name="viewport" content="width=device-width,initial-scale=1">
 <meta name="robots" content="noindex">
 <meta http-equiv="refresh" content="0;url={url}">
 <title>Continue to S Projects</title>
</head>
<body><p><a href="{url}">Continue to the page</a></p></body>
</html>''')
def intro(kicker,title,text):return f'<section class="page-intro wrap"><p class="eyebrow">{kicker}</p><h1>{title}</h1><p>{text}</p></section>'
def home_card(project):
 feature = project.get('home_feature', {'headline': project['short']})

 name = esc(project['name'])
 kind = project['id']
 title_id = esc(project['slug']) + '-feature-title'
 category = PROJECT_CATEGORIES[kind]
 destination = f'/projects/{project["slug"]}/'
 action = 'Explore project'
 secondary = ''
 if kind in ('craft', 'superpotli'):
  destination = project['website']
  action = 'Explore tools' if kind == 'craft' else f'Explore {project["name"]}'
 if kind == 'craft':
  secondary = f'<a class="project-feature-link project-feature-link-secondary" href="{esc(project["source"])}">View on GitHub</a>'
 artwork = feature.get('artwork', project['logo'])
 supporting = feature.get('supporting_text', feature.get('pricing'))
 supporting_line = f'\n     <p class="project-feature-supporting">{esc(supporting)}</p>' if supporting else ''
 return f'''<article class="project-feature project-feature-{kind}" data-category="{category}" aria-labelledby="{title_id}">
   <div class="project-feature-copy">
     <span class="project-feature-status">{esc(feature.get('status', project['status']))}</span>
     <h3 id="{title_id}">{name}</h3>
     <p class="project-feature-headline">{esc(feature['headline'])}</p>{supporting_line}
     <div class="project-feature-actions">
       <a class="project-feature-link" href="{esc(destination)}">{esc(action)} <span aria-hidden="true">→</span></a>{secondary}
     </div>
   </div>
   <div class="project-feature-art">
     <img src="{esc(artwork)}" alt="" width="512" height="512" loading="lazy" decoding="async">
   </div>
 </article>'''

home_cards = ''.join(map(home_card, sorted(projects, key=lambda project: project['id'] == 'craft')))
home = f'''
<section class="hero wrap" aria-labelledby="home-title">
 <div class="hero-copy">
  <p class="hero-kicker">A little space for big ideas</p>
  <h1 id="home-title"><em>S</em> Projects</h1>
  <h2>Simple ideas. Useful tools.</h2>
  <p>Apps, learning platforms, and everyday tools from S Projects.</p>
  <div class="hero-actions">
   <a class="button primary" href="#projects">Explore Projects <span aria-hidden="true">→</span></a>
   {external(PUBLIC_REPOS,'View on GitHub','button secondary')}
  </div>
 </div>
 <div class="hero-art" aria-hidden="true">
  <img class="hero-glass-image" src="/assets/hero-frosted-s.webp" srcset="/assets/hero-frosted-s-640.webp 640w, /assets/hero-frosted-s.webp 1254w" sizes="(max-width: 360px) 90vw, (max-width: 700px) 320px, (max-width: 1105px) 47vw, 520px" width="1254" height="1254" alt="" fetchpriority="high">
  <p class="hero-art-caption">Build <b>·</b> Learn <b>·</b> Create</p>
 </div>
</section>
<section class="projects-section wrap" id="projects" aria-labelledby="projects-title">
 <div class="section-heading project-section-heading">
  <div>
   <h2 id="projects-title">Our Projects</h2>
   <p>Explore free tools, open-source projects, and apps with paid options.</p>
  </div>
  <div class="filters" role="group" aria-label="Filter projects" hidden>
   <button type="button" data-filter="all" aria-pressed="true">All</button>
   <button type="button" data-filter="apps" aria-pressed="false">Apps</button>
   <button type="button" data-filter="tools" aria-pressed="false">Web Tools</button>
   <button type="button" data-filter="learning" aria-pressed="false">Learning</button>
  </div>
 </div>
 <div class="project-grid home-grid">{home_cards}</div>
 <div class="more-banner">
  <span class="more-accent" aria-hidden="true"><i></i><i></i><i></i></span>
  <h3>More Projects Coming Soon</h3>
  <span class="more-accent more-accent-end" aria-hidden="true"><i></i><i></i><i></i></span>
 </div>
</section>'''
write('', 'Simple ideas. Useful tools.', 'Explore apps, learning platforms, and useful tools from S Projects.', home)
for path, destination in {'projects': '/#projects', 'tools': '/#projects', 'downloads': '/#projects', 'about': '/'}.items():
 redirect(path, destination)

def project_page(project):
 kind = project['id']
 name = esc(project['name'])
 summary = esc(project['description'])
 is_web = project['platform'] == 'Web'
 platform = '' if is_web else '\n    <span>Android app</span>'
 status = 'Website available' if is_web else project['status']
 store_url = project.get('play_store')
 primary = ''
 availability = 'Release details will be shared here when the app is ready.'
 if is_web:
  primary = external(project['website'], 'Visit learning website', 'button primary project-page-action')
  availability = 'The Android app is still in development.'
 if store_url:
  primary += external(store_url, 'Get it on Google Play', 'button primary project-page-action')
  availability = ''
 note = f'<p class="project-availability">{esc(availability)}</p>' if availability else ''
 release_info = f'<div class="project-release">{primary}{note}</div>' if primary or note else ''
 sections = ''.join(
  f'<li><h3>{esc(section["heading"])}</h3><p>{esc(section["body"])}</p></li>'
  for section in project.get('sections', [])
  if section['heading'] != 'Availability'
 )
 section_title = 'Explore the learning platform' if is_web else 'What we’re building'
 return f'''
<div class="project-page project-feature-{kind} wrap">
 <a class="project-back" href="/#projects"><span aria-hidden="true">←</span> All projects</a>
 <section class="project-overview" aria-labelledby="project-title">
  <div class="project-overview-copy">
   <div class="project-availability-label">
    <span>{esc(status)}</span>{platform}
   </div>
   <h1 id="project-title">{name}</h1>
   <p class="project-summary">{summary}</p>
   {release_info}
  </div>
  <div class="project-overview-art" aria-hidden="true">
   <img src="{esc(project['logo'])}" width="512" height="512" alt="">
  </div>
 </section>
 <section class="project-overview-features" aria-labelledby="project-features">
  <h2 id="project-features">{section_title}</h2>
  <ul>{sections}</ul>
 </section>
</div>'''

product_paths = []
for p in projects:
 path = 'projects/' + p['slug']
 if p['id'] in ('superpotli', 'craft'):
  redirect(path, p['website'])
  continue
 product_paths.append(path + '/')
 write(path, p['name'], p['description'], project_page(p))
coffee_url = 'https://buymeacoffee.com/screator01'
support_body = f'''
<div class="support-page wrap">
 <section class="support-panel" aria-labelledby="support-title">
  <div class="support-copy">
   <h1 id="support-title">Support <span class="support-brand-name">S Projects</span></h1>
   <p>If our apps, tools, or learning resources have helped you, you can support their development with a coffee.</p>
   {external(coffee_url, 'Buy me a coffee', 'button primary support-primary')}
   <p class="support-note">Contributions are optional.</p>
  </div>
  <figure class="support-scan">
   <img src="/assets/support-qr.png" alt="QR code for the S Projects Buy Me a Coffee page" width="700" height="700">
   <figcaption>Scan with your phone to open Buy Me a Coffee.</figcaption>
  </figure>
 </section>
 <section class="support-contribute" aria-labelledby="contribute-title">
  <div>
   <h2 id="contribute-title">Contribute on GitHub</h2>
   <p>Explore our public projects, report an issue, or contribute code.</p>
  </div>
  {external(PUBLIC_REPOS, 'Explore GitHub', 'button secondary')}
 </section>
</div>'''
write('support', 'Support', 'Support S Projects or contribute to its public projects on GitHub.', support_body)
write('privacy','Privacy','Privacy information for S Projects.',intro('PRIVACY','A simple approach to privacy.','This website is a lightweight directory of S Projects.')+'''<section class="wrap prose-layout"><div><h2>About this site</h2><p>This site does not include analytics, advertising, accounts, or cookies of its own. The hosting provider may receive standard technical information when serving pages.</p><p>Links to other websites take you to services with their own privacy practices. Please check those sites for details.</p></div></section>''')
(P/'404.html').write_text(layout('Page not found','This page could not be found.',intro('404','Page not found.','The page you’re looking for may have moved.')+'<section class="wrap listing"><a class="button primary" href="/">Back to home →</a></section>'))
(P/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://s-creator01.github.io/sitemap.xml\n')
paths = ['', 'support/', 'privacy/'] + product_paths
(P/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://s-creator01.github.io/'+x+'</loc></url>' for x in paths)+'</urlset>\n')
print('Built',len(paths),'pages and 404')
