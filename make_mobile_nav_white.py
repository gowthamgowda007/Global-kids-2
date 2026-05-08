import re

css_path = r"d:\my\Global-kids\styles.css"
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# Add a white mobile navbar to the max-width: 768px media query
mobile_navbar_css = """
  /* White menu bar on mobile */
  nav, nav.scrolled { background: #ffffff !important; border-bottom: 1px solid rgba(0,0,0,0.08); }
  .logo-name { color: var(--navy) !important; }
  .hamburger span { background: var(--navy) !important; }
"""

# We'll inject it right after @media (max-width: 768px) {
css = re.sub(
    r'(@media\s*\(\s*max-width:\s*768px\s*\)\s*\{)',
    r'\1\n' + mobile_navbar_css,
    css,
    count=1
)

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

print("Updated mobile navbar to be white.")
