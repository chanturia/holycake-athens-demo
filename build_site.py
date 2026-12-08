"""Generate the four Greek pages from a shared layout. The assets live under docs/assets."""
from pathlib import Path
from html import escape

SITE = Path(__file__).resolve().parent / "docs"
IG = "https://www.instagram.com/holycake_athens/"
FB = "https://www.facebook.com/p/Holycake-Athens-100082968380462/"
MAP = "https://www.google.com/maps/search/?api=1&amp;query=HolyCake+Athens+%CE%93%CE%AD%CF%81%CE%B1%CE%BA%CE%B1+93"
ANALYTICS = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "725f705bd67242419c5879c12c31735f"}'></script><!-- End Cloudflare Web Analytics -->"""
ARROW = '<span class="arrow" aria-hidden="true">→</span>'
PAGES = {"index":"Αρχική","designs":"Τα σχέδια","about":"Το εργαστήριο","contact":"Επικοινωνία"}
CAKES = [
    ("orchids","Ροζ ορχιδέες","Λευκή τούρτα με ροζ ορχιδέες και χρυσό αριθμό 18.","1153399377435664"),
    ("pearls","Καρδιά με πέρλες","Τούρτα καρδιά με λευκές πέρλες και τριαντάφυλλα.","1151524890956446"),
    ("duo","Το γλυκό δίδυμο","Δύο μικρές τούρτες με χαμογελαστά πρόσωπα σε ροζ και λευκό.","1155457347229867"),
    ("melomakarono","Τούρτα μελομακάρονο","Στρώσεις κέικ με ροζέτες κρέμας και ένα μελομακάρονο στο κέντρο.","1158736826901919"),
    ("hearts","Δύο καρδιές","Διώροφη λευκή τούρτα με δύο καρδιές και περίγραμμα από κορνέ.","1154386847336917"),
    ("cookies","Μπισκοτένια παρέα","Δύο φιγούρες από στρογγυλά μπισκότα πάνω σε λευκή τούρτα.","1149033537872248"),
]

def a_button(href,label):
    return f'<a class="button" href="{href}">{label} {ARROW}</a>'

def photo(cake,loading="lazy"):
    slug,_,alt,_=cake
    return f'<img src="assets/{slug}.webp" width="600" height="660" loading="{loading}" decoding="async" alt="{escape(alt)}">'

def social_post(cake):
    return f"https://www.facebook.com/100082968380462/posts/{cake[3]}/"

def header(slug):
    links=[]
    for page,label in PAGES.items():
        current=' aria-current="page"' if slug==page else ''
        links.append(f'<a href="{page}.html"{current}>{label}</a>')
    return f'''<a href="#main" class="skip">Στο περιεχόμενο</a>
<header class="rail">
  <a class="brand" href="index.html" aria-label="HolyCake Athens · Αρχική"><img src="assets/holycake-logo.jpg" width="145" height="145" alt="HolyCake Athens"><span class="mobile-brand" aria-hidden="true">HolyCake Athens</span></a>
  <button type="button" id="menu-button" class="menu-button" aria-label="Άνοιγμα μενού" aria-controls="main-nav" aria-expanded="false"><span class="menu-icon" aria-hidden="true">☰</span> Μενού</button>
  <nav id="main-nav" aria-label="Κύρια πλοήγηση">{''.join(links)}</nav>
  <p class="rail-address"><a href="contact.html"><strong>Λ. Γέρακα 93</strong><span>Γέρακας</span></a></p>
</header>'''

def page(slug,title,description,body):
    preload='<link rel="preload" href="assets/gfs-didot.ttf" as="font" type="font/ttf" crossorigin>'
    content=f'''<!doctype html>
<html lang="el">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex,nofollow">
  <meta http-equiv="Content-Security-Policy" content="form-action 'none'; base-uri 'none'">
  <meta name="theme-color" content="#d9efe8">
  <meta name="description" content="{escape(description)}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HolyCake Athens · Μια ευχή">
  <meta property="og:url" content="https://chanturia.github.io/holycake-athens-demo/{slug}.html">
  <meta property="og:image" content="https://chanturia.github.io/holycake-athens-demo/assets/wish-900.webp">
  <meta property="og:image:alt" content="Ροζ τούρτα με κερί, ενδεικτική εικόνα του demo HolyCake Athens.">
  <meta property="og:image:width" content="900">
  <meta property="og:image:height" content="900">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:locale" content="el_GR">
  <title>{escape(title)}</title>
  <link rel="icon" href="assets/holycake-logo.jpg" type="image/jpeg">
  {preload}
  <link rel="stylesheet" href="assets/style.css">
  <script defer src="assets/site.js"></script>
</head>
<body>
{header(slug)}
<main id="main" tabindex="-1">
{body}
</main>
<footer class="footer"><p><strong>HolyCake Athens</strong><span>Δοκιμαστική παρουσίαση</span></p><nav aria-label="Σύνδεσμοι υποσέλιδου"><a href="{IG}">Instagram</a><a href="{FB}">Facebook</a><a href="contact.html">Επικοινωνία</a></nav></footer>
{ANALYTICS}</body>
</html>
'''
    (SITE/(slug+'.html')).write_text(content,encoding="utf-8")

def preview(cake):
    return f'<a class="preview-card" href="designs.html#cake-{cake[0]}"><span class="photo">{photo(cake)}</span><span class="caption">{cake[1]} {ARROW}</span></a>'

def gallery_card(cake):
    slug,name,_,_=cake
    return f'''<article class="design-card" id="cake-{slug}">
  <a class="pick" href="#request-panel" aria-label="Διάλεξε το σχέδιο — {name}"><span class="photo">{photo(cake)}</span>
    <span class="caption"><span class="cake-name">{name}</span><span class="selection-mark" aria-hidden="true"></span></span>
    <span class="choice-note">Επιλογή σχεδίου</span></a>
  <a class="original-post" href="{social_post(cake)}" aria-label="Η ανάρτηση για το σχέδιο {name} στο Facebook">Η ανάρτηση ↗</a>
</article>'''

def render():
    page("index","HolyCake Athens · Θεματικές τούρτες στον Γέρακα","Διάλεξε το σχέδιο της τούρτας σου και δοκίμασε το αίτημα για παραλαβή από τον Γέρακα.",f'''
<section class="hero" aria-labelledby="wish-title">
  <div class="wish-copy">
    <p class="eyeline">Τούρτες γενεθλίων</p>
    <h1 id="wish-title"><span>Κάνε μια</span> <span>ευχή.</span></h1>
    <p class="lead">Η γιορτή ξεκινά με την τούρτα.<br> Ποιο σχέδιο θα διάλεγες;</p>
    {a_button("designs.html","Δες τα σχέδια")}
  </div>
  <figure class="hero-art"><img src="assets/wish-900.webp" srcset="assets/wish-480.webp 480w, assets/wish-900.webp 900w" sizes="(max-width:640px) 76vw, (max-width:830px) 42vw, 37vw" width="900" height="900" fetchpriority="high" alt="Ροζ τούρτα με αναμμένο κερί και κορδέλες στο χρώμα της μέντας."><figcaption>Ενδεικτική εικόνα του demo</figcaption></figure>
</section>
<section class="steps"><h2>Το δικό σου αίτημα</h2><p>Για να σου δώσει τιμή και διαθεσιμότητα, το εργαστήριο χρειάζεται τρία στοιχεία.</p>
  <ol><li>Διάλεξε σχέδιο</li><li>Όρισε ημερομηνία παραλαβής</li><li>Δήλωσε μερίδες</li></ol></section>
<section class="collection"><div class="section-top"><h2>Ιδέες για τη γιορτή σου</h2><a class="text-link" href="designs.html">Όλα τα σχέδια {ARROW}</a></div>
  <div class="grid">{''.join(preview(c) for c in CAKES[:3])}</div></section>''')
    options="".join(f'<option value="cake-{c[0]}">{c[1]}</option>' for c in CAKES)
    page("designs","Σχέδια τούρτας · HolyCake Athens","Δες τούρτες του HolyCake Athens, κράτησε τον σύνδεσμο ενός σχεδίου και δοκίμασε το αίτημα για παραλαβή.",f'''
<header class="page-head"><h1>Διάλεξε σχέδιο</h1><p>Βρες την τούρτα που σου αρέσει και συμπλήρωσε πότε τη θέλεις και για πόσα άτομα.</p></header>
<div class="designs-layout"><section aria-label="Κατάλογος σχεδίων"><div class="design-grid">{''.join(gallery_card(c) for c in CAKES)}</div>
  <p class="origin">Φωτογραφίες από τις δημόσιες αναρτήσεις του <a href="{FB}">HolyCake Athens στο Facebook</a>.</p></section>
<section class="request-panel" id="request-panel" aria-labelledby="request-title"><h2 id="request-title">Η τούρτα σου</h2>
  <p class="form-intro">Η τελική τιμή και η διαθεσιμότητα επιβεβαιώνονται από το εργαστήριο.</p>
  <form id="cake-form" method="dialog" novalidate autocomplete="off">
    <fieldset class="fields" disabled><legend class="visually-hidden">Στοιχεία τούρτας · υποχρεωτικά πεδία</legend>
      <label class="field" for="design">Σχέδιο<select id="design" required><option value="">Διάλεξε σχέδιο</option>{options}</select></label>
      <button id="share-design" type="button" class="share-action" disabled><span aria-hidden="true">↗</span> Αντιγραφή συνδέσμου σχεδίου</button>
      <p class="share-status" id="share-status" role="status"></p><input id="manual-share" class="manual-share" type="text" aria-label="Σύνδεσμος σχεδίου για αντιγραφή" readonly hidden>
      <label class="field" for="pickup">Ημερομηνία παραλαβής<input id="pickup" type="date" required></label>
      <label class="field" for="portions">Μερίδες<input id="portions" type="number" min="1" step="1" inputmode="numeric" placeholder="π.χ. 12" required></label>
    </fieldset>
    <p class="notice">Δοκιμαστική φόρμα. Δεν στέλνει αίτημα στο κατάστημα και δεν αποθηκεύει στοιχεία.</p>
    <button class="button" type="submit" disabled>Προεπισκόπηση αιτήματος {ARROW}</button>
    <noscript><p class="noscript">Για να δοκιμάσεις τη φόρμα, ενεργοποίησε τη JavaScript.</p></noscript>
    <div id="cake-result" class="form-result" role="status"></div>
  </form></section></div>''')
    page("about","Το εργαστήριο στον Γέρακα · HolyCake Athens","Το HolyCake Athens στη Λεωφόρο Γέρακα 93 δημιουργεί θεματικές τούρτες και κεράσματα για γιορτές.",f'''
<section class="story"><div><h1>Το εργαστήριο</h1><p>Το HolyCake Athens είναι εργαστήριο ζαχαροπλαστικής στη Λεωφόρο Γέρακα 93. Εδώ φτιάχνονται θεματικές τούρτες κατά παραγγελία για γενέθλια, πάρτι, βαπτίσεις και γάμους.</p><a class="text-link" href="contact.html">Πού θα μας βρεις {ARROW}</a></div>
  <figure><div class="photo">{photo(CAKES[0],"eager")}</div><figcaption class="story-credit"><a href="{social_post(CAKES[0])}">Ροζ ορχιδέες · HolyCake Athens</a></figcaption></figure></section>
<section class="story-section"><div><h2>Από την τούρτα στα κεράσματα</h2><p>Στη συλλογή του εργαστηρίου συναντάς επίσης cupcakes, κέικ και μπισκότα βουτύρου. Στο Instagram θα βρεις φωτογραφίες από τις δημιουργίες του.</p><a class="text-link" href="{IG}">Δες το HolyCake στο Instagram {ARROW}</a></div>
  <div><h2>Ετοιμάζεις γιορτή;</h2><p>Ξεκίνα από ένα σχέδιο που σου αρέσει. Κράτησε τον σύνδεσμό του για να συζητήσεις με το εργαστήριο την ημερομηνία και τις μερίδες.</p>{a_button("designs.html","Δες τα σχέδια")}</div></section>''')
    page("contact","Επικοινωνία και πρόσβαση · HolyCake Athens","Τα στοιχεία του εργαστηρίου στη Λεωφόρο Γέρακα 93 και μια φόρμα για τοπική δοκιμή.",f'''
<header class="page-head"><h1>Επικοινωνία</h1><p>Για τιμή και διαθεσιμότητα, επικοινώνησε απευθείας με το εργαστήριο. Αν έχεις διαλέξει τούρτα, στείλε μαζί το σχέδιο, την ημερομηνία παραλαβής και τις μερίδες.</p></header>
<div class="contact-layout sheet"><section class="contacts"><h2>Το εργαστήριο στον Γέρακα</h2>
  <dl><div><dt>Διεύθυνση παραλαβής</dt><dd>Λεωφόρος Γέρακα 93, Γέρακας 153 44<br><a class="text-link" href="{MAP}">Οδηγίες πρόσβασης ↗</a></dd></div>
  <div><dt>Τηλέφωνο</dt><dd><a href="tel:+302106617227">210 661 7227</a></dd></div>
  <div><dt>Email εργαστηρίου</dt><dd><a href="mailto:holycake_athens@yahoo.com">holycake_athens@yahoo.com</a></dd></div>
  <div><dt>Instagram</dt><dd><a href="{IG}">@holycake_athens</a></dd></div>
  <div><dt>Facebook</dt><dd><a href="{FB}">HolyCake Athens</a></dd></div></dl></section>
<section class="message-panel" aria-labelledby="message-title"><h2 id="message-title">Δοκίμασε τη φόρμα επικοινωνίας</h2>
  <p class="notice">Αυτή η φόρμα είναι δοκιμαστική. Δεν στέλνει μήνυμα και δεν αποθηκεύει στοιχεία.</p>
  <form id="contact-form" method="dialog" novalidate autocomplete="off"><fieldset class="fields" disabled><legend class="visually-hidden">Υποχρεωτικά πεδία επικοινωνίας</legend>
  <label class="field" for="visitor-name">Όνομα<input id="visitor-name" type="text" required></label>
  <label class="field" for="visitor-email">Email<input id="visitor-email" type="email" inputmode="email" required></label>
  <label class="field" for="message">Μήνυμα<textarea id="message" rows="4" required></textarea></label></fieldset>
  <button class="button" type="submit" disabled>Δοκιμή φόρμας {ARROW}</button>
  <noscript><p class="noscript">Για να δοκιμάσεις τη φόρμα, ενεργοποίησε τη JavaScript.</p></noscript><div id="contact-result" class="form-result" role="status"></div></form></section></div>''')

if __name__=="__main__":
    render()

