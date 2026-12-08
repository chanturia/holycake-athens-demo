"""Generate the four Greek pages from a shared layout. The assets live under docs/assets."""
from pathlib import Path
from html import escape
from typing import NamedTuple

SITE = Path(__file__).resolve().parent / "docs"
IG = "https://www.instagram.com/holycake_athens/"
FB = "https://www.facebook.com/p/Holycake-Athens-100082968380462/"
MAP = "https://www.google.com/maps/search/?api=1&amp;query=HolyCake+Athens+%CE%93%CE%AD%CF%81%CE%B1%CE%BA%CE%B1+93"
ANALYTICS = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "725f705bd67242419c5879c12c31735f"}'></script><!-- End Cloudflare Web Analytics -->"""
ARROW = '<span class="arrow" aria-hidden="true">→</span>'
PAGES = {"index":"Αρχική","designs":"Τα σχέδια","about":"Το εργαστήριο","contact":"Επικοινωνία"}
class Cake(NamedTuple):
    slug: str
    name: str
    alt: str
    url: str
    width: int
    height: int


INSTAGRAM_CAKES = [
    Cake("petaloudes", "Ροζ πεταλούδες", "Ροζ τούρτα με πεταλούδες σε ροζ και λιλά, λουλούδια και χρυσές λεπτομέρειες.", "https://www.instagram.com/holycake_athens/p/Df1QmSSujTA/", 720, 781),
    Cake("cherries", "Κεράσια και καρδούλες", "Ψηλή ροζ τούρτα με κόκκινα κεράσια στην κορυφή και μικρές κόκκινες καρδιές στο πλάι.", "https://www.instagram.com/holycake_athens/p/Dfy0mCyuEH9/", 720, 924),
    Cake("world", "Ο γύρος του κόσμου", "Τούρτα με σημαίες γύρω από τη βάση, υδρόγειο σφαίρα και τον αριθμό 14 στην κορυφή.", "https://www.instagram.com/holycake_athens/p/DflzhcXulH1/", 720, 850),
    Cake("construction", "Στο εργοτάξιο", "Λευκή τούρτα με κίτρινο φορτωτή, κράνος και μικρά γκρι χαλίκια.", "https://www.instagram.com/holycake_athens/p/DfjQw0rOFeQ/", 720, 936),
    Cake("ducklings", "Παπάκια στη λιμνούλα", "Κίτρινα παπάκια γύρω από μια γαλάζια λιμνούλα πάνω σε ροζ τούρτα.", "https://www.instagram.com/holycake_athens/p/De0xfZrOMAO/", 720, 932),
    Cake("headphones", "Μουσική και ακουστικά", "Μαύρη τούρτα με μεγάλα ακουστικά στην κορυφή και λευκά σχέδια στα πλαϊνά.", "https://www.instagram.com/holycake_athens/p/DevpCXwu6Xc/", 720, 936),
    Cake("blue-wave", "Γαλάζιο κύμα", "Ιβουάρ τούρτα με γαλάζιο κύμα, λευκές πέρλες και ισπανική επιγραφή.", "https://www.instagram.com/holycake_athens/p/DfeRUqEuIQc/", 720, 924),
    Cake("jungle", "Λιονταράκι στη ζούγκλα", "Δύο όψεις λευκής τούρτας με λιονταράκι, πράσινα φύλλα και ξύλινη πινακίδα.", "https://www.instagram.com/holycake_athens/p/De_SNDrOUDl/", 720, 480),
    Cake("pink-hearts", "Καρδούλες σε κρεμ", "Κρεμ τούρτα με ροζ καρδούλες, ροζ γράμματα και περίγραμμα από κορνέ.", "https://www.instagram.com/holycake_athens/p/Dfq9jqjOCfZ/", 720, 909),
    Cake("runner", "Αγώνας δρόμου", "Τούρτα με μπλε φιγούρα δρομέα, χρυσό μετάλλιο με κορδέλα και πινακίδες πόλεων.", "https://www.instagram.com/holycake_athens/p/DfguJf4uxx8/", 720, 780),
    Cake("flowers-candles", "Λουλούδια και κεράκια", "Τετράγωνη τούρτα σε κεραμιδί χρώμα με λεπτά κλαδάκια λουλουδιών και αναμμένα κεράκια.", "https://www.instagram.com/holycake_athens/p/DfOvzseuDRe/", 720, 900),
    Cake("ombre", "Πεταλούδα σε ροζ ομπρέ", "Στρογγυλή τούρτα με αποχρώσεις από μπορντό έως απαλό ροζ και μία πεταλούδα στην κορυφή.", "https://www.instagram.com/holycake_athens/p/DfEYRNfuJl1/", 720, 838),
    Cake("dentist", "Στο οδοντιατρείο", "Λευκή τούρτα με οδοντιατρικό καθρεφτάκι, μάσκα και τιρκουάζ στολή.", "https://www.instagram.com/holycake_athens/p/De8qI_ROFsv/", 720, 900),
    Cake("daddy", "Για τον μπαμπά", "Λευκή τούρτα με κίτρινα αστεράκια, ένα μπουκάλι και ένα μπιμπερό που τσουγκρίζουν.", "https://www.instagram.com/holycake_athens/p/De6Cvr6O8xY/", 720, 936),
    Cake("bows", "Ροζ φιόγκοι", "Ορθογώνια τούρτα σε απαλό κίτρινο με ροζ φιόγκους και ροζ περίγραμμα στη βάση.", "https://www.instagram.com/holycake_athens/p/DetD_MHu5cC/", 720, 528),
    Cake("eight", "Πολύχρωμο οκτώ", "Τούρτα σε σχήμα οκτώ με ροζέτες κρέμας και πολύχρωμα διακοσμητικά.", "https://www.instagram.com/holycake_athens/p/DelUTtyo1iY/", 720, 936),
]
FACEBOOK_CAKES = [
    Cake("orchids", "Ροζ ορχιδέες", "Λευκή τούρτα με ροζ ορχιδέες και χρυσό αριθμό 18.", "https://www.facebook.com/100082968380462/posts/1153399377435664/", 600, 669),
    Cake("pearls", "Καρδιά με πέρλες", "Τούρτα καρδιά με λευκές πέρλες και τριαντάφυλλα.", "https://www.facebook.com/100082968380462/posts/1151524890956446/", 601, 640),
    Cake("duo", "Το γλυκό δίδυμο", "Δύο μικρές τούρτες με χαμογελαστά πρόσωπα σε ροζ και λευκό.", "https://www.facebook.com/100082968380462/posts/1155457347229867/", 837, 600),
    Cake("melomakarono", "Τούρτα μελομακάρονο", "Στρώσεις κέικ με ροζέτες κρέμας και ένα μελομακάρονο στο κέντρο.", "https://www.facebook.com/100082968380462/posts/1158736826901919/", 600, 757),
    Cake("hearts", "Δύο καρδιές", "Διώροφη λευκή τούρτα με δύο καρδιές και περίγραμμα από κορνέ.", "https://www.facebook.com/100082968380462/posts/1154386847336917/", 600, 757),
    Cake("cookies", "Μπισκοτένια παρέα", "Δύο φιγούρες από στρογγυλά μπισκότα πάνω σε λευκή τούρτα.", "https://www.facebook.com/100082968380462/posts/1149033537872248/", 600, 790),
]
GALLERY = INSTAGRAM_CAKES + FACEBOOK_CAKES
HERO_CAKE = FACEBOOK_CAKES[0]
HOME_PREVIEWS = FACEBOOK_CAKES[1:4]

def a_button(href,label):
    return f'<a class="button" href="{href}">{label} {ARROW}</a>'

def photo(cake,loading="lazy",sizes="(max-width:640px) 44vw, (max-width:830px) 28vw, 23vw"):
    slug,alt,width,height=cake.slug,cake.alt,cake.width,cake.height
    return f'<img src="assets/{slug}.webp" srcset="assets/{slug}-384.webp 384w, assets/{slug}.webp {width}w" sizes="{sizes}" width="{width}" height="{height}" loading="{loading}" decoding="async" alt="{escape(alt)}">'

def header(slug):
    links=[]
    for page,label in PAGES.items():
        current=' aria-current="page"' if slug==page else ''
        links.append(f'<a href="{page}.html"{current}>{label}</a>')
    return f'''<a href="#main" class="skip">Στο περιεχόμενο</a>
<header class="rail">
  <a class="brand" href="index.html" aria-label="HolyCake Athens · Αρχική"><img src="assets/holycake-seal.svg" width="145" height="145" alt="HolyCake Athens"><span class="mobile-brand" aria-hidden="true">HolyCake Athens</span></a>
  <nav class="desktop-nav" aria-label="Κύρια πλοήγηση">{''.join(links)}</nav>
  <details class="mobile-nav"><summary id="menu-button" class="menu-button" aria-controls="main-nav"><span class="menu-icon" aria-hidden="true"></span> Μενού</summary>
    <nav id="main-nav" aria-label="Κύρια πλοήγηση">{''.join(links)}</nav></details>
  <p class="rail-address"><a href="contact.html"><strong>Λ. Γέρακα 93</strong><span>Γέρακας</span></a></p>
</header>'''

def page(slug,title,description,body):
    preload='<link rel="preload" href="assets/gfs-didot.woff2" as="font" type="font/woff2" crossorigin>'
    page_script={'designs':'request','contact':'contact'}.get(slug)
    form_script=f'\n  <script defer src="assets/{page_script}.js"></script>' if page_script else ''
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
  <meta property="og:image" content="https://chanturia.github.io/holycake-athens-demo/assets/orchids.webp">
  <meta property="og:image:alt" content="{HERO_CAKE.alt}">
  <meta property="og:image:width" content="600">
  <meta property="og:image:height" content="669">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:locale" content="el_GR">
  <title>{escape(title)}</title>
  <link rel="icon" href="assets/holycake-seal.svg" type="image/svg+xml">
  {preload}
  <link rel="stylesheet" href="assets/style.css">
  <script defer src="assets/site.js"></script>{form_script}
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
    return f'<a class="preview-card" href="designs.html#cake-{cake.slug}"><span class="photo">{photo(cake)}</span><span class="caption">{cake.name} {ARROW}</span></a>'

def gallery_card(cake,loading):
    slug,name=cake.slug,cake.name
    platform="Instagram" if cake.url.startswith("https://www.instagram.com/") else "Facebook"
    return f'''<article class="design-card" id="cake-{slug}">
  <a class="pick" href="#cake-{slug}" aria-labelledby="name-{slug} action-{slug}"><span class="photo">{photo(cake,loading,"(max-width:640px) 44vw, (max-width:830px) 26vw, 22vw")}</span>
    <span class="caption"><span class="cake-name" id="name-{slug}">{name}</span><span class="selection-mark" aria-hidden="true"></span></span>
    <span class="choice-note" id="action-{slug}">Επιλογή σχεδίου</span></a>
  <a class="original-post" href="{cake.url}" aria-label="Η ανάρτηση για το σχέδιο {name} στο {platform}">Η ανάρτηση στο {platform}&nbsp;↗</a>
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
  <figure class="hero-art"><img src="assets/orchids-hero.webp" srcset="assets/orchids-hero-416.webp 416w, assets/orchids-hero-640.webp 640w, assets/orchids-hero.webp 780w" sizes="(max-width:640px) min(74vw,310px), (max-width:830px) 42vw, 36vw" width="780" height="780" fetchpriority="high" alt="{HERO_CAKE.alt}"><figcaption><a href="{HERO_CAKE.url}">Ροζ ορχιδέες · HolyCake Athens</a></figcaption></figure>
</section>
<section class="steps"><h2>Το δικό σου αίτημα</h2><p>Για να σου δώσει τιμή και διαθεσιμότητα, το εργαστήριο χρειάζεται τρία στοιχεία.</p>
  <ol><li>Διάλεξε σχέδιο</li><li>Όρισε ημερομηνία παραλαβής</li><li>Δήλωσε μερίδες</li></ol></section>
<section class="collection"><div class="section-top"><h2>Ιδέες για τη γιορτή σου</h2><a class="text-link collection-link" href="designs.html"><span>Όλα τα σχέδια</span> {ARROW}</a></div>
  <div class="grid">{''.join(preview(c) for c in HOME_PREVIEWS)}</div></section>''')
    options="".join(f'<option value="cake-{c.slug}">{c.name}</option>' for c in GALLERY)
    page("designs","Σχέδια τούρτας · HolyCake Athens","Δες τούρτες του HolyCake Athens, κράτησε τον σύνδεσμο ενός σχεδίου και δοκίμασε το αίτημα για παραλαβή.",f'''
<header class="page-head"><h1>Διάλεξε σχέδιο</h1><p>Βρες την τούρτα που σου αρέσει και συμπλήρωσε πότε τη θέλεις και για πόσα άτομα.</p></header>
<div class="designs-layout"><section aria-label="Κατάλογος σχεδίων"><div class="design-grid">{''.join(gallery_card(c,"eager" if i<4 else "lazy") for i,c in enumerate(GALLERY))}</div>
  <p class="origin">Φωτογραφίες από τις δημόσιες αναρτήσεις του HolyCake Athens στο <a href="{IG}">Instagram</a> και στο <a href="{FB}">Facebook</a>.</p></section>
<section class="request-panel" id="request-panel" aria-labelledby="request-title"><h2 id="request-title">Η τούρτα σου</h2>
  <p class="form-intro">Η τελική τιμή και η διαθεσιμότητα επιβεβαιώνονται από το εργαστήριο.</p>
  <form id="cake-form" method="dialog" novalidate autocomplete="off">
    <fieldset class="fields" disabled><legend class="visually-hidden">Στοιχεία τούρτας · υποχρεωτικά πεδία</legend>
      <label class="field" for="design">Σχέδιο<span class="selected-design"><span id="design-thumb" hidden></span><select id="design" required><option value="">Διάλεξε σχέδιο</option>{options}</select></span></label>
      <button id="share-design" type="button" class="share-action" disabled><span aria-hidden="true">↗</span> Αντιγραφή συνδέσμου σχεδίου</button>
      <p class="share-status" id="share-status" role="status"></p><input id="manual-share" class="manual-share" type="text" aria-label="Σύνδεσμος σχεδίου για αντιγραφή" readonly hidden>
      <label class="field" for="pickup">Ημερομηνία παραλαβής<input id="pickup" type="date" aria-describedby="date-format pickup-readback" required></label>
      <p class="input-hint" id="date-format" hidden>Γράψε την ημερομηνία ως ΗΗ/ΜΜ/ΕΕΕΕ.</p>
      <p class="input-hint" id="pickup-readback" aria-live="polite"></p>
      <label class="field" for="portions">Μερίδες<input id="portions" type="number" min="1" step="1" inputmode="numeric" placeholder="π.χ. 12" required></label>
    </fieldset>
    <p class="notice">Ετοίμασε το μήνυμα που θα στείλεις στο εργαστήριο. Η δοκιμή δεν στέλνει ούτε αποθηκεύει τα στοιχεία σου.</p>
    <button class="button" type="submit" disabled>Προεπισκόπηση αιτήματος {ARROW}</button>
    <noscript><p class="noscript">Για να δοκιμάσεις τη φόρμα, ενεργοποίησε τη JavaScript.</p></noscript>
    <div id="cake-result" class="form-result" role="status"></div>
    <section id="message-draft" class="draft" aria-labelledby="draft-title" hidden>
      <h3 id="draft-title" tabindex="-1">Το μήνυμά σου</h3>
      <div class="draft-copy"><p id="draft-text"></p><a id="draft-post" target="_blank" rel="noopener noreferrer">Φωτογραφία του σχεδίου&nbsp;↗</a></div>
      <div class="draft-actions"><button type="button" class="button" id="copy-message">Αντιγραφή μηνύματος</button>
      <a class="text-link" href="{IG}" target="_blank" rel="noopener noreferrer"><span>Άνοιγμα Instagram</span> <span class="arrow" aria-hidden="true">↗</span></a></div>
      <p class="draft-help">Αντίγραψε το κείμενο και επικόλλησέ το σε μήνυμα προς το @holycake_athens.</p>
      <p class="share-status" id="draft-status" role="status"></p>
      <textarea class="manual-message" id="manual-message" aria-label="Πλήρες μήνυμα για αντιγραφή" rows="5" readonly hidden></textarea>
    </section>
  </form></section></div>''')
    page("about","Το εργαστήριο στον Γέρακα · HolyCake Athens","Το HolyCake Athens στη Λεωφόρο Γέρακα 93 δημιουργεί θεματικές τούρτες και κεράσματα για γιορτές.",f'''
<section class="story"><div><h1>Το εργαστήριο</h1><p>Το HolyCake Athens είναι εργαστήριο ζαχαροπλαστικής στη Λεωφόρο Γέρακα 93. Εδώ φτιάχνονται θεματικές τούρτες κατά παραγγελία για γενέθλια, πάρτι, βαπτίσεις και γάμους.</p><a class="text-link" href="contact.html"><span>Πού θα μας βρεις</span> {ARROW}</a></div>
  <figure><div class="photo">{photo(HERO_CAKE,"eager","(max-width:640px) min(90vw,400px), 34vw")}</div><figcaption class="story-credit"><a href="{HERO_CAKE.url}">Ροζ ορχιδέες · HolyCake Athens</a></figcaption></figure></section>
<section class="story-section"><div><h2>Από την τούρτα στα κεράσματα</h2><p>Στη συλλογή του εργαστηρίου συναντάς επίσης cupcakes, κέικ και μπισκότα βουτύρου. Στο Instagram θα βρεις φωτογραφίες από τις δημιουργίες του.</p><a class="text-link" href="{IG}"><span>Δες το HolyCake στο Instagram</span> {ARROW}</a></div>
  <div><h2>Ετοιμάζεις γιορτή;</h2><p>Ξεκίνα από ένα σχέδιο που σου αρέσει. Κράτησε τον σύνδεσμό του για να συζητήσεις με το εργαστήριο την ημερομηνία και τις μερίδες.</p>{a_button("designs.html","Δες τα σχέδια")}</div></section>''')
    page("contact","Επικοινωνία και πρόσβαση · HolyCake Athens","Τα στοιχεία του εργαστηρίου στη Λεωφόρο Γέρακα 93 και μια φόρμα για τοπική δοκιμή.",f'''
<header class="page-head contact-head"><div><h1>Επικοινωνία</h1><p>Για τιμή και διαθεσιμότητα, επικοινώνησε απευθείας με το εργαστήριο. Μπορείς να στείλεις το σχέδιο, την ημερομηνία παραλαβής και τις μερίδες με ένα μήνυμα.</p></div>
  <section class="visit" aria-labelledby="visit-title"><h2 id="visit-title">Παραλαβή από τον Γέρακα</h2><address>Λεωφόρος Γέρακα 93<br>Γέρακας 153 44</address><a class="button" href="{MAP}">Οδηγίες πρόσβασης <span class="arrow" aria-hidden="true">↗</span></a></section></header>
<div class="contact-layout sheet"><section class="contacts"><h2>Μίλησε με το εργαστήριο</h2>
  <dl><div><dt>Τηλέφωνο</dt><dd><a class="phone" href="tel:+302106617227">210 661 7227</a></dd></div>
  <div><dt>Instagram</dt><dd><a href="{IG}">@holycake_athens</a></dd></div>
  <div><dt>Email εργαστηρίου</dt><dd><a href="mailto:holycake_athens@yahoo.com">holycake_athens@yahoo.com</a></dd></div>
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

