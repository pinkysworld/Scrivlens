#!/usr/bin/env python3
"""Erzeugt die statischen Seiten (DE im Wurzelordner, EN unter en/). Aufruf: python3 build.py"""
import pathlib, html
ROOT = pathlib.Path(__file__).parent
BASE = "https://minh.systems/Scrivlens/"
STORE = "https://apps.microsoft.com/detail/9MVDTXHP98R1"
DATE = {"de": "15. Dezember 2026", "en": "15 December 2026"}

ICON = {
 "check": '<path d="M4 12.5l5 5L20 6.5"></path>',
 "lock": '<rect height="11" rx="2" width="14" x="5" y="10"></rect><path d="M8 10V7a4 4 0 0 1 8 0v3"></path>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z M7.5 8h.01"></path>',
 "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"></path><circle cx="12" cy="12" r="3"></circle>',
 "tree": '<path d="M4 4h6v4H4z M14 10h6v4h-6z M14 17h6v4h-6z M7 8v11h7 M7 12h7"></path>',
 "search": '<circle cx="11" cy="11" r="6.5"></circle><path d="M16 16l5 5"></path>',
 "export": '<path d="M12 3v12 M7 10l5 5 5-5 M4 17v3h16v-3"></path>',
}
def svg(name): return f'<svg aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.6" viewbox="0 0 24 24">{ICON[name]}</svg>'

TM = {"de": "Scrivlens ist ein unabhängiges Produkt und steht in keiner Verbindung zu Literature &amp; Latte Ltd. oder Ulysses GmbH. Scrivener ist eine Marke von Literature &amp; Latte Ltd.",
      "en": "Scrivlens is an independent product and is not affiliated with Literature &amp; Latte Ltd. or Ulysses GmbH. Scrivener is a trademark of Literature &amp; Latte Ltd."}

T = {
"de": dict(
  skip="Zum Inhalt", tagline="SCRIV Project Viewer", features="Funktionen", support="Hilfe &amp; Support", privacy="Datenschutz",
  other="en", other_label="EN", other_aria="Switch to English", imprint="Impressum",
  footer_note="Keine Cookies, keine Tracker, keine externen Skripte.",
  index_title="Scrivlens – Scrivener-Projekte unter Windows lesen und exportieren",
  index_desc="Scrivlens für Windows öffnet .scriv-Projekte und gezippte Backups nur lesend: Binder, Texte, Synopsen, Notizen, Wortzahlen, Volltextsuche, Export nach DOCX, PDF, Markdown und HTML. Offline, Einmalkauf.",
  eyebrow="Scrivlens für Windows · demnächst im Microsoft Store",
  h1='Dein Schreibprojekt, <em>auf jedem Windows-PC lesbar.</em>',
  lead="Scrivlens öffnet Scrivener-Projekte (.scriv) und gezippte Backups – auch ohne installiertes Scrivener. Du siehst den ganzen Binder, liest jeden Text mit Synopse und Notizen, suchst im ganzen Projekt und exportierst das Manuskript nach Word, PDF, Markdown oder HTML.",
  cta="Im Microsoft Store (demnächst)", cta2="Was kann die Testversion?",
  note="Kostenlose Testversion · Einmalkauf · Kein Abo · Vollständig offline",
  trust=[("eye","Nur lesend"),("lock","Offline"),("export","DOCX · PDF · MD · HTML"),("tag","Einmalkauf")],
  kicker1="Für Lektorat und Co-Autoren", h2a="Alles drin,<br/>nichts verändert",
  cards=[("tree","Binder und Texte",["Manuskript, Recherche und Papierkorb in Binder-Reihenfolge","Labels mit Farbe, Status, Schlagwörter, eigene Metadaten","Texte mit Formatierung, Bildern und Fußnoten","Ordner zeigen alle enthaltenen Texte hintereinander"]),
         ("search","Suchen und zählen",["Volltextsuche in Titeln, Texten, Synopsen und Notizen","Treffer mit Kontext, Sprung zur Stelle mit Hervorhebung","Wortzahlen für Dokument, Ordner und ganzes Manuskript","Dunkler Modus, Zoom, Tastaturbedienung"]),
         ("export","Exportieren",["Ganzes Manuskript oder nur die Auswahl","DOCX für Word und LibreOffice, PDF zum Weitergeben","Markdown und HTML für eigene Werkzeuge","Titel als Überschriften, Szenentrenner, Synopsen auf Wunsch"])],
  kicker2="Ehrlich vorab", h2b="Was Scrivlens<br/>nicht ist",
  honest=["Scrivlens ist ein Betrachter: Du kannst nichts bearbeiten, und deine Projektdateien bleiben garantiert unverändert. Zum Schreiben brauchst du weiterhin Scrivener.",
          "Scrivlens liest Projekte aus Scrivener 3 (Windows und Mac), Scrivener 2 (Mac) und Scrivener 1 (Windows). Scrivener-1-Projekte vom Mac und Ulysses-Bibliotheken folgen später.",
          "Der Export ist ein sauberer Lesestand in Binder-Reihenfolge, kein Nachbau der Scrivener-Kompilierung mit allen Formateinstellungen."],
  kicker3="Eine klare Entscheidung", h2c="Testen.<br/>Einmal kaufen.",
  buy="In der Testversion öffnest, liest und durchsuchst du Projekte ohne Einschränkung. Der Export enthält dort die ersten zwei Texte als Probe. Ein Einmalkauf im Microsoft Store schaltet den vollständigen Export frei – ohne Abo, ohne Konto bei uns.",
  buy_note="Für Windows 10 und 11 · erscheint demnächst",
  kicker4="Deine Daten", h2d="Deine Texte bleiben auf deinem PC.",
  priv="Scrivlens arbeitet vollständig lokal und öffnet Projekte nur lesend. Die App hat keine eigene Internetverbindung; nur der Microsoft Store kann für Kauf und Lizenzprüfung Microsoft kontaktieren.",
  priv_more="Mehr zum Datenschutz", faq="Häufige Fragen",
  faqs=[("Brauche ich Scrivener?","Nein. Scrivlens liest das Projektformat selbst. Es ist praktisch, wenn du am Mac schreibst und am Windows-PC lesen, prüfen oder weitergeben willst – oder wenn dir jemand ein Projekt schickt."),
        ("Kann Scrivlens mein Projekt beschädigen?","Nein. Scrivlens öffnet alle Dateien nur lesend und legt im Projektordner nichts an. Gezippte Backups werden im Arbeitsspeicher bzw. im Temp-Ordner entpackt."),
        ("Was passiert mit beschädigten oder unvollständigen Projekten?","Scrivlens zeigt, was lesbar ist, und markiert fehlende oder unvollständige Texte deutlich. Vor einem Export mit Lücken fragt die App nach.")],
  sup_title="Hilfe &amp; Support – Scrivlens", sup_desc="Kurzanleitung für Scrivlens: Projekt öffnen, lesen, suchen, exportieren, Tastatur, Kontakt.",
  sup_h1="Hilfe &amp; Support",
  sup=[("So geht’s", "<ol><li>„Öffnen“ wählen (Strg+O) und den .scriv-Ordner, die .scrivx-Datei oder ein .zip-Backup auswählen – oder das Projekt ins Fenster ziehen.</li><li>Links im Binder ein Dokument oder einen Ordner anklicken; in der Mitte erscheint der Text.</li><li>Rechts im Inspektor stehen Synopse, Notizen, Label, Status und Wortzahlen (Strg+Umschalt+I blendet ihn ein und aus).</li><li>Mit Strg+F im ganzen Projekt suchen und einen Treffer anklicken.</li><li>„Exportieren“ (Strg+E) wählen, Format und Umfang festlegen und speichern.</li></ol>"),
       ("Welche Projekte?", "<p>Scrivener 3 (Windows und Mac), Scrivener 2 (Mac) und Scrivener 1 (Windows), jeweils als Ordner oder als gezipptes Backup. Ein .scriv-Projekt ist eigentlich ein Ordner; unter Windows wählst du ihn über „Ordner öffnen“ oder die darin liegende .scrivx-Datei.</p>"),
       ("Export", "<p>Exportiert wird in Binder-Reihenfolge – wahlweise das Manuskript, die Auswahl im Binder oder das ganze Projekt. DOCX öffnet sich in Word und LibreOffice, PDF eignet sich zum Weitergeben, Markdown und HTML für eigene Werkzeuge. Optionen: Titel als Überschriften, Szenentrenner, Synopsen und Notizen.</p>"),
       ("Tastatur", "<p>Strg+O öffnet, Strg+F sucht, Strg+E exportiert, Strg+Umschalt+I zeigt den Inspektor, Strg+Plus/Minus zoomt die Leseansicht, F1 zeigt Infos zur App, Esc schließt die Suche. Im Binder bewegst du dich mit den Pfeiltasten; Rechts/Links klappt Ordner auf und zu.</p>"),
       ("Testversion und Kauf", "<p>Die Testversion ist zeitlich unbegrenzt: Öffnen, Lesen und Suchen gehen ohne Einschränkung, der Export enthält die ersten zwei Texte. Die Vollversion kaufst du einmal im Microsoft Store.</p>"),
       ("Kontakt", '<p>Fragen oder ein Fehler? Schreib an <a href="mailto:mip@gmx.biz">mip@gmx.biz</a>. Hilfreich sind die App-Version (F1) und die Schritte bis zum Fehler. Schick bitte nur dann ein Projekt mit, wenn es nichts Privates enthält.</p>'),
       ("Marken", "<p>" + TM["de"] + "</p>")],
  pri_title="Datenschutzerklärung – Scrivlens", pri_desc="Datenschutzerklärung der Windows-App Scrivlens: vollständig lokale, nur lesende Verarbeitung, keine Datenübertragung, Microsoft Store.",
  pri_h1="Datenschutzerklärung", stand="Stand",
  pri=[("Verantwortlicher", 'Michel Nguyen, Minh Nguyen Studios. Die vollständige Anschrift steht im <a href="https://minh.systems/MinhNguyenStudios/impressum.html">Impressum</a>. Kontakt für Datenschutzanfragen: <a href="mailto:mip@gmx.biz">mip@gmx.biz</a>.'),
       ("Deine Projekte", "Scrivlens öffnet die Projekte, die du auswählst, ausschließlich auf deinem Gerät und nur lesend. Die App verändert keine Projektdateien und legt im Projektordner nichts an. Exporte speichert sie nur an dem Ort, den du im Speicherdialog wählst. Inhalte werden weder an uns noch an Dritte übertragen. Die App hat keinen eigenen Netzwerkzugriff; Links in Texten öffnen sich erst nach deinem Klick in deinem Browser."),
       ("Lokal gespeicherte Daten", "Im Ordner %LocalAppData%\\Scrivlens speichert die App ihre Einstellungen (settings.json: zuletzt geöffnete Projekte, Zoomstufe, Sichtbarkeit des Inspektors). Für Leseansicht, gezippte Backups und PDF-Export legt sie vorübergehend Dateien im Temp-Ordner von Windows an und löscht sie beim Schließen. Die Leseansicht nutzt Microsoft Edge WebView2; WebView2 führt dafür einen eigenen lokalen Zwischenspeicher. Nach einem unerwarteten Fehler kann dort last-crash.txt technische Fehlerdetails mit Dateipfaden enthalten. Nichts davon wird versendet; du kannst die Dateien jederzeit löschen."),
       ("Microsoft Store", 'Wenn du die App über den Microsoft Store beziehst, kann sie zur Prüfung von Testversion und Kauf mit Microsoft-Store-Diensten kommunizieren. Dabei werden keine Inhalte deiner Projekte übertragen. Microsoft verarbeitet Store-, Kauf- und Lizenzdaten nach den eigenen Datenschutzbestimmungen (<a href="https://privacy.microsoft.com/">privacy.microsoft.com</a>).'),
       ("Keine Werbung, keine Analyse", "Scrivlens enthält keine Werbung, keine Analyse- oder Tracking-Werkzeuge und verlangt kein Konto. Windows selbst kann eigene Diagnosedaten verarbeiten; das liegt außerhalb dieser App."),
       ("Diese Website", 'Diese Website setzt keine Cookies, nutzt keine Tracker und lädt keine externen Skripte. Sie wird über GitHub Pages bereitgestellt; GitHub kann dabei technisch notwendige Zugriffsdaten wie die IP-Adresse verarbeiten (<a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub-Datenschutzerklärung</a>).'),
       ("Deine Rechte", 'Da wir aus der App keine personenbezogenen Daten erhalten, können wir dazu in der Regel keine Auskunft geben. Für Anfragen zu Auskunft, Berichtigung, Löschung oder Beschwerden erreichst du uns unter <a href="mailto:mip@gmx.biz">mip@gmx.biz</a>. Du hast außerdem das Recht, dich bei einer Datenschutz-Aufsichtsbehörde zu beschweren.')],
),
"en": dict(
  skip="Skip to content", tagline="SCRIV Project Viewer", features="Features", support="Help &amp; support", privacy="Privacy",
  other="de", other_label="DE", other_aria="Auf Deutsch lesen", imprint="Imprint",
  footer_note="No cookies, no trackers, no external scripts.",
  index_title="Scrivlens – read and export Scrivener projects on Windows",
  index_desc="Scrivlens for Windows opens .scriv projects and zipped backups read-only: binder, texts, synopses, notes, word counts, full-text search, export to DOCX, PDF, Markdown and HTML. Offline, one-time purchase.",
  eyebrow="Scrivlens for Windows · coming soon to the Microsoft Store",
  h1='Your writing project, <em>readable on any Windows PC.</em>',
  lead="Scrivlens opens Scrivener projects (.scriv) and zipped backups – even without Scrivener installed. See the whole binder, read every text with its synopsis and notes, search the entire project and export the manuscript to Word, PDF, Markdown or HTML.",
  cta="Microsoft Store (coming soon)", cta2="What does the trial include?",
  note="Free trial · One-time purchase · No subscription · Fully offline",
  trust=[("eye","Read-only"),("lock","Offline"),("export","DOCX · PDF · MD · HTML"),("tag","One-time purchase")],
  kicker1="For editors and co-authors", h2a="Everything in it,<br/>nothing changed",
  cards=[("tree","Binder and texts",["Manuscript, research and trash in binder order","Coloured labels, status, keywords, custom metadata","Texts with formatting, images and footnotes","Folders show all contained texts in sequence"]),
         ("search","Search and count",["Full-text search across titles, texts, synopses and notes","Hits with context, jump to the spot with highlighting","Word counts for document, folder and whole manuscript","Dark mode, zoom, keyboard navigation"]),
         ("export","Export",["Whole manuscript or just the selection","DOCX for Word and LibreOffice, PDF for sharing","Markdown and HTML for your own tools","Titles as headings, scene separators, optional synopses"])],
  kicker2="Honest up front", h2b="What Scrivlens<br/>is not",
  honest=["Scrivlens is a viewer: you cannot edit, and your project files are guaranteed to stay unchanged. You still need Scrivener to write.",
          "Scrivlens reads projects from Scrivener 3 (Windows and Mac), Scrivener 2 (Mac) and Scrivener 1 (Windows). Scrivener 1 for Mac projects and Ulysses libraries will follow later.",
          "Export gives you a clean reading copy in binder order, not a replica of Scrivener’s compile with all its format settings."],
  kicker3="A clear choice", h2c="Try it.<br/>Buy once.",
  buy="The trial opens, reads and searches projects without limits; its export contains the first two texts as a sample. A one-time purchase in the Microsoft Store unlocks full export – no subscription, no account with us.",
  buy_note="For Windows 10 and 11 · coming soon",
  kicker4="Your data", h2d="Your texts stay on your PC.",
  priv="Scrivlens works entirely locally and opens projects read-only. The app has no network connection of its own; only the Microsoft Store may contact Microsoft for purchase and licence checks.",
  priv_more="More about privacy", faq="Frequently asked questions",
  faqs=[("Do I need Scrivener?","No. Scrivlens reads the project format itself. It is handy if you write on a Mac and want to read, check or share on a Windows PC – or when someone sends you a project."),
        ("Can Scrivlens damage my project?","No. Scrivlens opens every file read-only and creates nothing inside the project folder. Zipped backups are unpacked in memory or in the temp folder."),
        ("What about damaged or incomplete projects?","Scrivlens shows what it can read and clearly marks missing or incomplete texts. Before exporting with gaps, the app asks you first.")],
  sup_title="Help &amp; support – Scrivlens", sup_desc="Quick guide to Scrivlens: open a project, read, search, export, keyboard, contact.",
  sup_h1="Help &amp; support",
  sup=[("Getting started", "<ol><li>Choose “Open” (Ctrl+O) and select the .scriv folder, the .scrivx file or a .zip backup – or drag the project onto the window.</li><li>Click a document or folder in the binder on the left; its text appears in the middle.</li><li>The inspector on the right shows synopsis, notes, label, status and word counts (Ctrl+Shift+I shows or hides it).</li><li>Press Ctrl+F to search the whole project and click a hit.</li><li>Choose “Export” (Ctrl+E), pick format and scope, and save.</li></ol>"),
       ("Which projects?", "<p>Scrivener 3 (Windows and Mac), Scrivener 2 (Mac) and Scrivener 1 (Windows), each as a folder or a zipped backup. A .scriv project is really a folder; on Windows, choose it with “Open folder” or pick the .scrivx file inside it.</p>"),
       ("Export", "<p>Export follows binder order – the manuscript, the binder selection or the whole project. DOCX opens in Word and LibreOffice, PDF is good for sharing, Markdown and HTML suit your own tools. Options: titles as headings, scene separators, synopses and notes.</p>"),
       ("Keyboard", "<p>Ctrl+O opens, Ctrl+F searches, Ctrl+E exports, Ctrl+Shift+I toggles the inspector, Ctrl+Plus/Minus zooms the reader, F1 shows app info, Esc closes search. Use the arrow keys in the binder; Right/Left expands and collapses folders.</p>"),
       ("Trial and purchase", "<p>The trial has no time limit: opening, reading and searching are unrestricted, and export contains the first two texts. Buy the full version once in the Microsoft Store.</p>"),
       ("Contact", '<p>Questions or a bug? Write to <a href="mailto:mip@gmx.biz">mip@gmx.biz</a>. Please include the app version (F1) and the steps that lead to the problem. Only send a project if it holds nothing private.</p>'),
       ("Trademarks", "<p>" + TM["en"] + "</p>")],
  pri_title="Privacy policy – Scrivlens", pri_desc="Privacy policy of the Windows app Scrivlens: fully local, read-only processing, no data transfer, Microsoft Store.",
  pri_h1="Privacy policy", stand="Last updated",
  pri=[("Controller", 'Michel Nguyen, Minh Nguyen Studios. The full postal address is in the <a href="https://minh.systems/MinhNguyenStudios/impressum.html">imprint</a>. Privacy contact: <a href="mailto:mip@gmx.biz">mip@gmx.biz</a>.'),
       ("Your projects", "Scrivlens opens the projects you choose only on your device and only read-only. The app never changes project files and creates nothing inside the project folder. It saves exports only where you choose in the save dialog. No content is sent to us or to third parties. The app has no network access of its own; links in texts open in your browser only after you click them."),
       ("Data stored locally", "In %LocalAppData%\\Scrivlens the app keeps its settings (settings.json: recently opened projects, zoom level, inspector visibility). For the reader, zipped backups and PDF export it temporarily creates files in the Windows temp folder and deletes them on closing. The reader uses Microsoft Edge WebView2, which keeps its own local cache. After an unexpected error, last-crash.txt there may contain technical details including file paths. None of this is sent anywhere; you can delete these files at any time."),
       ("Microsoft Store", 'If you get the app from the Microsoft Store, it may communicate with Microsoft Store services to check the trial and purchase. No content of your projects is transmitted. Microsoft processes store, purchase and licence data under its own privacy terms (<a href="https://privacy.microsoft.com/">privacy.microsoft.com</a>).'),
       ("No ads, no analytics", "Scrivlens contains no advertising, no analytics or tracking tools and requires no account. Windows itself may process its own diagnostic data; that is outside this app."),
       ("This website", 'This website sets no cookies, uses no trackers and loads no external scripts. It is served by GitHub Pages; GitHub may process technically necessary access data such as the IP address (<a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>).'),
       ("Your rights", 'As we receive no personal data from the app, we usually cannot provide information about it. For requests regarding access, correction, deletion or complaints, contact <a href="mailto:mip@gmx.biz">mip@gmx.biz</a>. You also have the right to lodge a complaint with a data protection supervisory authority.')],
)}

def page(lang, name, title, desc, body, doc=False):
    t = T[lang]; pre = "" if lang == "de" else "../"; here = "" if lang == "de" else "en/"
    other_href = (f"../{name}" if lang == "en" else f"en/{name}").replace("index.html", "")
    if other_href in ("", "../"): other_href = other_href or "./"
    url = BASE + here + name
    alt = lambda l: BASE + ("" if l == "de" else "en/") + name
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F5F7FA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0F1722" media="(prefers-color-scheme: dark)">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="de" href="{alt('de')}">
<link rel="alternate" hreflang="en" href="{alt('en')}">
<link rel="alternate" hreflang="x-default" href="{alt('en')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Scrivlens">
<meta property="og:locale" content="{'de_DE' if lang == 'de' else 'en_US'}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/logo.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{pre}favicon.png">
<link rel="apple-touch-icon" href="{pre}img/logo.png">
<link rel="stylesheet" href="{pre}style.css?v=1">
</head><body{' class="document-page"' if doc else ''}><a class="skip" href="#main">{t['skip']}</a>
<header class="top"><nav aria-label="Navigation" class="wrap"><a class="brand" href="./"><img alt="" height="40" src="{pre}img/logo.png" width="40"/><span>Scrivlens<small>{t['tagline']}</small></span></a>
<div class="links"><a href="./#features">{t['features']}</a><a href="support.html">{t['support']}</a><a class="lang" href="{other_href}" hreflang="{t['other']}" lang="{t['other']}" aria-label="{t['other_aria']}">{t['other_label']}</a>
</div></nav>
</header>
<main id="main">
{body}
</main>
<footer>
<div class="wrap footer-grid"><a class="brand" href="./"><img alt="" height="32" src="{pre}img/logo.png" width="32"/><span>Scrivlens</span></a><div><a href="support.html">{t['support']}</a><a href="privacy.html">{t['privacy']}</a><a href="https://minh.systems/MinhNguyenStudios/impressum.html">{t['imprint']}</a>
</div>
</div>
<div class="wrap footer-bottom"><span>© 2026 Minh Nguyen Studios · Michel Nguyen</span><span>{t['footer_note']}</span></div><p class="note" style="margin:10px 0 0;font-size:12px">{TM[lang]}</p><p style="margin:16px 0 4px"><a href="https://minh.systems/MinhNguyenStudios/" aria-label="Minh Nguyen Studios" style="display:inline-block;line-height:0;border-radius:8px;overflow:hidden;opacity:.92"><picture><source srcset="{pre}img/studio-dunkel.png" media="(prefers-color-scheme: dark)"><img src="{pre}img/studio-hell.png" width="200" height="47" alt="Minh Nguyen Studios" loading="lazy" style="width:200px;height:auto"></picture></a></p></footer></body></html>
'''

def index(lang):
    t = T[lang]; pre = "" if lang == "de" else "../"
    trust = "".join(f"<li>{svg(i)}{l}</li>" for i, l in t["trust"])
    cards = "".join(f'''<article class="feature-card">
<div class="card-top"><span class="ico">{svg(i)}</span><span class="card-number">0{n+1}</span></div>
<h3>{h}</h3><ul style="padding-left:18px;margin:14px 0 0;color:var(--muted);font-size:14px">{"".join(f'<li style="margin:6px 0">{x}</li>' for x in items)}</ul>
</article>''' for n, (i, h, items) in enumerate(t["cards"]))
    honest = "".join(f'<li style="margin:12px 0;color:var(--ink)">{x}</li>' for x in t["honest"])
    faqs = "".join(f"<details open><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faqs"])
    shot = "screenshot-de.png" if lang == "de" else "screenshot-en.png"
    visual = (f'<img alt="Scrivlens" src="{pre}img/{shot}" width="1360" height="821" style="width:100%;height:auto;border-radius:12px;box-shadow:var(--shadow);position:relative"/>'
              if (ROOT / "img" / shot).exists() else
              f'<div aria-hidden="true" class="visual-orbit"></div><img alt="Scrivlens" src="{pre}img/logo.png" width="260" height="260" style="width:min(260px,60vw);height:auto;border-radius:56px;position:relative"/>')
    body = f'''<section class="hero">
<div class="wrap hero-grid">
<div class="hero-copy">
<p class="eyebrow"><span class="status-dot"></span>{t['eyebrow']}</p>
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
<div class="actions"><a class="btn" href="{STORE}" data-store-id="9MVDTXHP98R1">{t['cta']}</a><a class="text-link" href="#buy">{t['cta2']} <span aria-hidden="true">↗</span></a>
</div>
<p class="note">{t['note']}</p>
</div>
<div class="hero-visual" style="display:flex;align-items:center;justify-content:center">
{visual}
</div>
</div>
</section>
<div class="wrap">
<ul class="trust">{trust}</ul>
</div>
<section id="features">
<div class="wrap">
<div class="section-heading">
<p class="kicker">{t['kicker1']}</p>
<h2>{t['h2a']}</h2>
</div>
<div class="feature-grid" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">
{cards}
</div>
</div>
</section>
<section id="honest">
<div class="wrap import-grid"><div>
<p class="kicker">{t['kicker2']}</p>
<h2>{t['h2b']}</h2>
</div>
<div class="bank-card">
<ul style="padding-left:20px;margin:0">{honest}</ul>
</div>
</div>
</section>
<section id="buy">
<div class="wrap">
<div class="purchase-card"><div>
<p class="kicker">{t['kicker3']}</p>
<h2>{t['h2c']}</h2><p>{t['buy']}</p>
</div>
<div class="purchase-action"><img alt="Scrivlens" height="80" src="{pre}img/logo.png" width="80"/>
<p class="note">{t['buy_note']}</p>
</div>
</div>
</div>
</section>
<section class="privacy-section">
<div class="wrap privacy-grid">
<div aria-hidden="true" class="privacy-mark">{svg('lock')}</div><div>
<p class="kicker">{t['kicker4']}</p>
<h2>{t['h2d']}</h2><p>{t['priv']}</p><a class="text-link" href="privacy.html">{t['priv_more']} <span aria-hidden="true">↗</span></a>
</div>
</div>
</section>
<section class="faq-section">
<div class="wrap faq-grid"><div>
<h2>{t['faq']}</h2><a class="text-link" href="support.html">{t['support']} <span aria-hidden="true">↗</span></a>
</div><div>
{faqs}
</div>
</div>
</section>'''
    return page(lang, "index.html", t["index_title"], t["index_desc"], body)

def doc(lang, name, title, desc, h1, sections, stand=None):
    head = f'<header class="doc-head"><h1>{h1}</h1>' + (f"\n<p>{stand}</p>" if stand else "") + "</header>"
    secs = "".join(f'<section class="card doc-section">\n<h2>{h}</h2>\n{b if b.startswith("<") else "<p>" + b + "</p>"}\n</section>\n' for h, b in sections)
    return page(lang, name, title, desc, f'<div class="wrap doc">\n<div>\n{head}\n{secs}</div>\n</div>', doc=True)

for lang in ("de", "en"):
    t = T[lang]; out = ROOT if lang == "de" else ROOT / "en"
    (out / "index.html").write_text(index(lang), encoding="utf-8")
    (out / "support.html").write_text(doc(lang, "support.html", t["sup_title"], t["sup_desc"], t["sup_h1"], t["sup"]), encoding="utf-8")
    (out / "privacy.html").write_text(doc(lang, "privacy.html", t["pri_title"], t["pri_desc"], t["pri_h1"], t["pri"], f"{t['stand']}: {DATE[lang]}"), encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
urls = "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in ["index.html", "support.html", "privacy.html", "en/index.html", "en/support.html", "en/privacy.html"])
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print("ok")
