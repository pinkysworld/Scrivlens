#!/usr/bin/env python3
"""Erzeugt die statischen Seiten (DE im Wurzelordner, EN unter en/). Aufruf: python3 build.py"""
import pathlib
ROOT = pathlib.Path(__file__).parent
BASE = "https://minh.systems/Scrivlens/"
# Erst verlinken, wenn die Produktseite öffentlich ist
STORE = "https://apps.microsoft.com/detail/9MVDTXHP98R1"
IMPRINT = "https://minh.systems/MinhNguyenStudios/impressum.html"
MAIL = '<a href="mailto:mip@gmx.biz">mip@gmx.biz</a>'
DATE = {"de": "15. Dezember 2026", "en": "15 December 2026"}
CSS_VERSION = 3

TM = {"de": "Scrivlens ist ein unabhängiges Produkt und steht in keiner Verbindung zu Literature &amp; Latte Ltd. oder Ulysses GmbH. Scrivener ist eine Marke von Literature &amp; Latte Ltd.",
      "en": "Scrivlens is an independent product and is not affiliated with Literature &amp; Latte Ltd. or Ulysses GmbH. Scrivener is a trademark of Literature &amp; Latte Ltd."}

T = {
"de": dict(
  skip="Zum Inhalt", home="Scrivlens", support="Hilfe", privacy="Datenschutz", imprint="Impressum", contact="Kontakt",
  other="en", other_label="English", other_aria="Switch to English",
  footer_note="Diese Website setzt keine Cookies und lädt keine fremden Skripte oder Schriften.",
  index_title="Scrivlens: Scrivener-Projekte unter Windows lesen und exportieren",
  index_desc="Scrivlens für Windows öffnet .scriv-Projekte und ZIP-Backups nur lesend: Binder, Texte, Synopsen, Notizen, Wortzahlen, Volltextsuche, Export nach DOCX, PDF, Markdown und HTML. Lokal, Einmalkauf.",
  h1="Scrivener-Projekte unter Windows lesen",
  lead="Scrivlens öffnet .scriv-Projekte und ZIP-Backups auf einem Windows-PC, auch wenn dort kein Scrivener installiert ist. Du kannst die Texte lesen, im ganzen Projekt suchen und das Manuskript als Word-, PDF-, Markdown- oder HTML-Datei speichern. Bearbeiten kannst du nichts, die Projektdateien bleiben unverändert.",
  cta="Demnächst im Microsoft Store",
  meta="Für Windows 10 und 11. Geplant: kostenlos testen, danach Einmalkauf.",
  hero_alt="Scrivlens mit einem Beispielprojekt: links der Binder, in der Mitte der Text eines Kapitels, rechts Synopse, Metadaten und Wortzahl",
  hero_cap="Ein Beispielprojekt in Scrivlens. Links der Binder, in der Mitte der Text, rechts der Inspektor.",
  who_h="Wofür das gedacht ist",
  who=["Du lektorierst und bekommst ein Manuskript als Scrivener-Projekt, oft als ZIP-Datei. Scrivener hast du nicht. Du willst den Text lesen, die Notizen der Autorin sehen und eine Word-Datei für deine Anmerkungen haben.",
       "Du schreibst am Mac, sitzt tagsüber aber an einem Windows-PC. Dort willst du nachlesen, was in Kapitel 12 steht, oder schnell ein PDF für deine Testleser erzeugen.",
       "Du hast noch alte Projekte aus Scrivener&nbsp;1 für Windows und willst wissen, was darin steht, ohne sie umzuwandeln."],
  formats="Scrivlens liest Projekte aus Scrivener&nbsp;3 (Windows und Mac), Scrivener&nbsp;2 (Mac) und Scrivener&nbsp;1 (Windows), als Ordner oder als ZIP-Backup.",
  rows=[
    ("lesen", "Lesen",
     ["Der Binder zeigt das Projekt so, wie es angelegt ist: Manuskript, Recherche und Papierkorb in derselben Reihenfolge. Klickst du einen Ordner an, stehen alle Texte darin hintereinander.",
      "Rechts stehen Synopse, Notizen, Label, Status, Schlagwörter und die Wortzahl. Bilder aus der Recherche (PNG, JPEG, GIF, BMP, WebP) und PDFs öffnen sich direkt in der Leseansicht."],
     "app/research-de.png", 1360, 821, "Ein Recherche-Bild mit einer Hafenskizze in der Leseansicht, rechts Label und Typ im Inspektor", "Eine Skizze aus dem Recherche-Ordner."),
    ("suchen", "Suchen",
     ["Strg+F durchsucht Titel, Texte, Synopsen und Notizen im ganzen Projekt. In der Trefferliste steht jeweils ein Stück Text drumherum, damit du siehst, ob es der richtige ist.",
      "Ein Klick springt zur Stelle und markiert sie. Esc schließt die Suche wieder."],
     "app/search-de.png", 1200, 600, "Suche nach dem Wort key mit vier Treffern in drei Dokumenten, darunter ein Treffer in einer Synopse", "Vier Treffer für „key“, einer davon in einer Synopse."),
    ("export", "Exportieren",
     ["Mit Strg+E speicherst du das Manuskript, die Auswahl im Binder oder das ganze Projekt als DOCX, PDF, Markdown oder HTML. Die Reihenfolge ist die des Binders.",
      "Auf Wunsch kommen Dokumenttitel als Überschriften, Szenentrenner, Synopsen und Notizen mit. DOCX öffnet sich in Word und LibreOffice."],
     "app/export-dialog-de.png", 518, 704, "Dialog Manuskript exportieren mit Auswahl von Format, Inhalt und Optionen", "Der Export-Dialog. In der Testversion steht dort ein Hinweis."),
  ],
  limits_h="Was Scrivlens nicht kann",
  limits=["Bearbeiten. Zum Schreiben brauchst du weiterhin Scrivener. Scrivlens öffnet alle Dateien nur lesend und legt im Projektordner nichts an.",
          "Die Kompilierung von Scrivener nachbauen. Der Export ist eine saubere Lesefassung, ohne die dortigen Formateinstellungen.",
          "Projekte aus Scrivener&nbsp;1 für Mac und Ulysses-Bibliotheken öffnen. Beides ist für später geplant."],
  buy_h="Testversion und Kauf",
  buy=["Die Testversion hat kein Zeitlimit und öffnet dein ganzes Projekt: Binder, Synopsen, Metadaten, Wortzahlen und Suchtreffer siehst du überall. So prüfst du, ob dein Projekt sauber aufgeht. Volltext, Notizen und Export gibt es in der Testversion für die ersten drei Dokumente eines Projekts.",
       "Für alles andere kaufst du Scrivlens einmal im Microsoft Store. Es gibt kein Abo und kein Konto bei uns. Die App erscheint dort demnächst."],
  priv_h="Datenschutz",
  priv="Scrivlens hat keine eigene Internetverbindung und sendet nichts: keine Telemetrie, keine Werbung, kein Konto. Nur der Microsoft Store meldet sich für Kauf und Lizenzprüfung bei Microsoft.",
  priv_more="Datenschutzerklärung lesen",
  faq_h="Fragen",
  faqs=[("Brauche ich Scrivener?", "Nein. Scrivlens liest das Projektformat selbst."),
        ("Kann Scrivlens mein Projekt beschädigen?", "Nein. Alle Dateien werden nur gelesen. ZIP-Backups entpackt die App im Arbeitsspeicher oder im Temp-Ordner von Windows."),
        ("Was ist mit beschädigten Projekten?", "Scrivlens zeigt, was lesbar ist, und markiert fehlende oder unvollständige Texte. Vor einem Export mit Lücken fragt die App nach."),
        ("Wohin mit Fragen oder Fehlern?", f"An {MAIL}. Die App-Version findest du unter F1. Weitere Hinweise stehen auf der <a href=\"support.html\">Hilfeseite</a>.")],
  sup_title="Hilfe – Scrivlens", sup_desc="Kurzanleitung für Scrivlens: Projekt öffnen, lesen, suchen, exportieren, Tastatur, Kontakt.",
  sup_h1="Hilfe",
  sup=[("Erste Schritte", "<ol><li>„Öffnen“ wählen (Strg+O) und den .scriv-Ordner, die .scrivx-Datei oder ein ZIP-Backup auswählen. Du kannst das Projekt auch ins Fenster ziehen.</li><li>Links im Binder ein Dokument oder einen Ordner anklicken. In der Mitte erscheint der Text.</li><li>Rechts im Inspektor stehen Synopse, Notizen, Label, Status und Wortzahlen. Strg+Umschalt+I blendet ihn ein und aus.</li><li>Mit Strg+F im ganzen Projekt suchen und einen Treffer anklicken.</li><li>„Exportieren“ (Strg+E) wählen, Format und Umfang festlegen und speichern.</li></ol>"),
       ("Welche Projekte?", "<p>Scrivener&nbsp;3 (Windows und Mac), Scrivener&nbsp;2 (Mac) und Scrivener&nbsp;1 (Windows), jeweils als Ordner oder als ZIP-Backup. Ein .scriv-Projekt ist eigentlich ein Ordner. Unter Windows wählst du ihn über „Ordner öffnen“ oder die darin liegende .scrivx-Datei.</p>"),
       ("Export", "<p>Exportiert wird in Binder-Reihenfolge: das Manuskript, die Auswahl im Binder oder das ganze Projekt. DOCX öffnet sich in Word und LibreOffice, PDF eignet sich zum Weitergeben, Markdown und HTML für eigene Werkzeuge. Optionen: Titel als Überschriften, Szenentrenner, Synopsen und Notizen.</p>"),
       ("Tastatur", "<table><tbody><tr><td>Strg+O</td><td>Projekt öffnen</td></tr><tr><td>Strg+F</td><td>Im Projekt suchen</td></tr><tr><td>Strg+E</td><td>Exportieren</td></tr><tr><td>Strg+Umschalt+I</td><td>Inspektor ein- und ausblenden</td></tr><tr><td>Strg+W</td><td>Projekt schließen</td></tr><tr><td>Strg+Plus / Strg+Minus</td><td>Leseansicht vergrößern oder verkleinern</td></tr><tr><td>F1</td><td>Infos zur App</td></tr><tr><td>Esc</td><td>Suche schließen</td></tr></tbody></table><p>Im Binder bewegst du dich mit den Pfeiltasten. Rechts und Links klappen Ordner auf und zu.</p>"),
       ("Testversion und Kauf", "<p>Die Testversion ist zeitlich unbegrenzt. Sie öffnet das ganze Projekt mit Binder, Synopsen, Wortzahlen und Suchtreffern; Volltext, Notizen und Export gibt es für die ersten drei Dokumente. Die Vollversion kaufst du einmal im Microsoft Store.</p>"),
       ("Kontakt", f"<p>Fragen oder ein Fehler? Schreib an {MAIL}. Hilfreich sind die App-Version (F1) und die Schritte bis zum Fehler. Schick bitte nur dann ein Projekt mit, wenn es nichts Privates enthält.</p>"),
       ("Marken", "<p>" + TM["de"] + "</p>")],
  pri_title="Datenschutzerklärung – Scrivlens", pri_desc="Datenschutzerklärung der Windows-App Scrivlens: vollständig lokale, nur lesende Verarbeitung, keine Datenübertragung, Microsoft Store.",
  pri_h1="Datenschutzerklärung", stand="Stand",
  pri=[("Verantwortlicher", f'Michel Nguyen, Minh Nguyen Studios. Die vollständige Anschrift steht im <a href="{IMPRINT}">Impressum</a>. Kontakt für Datenschutzanfragen: {MAIL}.'),
       ("Deine Projekte", "Scrivlens öffnet die Projekte, die du auswählst, ausschließlich auf deinem Gerät und nur lesend. Die App verändert keine Projektdateien und legt im Projektordner nichts an. Exporte speichert sie nur an dem Ort, den du im Speicherdialog wählst. Inhalte werden weder an uns noch an Dritte übertragen. Die App hat keinen eigenen Netzwerkzugriff; Links in Texten öffnen sich erst nach deinem Klick in deinem Browser."),
       ("Lokal gespeicherte Daten", "Im Ordner %LocalAppData%\\Scrivlens speichert die App ihre Einstellungen (settings.json: zuletzt geöffnete Projekte, Zoomstufe, Sichtbarkeit des Inspektors). Für Leseansicht, gezippte Backups und PDF-Export legt sie vorübergehend Dateien im Temp-Ordner von Windows an und löscht sie beim Schließen. Die Leseansicht nutzt Microsoft Edge WebView2; WebView2 führt dafür einen eigenen lokalen Zwischenspeicher. Nach einem unerwarteten Fehler kann dort last-crash.txt technische Fehlerdetails mit Dateipfaden enthalten. Nichts davon wird versendet; du kannst die Dateien jederzeit löschen."),
       ("Microsoft Store", 'Wenn du die App über den Microsoft Store beziehst, kann sie zur Prüfung von Testversion und Kauf mit Microsoft-Store-Diensten kommunizieren. Dabei werden keine Inhalte deiner Projekte übertragen. Microsoft verarbeitet Store-, Kauf- und Lizenzdaten nach den eigenen Datenschutzbestimmungen (<a href="https://privacy.microsoft.com/">privacy.microsoft.com</a>).'),
       ("Keine Werbung, keine Analyse", "Scrivlens enthält keine Werbung, keine Analyse- oder Tracking-Werkzeuge und verlangt kein Konto. Windows selbst kann eigene Diagnosedaten verarbeiten; das liegt außerhalb dieser App."),
       ("Diese Website", 'Diese Website setzt keine Cookies, nutzt keine Tracker und lädt keine externen Skripte. Sie wird über GitHub Pages bereitgestellt; GitHub kann dabei technisch notwendige Zugriffsdaten wie die IP-Adresse verarbeiten (<a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub-Datenschutzerklärung</a>).'),
       ("Deine Rechte", f'Da wir aus der App keine personenbezogenen Daten erhalten, können wir dazu in der Regel keine Auskunft geben. Für Anfragen zu Auskunft, Berichtigung, Löschung oder Beschwerden erreichst du uns unter {MAIL}. Du hast außerdem das Recht, dich bei einer Datenschutz-Aufsichtsbehörde zu beschweren.')],
),
"en": dict(
  skip="Skip to content", home="Scrivlens", support="Help", privacy="Privacy", imprint="Imprint", contact="Contact",
  other="de", other_label="Deutsch", other_aria="Auf Deutsch lesen",
  footer_note="This website sets no cookies and loads no third-party scripts or fonts.",
  index_title="Scrivlens: read and export Scrivener projects on Windows",
  index_desc="Scrivlens for Windows opens .scriv projects and zipped backups read-only: binder, texts, synopses, notes, word counts, full-text search, export to DOCX, PDF, Markdown and HTML. Local, one-time purchase.",
  h1="Read Scrivener projects on Windows",
  lead="Scrivlens opens .scriv projects and zipped backups on a Windows PC, even if Scrivener isn’t installed there. You can read the texts, search the whole project and save the manuscript as a Word, PDF, Markdown or HTML file. You can’t edit anything, and the project files stay exactly as they are.",
  cta="Coming soon to the Microsoft Store",
  meta="For Windows 10 and 11. Planned: free to try, then a one-time purchase.",
  hero_alt="Scrivlens with a sample project: the binder on the left, a chapter’s text in the middle, synopsis, metadata and word count on the right",
  hero_cap="A sample project in Scrivlens. Binder on the left, text in the middle, inspector on the right.",
  who_h="What it’s for",
  who=["You’re an editor and receive a manuscript as a Scrivener project, often as a zip file. You don’t have Scrivener. You want to read the text, see the author’s notes and get a Word file for your comments.",
       "You write on a Mac but spend the day at a Windows PC. There you want to check what happens in chapter 12, or quickly make a PDF for your beta readers.",
       "You still have old projects from Scrivener&nbsp;1 for Windows and want to see what’s in them without converting anything."],
  formats="Scrivlens reads projects from Scrivener&nbsp;3 (Windows and Mac), Scrivener&nbsp;2 (Mac) and Scrivener&nbsp;1 (Windows), as a folder or a zipped backup.",
  rows=[
    ("read", "Reading",
     ["The binder shows the project the way it was set up: manuscript, research and trash in the same order. Click a folder and all the texts inside it appear one after another.",
      "On the right you see synopsis, notes, label, status, keywords and word count. Research images (PNG, JPEG, GIF, BMP, WebP) and PDFs open right in the reader."],
     "app/research-de.png", 1360, 821, "A research image with a harbour sketch in the reader, label and type in the inspector on the right", "A sketch from the research folder (German interface)."),
    ("search", "Searching",
     ["Ctrl+F searches titles, texts, synopses and notes across the whole project. Each hit in the list comes with a bit of surrounding text, so you can tell whether it’s the one you want.",
      "One click jumps to the spot and highlights it. Esc closes the search."],
     "app/search-en.png", 1200, 600, "Search for “brass key” with one hit, highlighted in the text", "One hit for “brass key”, highlighted in the text."),
    ("export", "Exporting",
     ["Ctrl+E saves the manuscript, the binder selection or the whole project as DOCX, PDF, Markdown or HTML, in binder order.",
      "If you like, document titles become headings and scene separators, synopses and notes are included. DOCX opens in Word and LibreOffice."],
     "app/export-dialog-de.png", 518, 704, "Export manuscript dialog with choices for format, content and options", "The export dialog (German interface). The trial shows a note there."),
  ],
  limits_h="What Scrivlens can’t do",
  limits=["Edit. You still need Scrivener to write. Scrivlens opens every file read-only and creates nothing inside the project folder.",
          "Recreate Scrivener’s compile. Export gives you a clean reading copy without Scrivener’s format settings.",
          "Open Scrivener&nbsp;1 for Mac projects or Ulysses libraries. Both are planned for later."],
  buy_h="Trial and purchase",
  buy=["The trial has no time limit and opens your whole project: the binder, synopses, metadata, word counts and search hits are visible throughout, so you can check that your project opens properly. Full text, notes and export are available for the first three documents of each project.",
       "For everything else, you buy Scrivlens once in the Microsoft Store. No subscription and no account with us. It will be available there soon."],
  priv_h="Privacy",
  priv="Scrivlens has no network connection of its own and sends nothing: no telemetry, no ads, no account. Only the Microsoft Store contacts Microsoft for purchase and licence checks.",
  priv_more="Read the privacy policy",
  faq_h="Questions",
  faqs=[("Do I need Scrivener?", "No. Scrivlens reads the project format itself."),
        ("Can Scrivlens damage my project?", "No. Every file is only read. Zipped backups are unpacked in memory or in the Windows temp folder."),
        ("What about damaged projects?", "Scrivlens shows what it can read and marks missing or incomplete texts. Before exporting with gaps, the app asks you first."),
        ("Where do I send questions or bugs?", f"To {MAIL}. You’ll find the app version under F1. More tips are on the <a href=\"support.html\">help page</a>.")],
  sup_title="Help – Scrivlens", sup_desc="Quick guide to Scrivlens: open a project, read, search, export, keyboard, contact.",
  sup_h1="Help",
  sup=[("Getting started", "<ol><li>Choose “Open” (Ctrl+O) and select the .scriv folder, the .scrivx file or a zipped backup. You can also drag the project onto the window.</li><li>Click a document or folder in the binder on the left. Its text appears in the middle.</li><li>The inspector on the right shows synopsis, notes, label, status and word counts. Ctrl+Shift+I shows or hides it.</li><li>Press Ctrl+F to search the whole project and click a hit.</li><li>Choose “Export” (Ctrl+E), pick format and scope, and save.</li></ol>"),
       ("Which projects?", "<p>Scrivener&nbsp;3 (Windows and Mac), Scrivener&nbsp;2 (Mac) and Scrivener&nbsp;1 (Windows), each as a folder or a zipped backup. A .scriv project is really a folder. On Windows, choose it with “Open folder” or pick the .scrivx file inside it.</p>"),
       ("Export", "<p>Export follows binder order: the manuscript, the binder selection or the whole project. DOCX opens in Word and LibreOffice, PDF is good for sharing, Markdown and HTML suit your own tools. Options: titles as headings, scene separators, synopses and notes.</p>"),
       ("Keyboard", "<table><tbody><tr><td>Ctrl+O</td><td>Open a project</td></tr><tr><td>Ctrl+F</td><td>Search the project</td></tr><tr><td>Ctrl+E</td><td>Export</td></tr><tr><td>Ctrl+Shift+I</td><td>Show or hide the inspector</td></tr><tr><td>Ctrl+W</td><td>Close the project</td></tr><tr><td>Ctrl+Plus / Ctrl+Minus</td><td>Zoom the reader in or out</td></tr><tr><td>F1</td><td>App info</td></tr><tr><td>Esc</td><td>Close search</td></tr></tbody></table><p>Use the arrow keys in the binder. Right and Left expand and collapse folders.</p>"),
       ("Trial and purchase", "<p>The trial has no time limit. It opens the whole project with binder, synopses, word counts and search hits; full text, notes and export are available for the first three documents. Buy the full version once in the Microsoft Store.</p>"),
       ("Contact", f"<p>Questions or a bug? Write to {MAIL}. Please include the app version (F1) and the steps that lead to the problem. Only send a project if it holds nothing private.</p>"),
       ("Trademarks", "<p>" + TM["en"] + "</p>")],
  pri_title="Privacy policy – Scrivlens", pri_desc="Privacy policy of the Windows app Scrivlens: fully local, read-only processing, no data transfer, Microsoft Store.",
  pri_h1="Privacy policy", stand="Last updated",
  pri=[("Controller", f'Michel Nguyen, Minh Nguyen Studios. The full postal address is in the <a href="{IMPRINT}">imprint</a>. Privacy contact: {MAIL}.'),
       ("Your projects", "Scrivlens opens the projects you choose only on your device and only read-only. The app never changes project files and creates nothing inside the project folder. It saves exports only where you choose in the save dialog. No content is sent to us or to third parties. The app has no network access of its own; links in texts open in your browser only after you click them."),
       ("Data stored locally", "In %LocalAppData%\\Scrivlens the app keeps its settings (settings.json: recently opened projects, zoom level, inspector visibility). For the reader, zipped backups and PDF export it temporarily creates files in the Windows temp folder and deletes them on closing. The reader uses Microsoft Edge WebView2, which keeps its own local cache. After an unexpected error, last-crash.txt there may contain technical details including file paths. None of this is sent anywhere; you can delete these files at any time."),
       ("Microsoft Store", 'If you get the app from the Microsoft Store, it may communicate with Microsoft Store services to check the trial and purchase. No content of your projects is transmitted. Microsoft processes store, purchase and licence data under its own privacy terms (<a href="https://privacy.microsoft.com/">privacy.microsoft.com</a>).'),
       ("No ads, no analytics", "Scrivlens contains no advertising, no analytics or tracking tools and requires no account. Windows itself may process its own diagnostic data; that is outside this app."),
       ("This website", 'This website sets no cookies, uses no trackers and loads no external scripts. It is served by GitHub Pages; GitHub may process technically necessary access data such as the IP address (<a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>).'),
       ("Your rights", f'As we receive no personal data from the app, we usually cannot provide information about it. For requests regarding access, correction, deletion or complaints, contact {MAIL}. You also have the right to lodge a complaint with a data protection supervisory authority.')],
)}

SHOTS = {"de": ("screenshot-de.png", "app/dark-de.png"), "en": ("screenshot-en.png", "app/dark-en.png")}


def page(lang, name, title, desc, body):
    t = T[lang]; pre = "" if lang == "de" else "../"; here = "" if lang == "de" else "en/"
    other_href = (f"../{name}" if lang == "en" else f"en/{name}").replace("index.html", "") or "./"
    url = BASE + here + name
    alt = lambda l: BASE + ("" if l == "de" else "en/") + name
    def nav(n, label):
        cur = ' aria-current="page"' if n == name else ""
        return f'<a href="{n}"{cur}>{label}</a>'
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#fbfaf7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#16181b" media="(prefers-color-scheme: dark)">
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
<meta property="og:image" content="{BASE}img/{SHOTS[lang][0]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}favicon.png">
<link rel="apple-touch-icon" href="{pre}img/logo.png">
<link rel="stylesheet" href="{pre}style.css?v={CSS_VERSION}">
</head><body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
<a class="brand" href="./"><img alt="" height="28" src="{pre}img/logo.png" width="28">Scrivlens</a>
<nav aria-label="{'Hauptnavigation' if lang == 'de' else 'Main'}">{nav('support.html', t['support'])}{nav('privacy.html', t['privacy'])}<a href="{other_href}" hreflang="{t['other']}" lang="{t['other']}" aria-label="{t['other_aria']}">{t['other_label']}</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<p class="foot-links"><a href="support.html">{t['support']}</a> <a href="privacy.html">{t['privacy']}</a> <a href="{IMPRINT}">{t['imprint']}</a> <a href="mailto:mip@gmx.biz">{t['contact']}</a></p>
<p>© 2026 Minh Nguyen Studios · Michel Nguyen. {t['footer_note']}</p>
<p class="tm">{TM[lang]}</p>
<p class="studio"><a href="https://minh.systems/MinhNguyenStudios/"><picture><source srcset="{pre}img/studio-dunkel.png" media="(prefers-color-scheme: dark)"><img src="{pre}img/studio-hell.png" width="180" height="42" alt="Minh Nguyen Studios" loading="lazy"></picture></a></p>
</div></footer>
</body></html>
'''


def figure(pre, src, w, h, alt, cap, cls=""):
    return (f'<figure class="shot{cls}"><img src="{pre}img/{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy">'
            f'<figcaption>{cap}</figcaption></figure>')


def index(lang):
    t = T[lang]; pre = "" if lang == "de" else "../"
    light, dark = SHOTS[lang]
    who = "".join(f"<li>{x}</li>" for x in t["who"])
    rows = "".join(f'''<section class="row" id="{rid}">
<div class="row-text"><h2>{h}</h2>{"".join(f"<p>{p}</p>" for p in ps)}</div>
{figure(pre, src, w, hh, alt, cap, " narrow" if w < 1000 else "")}
</section>
''' for rid, h, ps, src, w, hh, alt, cap in t["rows"])
    limits = "".join(f"<li>{x}</li>" for x in t["limits"])
    faqs = "".join(f"<dt>{q}</dt><dd>{a}</dd>" for q, a in t["faqs"])
    body = f'''<div class="wrap">
<section class="intro">
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
<p class="cta"><strong class="store-status">{t['cta']}</strong> <span>{t['meta']}</span></p>
</section>
<figure class="shot hero-shot"><picture><source srcset="{pre}img/{dark}" media="(prefers-color-scheme: dark)"><img src="{pre}img/{light}" width="1360" height="821" alt="{t['hero_alt']}"></picture>
<figcaption>{t['hero_cap']}</figcaption></figure>
<section class="who">
<h2>{t['who_h']}</h2>
<ul>{who}</ul>
<p>{t['formats']}</p>
</section>
{rows}<section class="text-block">
<h2>{t['limits_h']}</h2>
<ul>{limits}</ul>
</section>
<section class="text-block" id="buy">
<h2>{t['buy_h']}</h2>
{"".join(f"<p>{p}</p>" for p in t['buy'])}
<p><strong class="store-status">{t['cta']}</strong></p>
</section>
<section class="text-block">
<h2>{t['priv_h']}</h2>
<p>{t['priv']} <a href="privacy.html">{t['priv_more']}</a></p>
</section>
<section class="text-block">
<h2>{t['faq_h']}</h2>
<dl class="faq">{faqs}</dl>
</section>
</div>'''
    return page(lang, "index.html", t["index_title"], t["index_desc"], body)


def doc(lang, name, title, desc, h1, sections, stand=None):
    head = f"<h1>{h1}</h1>" + (f'\n<p class="stand">{stand}</p>' if stand else "")
    secs = "".join(f'<section>\n<h2>{h}</h2>\n{b if b.startswith("<") else "<p>" + b + "</p>"}\n</section>\n' for h, b in sections)
    return page(lang, name, title, desc, f'<div class="wrap doc">\n{head}\n{secs}</div>')


for lang in ("de", "en"):
    t = T[lang]; out = ROOT if lang == "de" else ROOT / "en"
    (out / "index.html").write_text(index(lang), encoding="utf-8")
    (out / "support.html").write_text(doc(lang, "support.html", t["sup_title"], t["sup_desc"], t["sup_h1"], t["sup"]), encoding="utf-8")
    (out / "privacy.html").write_text(doc(lang, "privacy.html", t["pri_title"], t["pri_desc"], t["pri_h1"], t["pri"], f"{t['stand']}: {DATE[lang]}"), encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
urls = "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in ["index.html", "support.html", "privacy.html", "en/index.html", "en/support.html", "en/privacy.html"])
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print("ok")
