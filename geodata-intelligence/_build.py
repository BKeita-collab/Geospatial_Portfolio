"""Generate the bilingual GitHub Pages site with python _build.py."""
from html import escape
import sys
from pathlib import Path
from posixpath import relpath


ROOT = Path(__file__).resolve().parent
PUBLIC_BASE = "https://bkeita-collab.github.io/Geospatial_Portfolio/geodata-intelligence/"
GITHUB = "https://github.com/BKeita-collab"
SECTIONS = (
    ("home", "", "", "Accueil", "Home"),
    ("about", "a-propos", "about", "À propos", "About"),
    ("contact", "contact", "contact", "Contact", "Contact"),
    ("blog", "blog", "blog", "Blog", "Blog"),
    ("training", "formation", "training", "Formation", "Training"),
    ("maps", "cartographie", "cartography", "Cartographie", "Cartography"),
    ("services", "services", "services", "Services", "Services"),
    ("resources", "ressources", "resources", "Ressources", "Resources"),
)

DOCS = (
    ("QGIS", "https://docs.qgis.org/latest/"),
    ("ArcGIS Pro", "https://pro.arcgis.com/"),
    ("GDAL", "https://gdal.org/en/stable/tutorials/index.html"),
    ("Python", "https://docs.python.org/3/tutorial/"),
    ("Microsoft Power Platform", "https://learn.microsoft.com/training/powerplatform/"),
)


def page_path(section, lang):
    row = next(row for row in SECTIONS if row[0] == section)
    root = Path("en") if lang == "en" else Path()
    return root / row[1 if lang == "fr" else 2] / "index.html"


def link_to(section, lang, page):
    path = relpath(page_path(section, lang).parent, page.parent)
    return f"{path}/"


def public_url(section, lang):
    directory = page_path(section, lang).parent
    return PUBLIC_BASE if directory == Path(".") else f"{PUBLIC_BASE}{directory.as_posix()}/"


def heading(title, text=""):
    paragraph = f"<p>{text}</p>" if text else ""
    return f'<div class="page-intro"><h1>{title}</h1>{paragraph}</div>'


def cards(items):
    return '<ul class="card-grid">' + "".join(
        f'<li><h3>{title}</h3>{body}</li>' for title, body in items
    ) + "</ul>"


def links(items):
    return '<ul class="link-list">' + "".join(
        f'<li><a href="{url}">{label}</a></li>' for label, url in items
    ) + "</ul>"


def render(section, lang):
    fr = lang == "fr"
    page = page_path(section, lang)
    asset = relpath(".", page.parent) + "/"
    contact = link_to("contact", lang, page)
    offer_page = link_to("services", lang, page)
    maps = link_to("maps", lang, page)
    button_label = "Discuter d’une mission" if fr else "Discuss an assignment"
    button = f'<a class="action" href="{contact}">{button_label}</a>'
    profile = ("Ingénieur géomètre et consultant SIG en Île-de-France, j’interviens principalement à distance."
               if fr else "I’m a surveying engineer and GIS consultant based in the Paris region. I work primarily remotely.")
    offers = (
        (
            ("data", "Convertir et contrôler vos données", "Python · GDAL",
             "Préparer un traitement par lots pour convertir des fichiers raster ou vectoriels et contrôler les données reçues.",
             "Un script réutilisable, un exemple de sortie et une notice."),
            ("gis", "Structurer un projet SIG et produire des cartes", "QGIS · ArcGIS",
             "Rassembler vos couches, réaliser une analyse spatiale ou préparer une carte pour communiquer un résultat.",
             "Un projet SIG organisé et les cartes ou couches convenues."),
            ("automation", "Automatiser vos validations et notifications", "Microsoft Power Platform",
             "Automatiser le suivi de demandes et les relances lorsqu’un dossier passe par plusieurs personnes.",
             "Un flux testé et un guide de reprise."),
        ) if fr else (
            ("data", "Convert and validate your data", "Python · GDAL",
             "Build a batch process to convert raster or vector files and check incoming data.",
             "A reusable script, sample output and instructions."),
            ("gis", "Organise a GIS project and produce maps", "QGIS · ArcGIS",
             "Bring layers together, run a spatial analysis or prepare a map to communicate a result.",
             "An organised GIS project and the agreed maps or layers."),
            ("automation", "Automate approvals and notifications", "Microsoft Power Platform",
             "Track requests and automate follow-ups when work passes through several people.",
             "A tested workflow and a handover guide."),
        )
    )
    atlas_title = "Atlas scolaire de Côte d’Ivoire" if fr else "Côte d’Ivoire School Atlas"
    atlas_url = f"{asset}atlas-scolaire/" + ("index.html" if fr else "en.html")
    atlas_description = (
        "Suivez l’évolution des effectifs scolaires de 2018 à 2021. Comparez ensuite les réalisations du programme social de 2023 à juin 2024 dans 33 territoires et 14 districts."
        if fr else "Explore school enrolment from 2018 to 2021. Compare the results of the social programme from 2023 to June 2024 across 33 territories and 14 districts."
    )
    walking_label = "Explorer l’accès à pied" if fr else "Explore walking access"
    walking_note = (
        "Estimation vers 2020 pour les enfants de 6 à 11 ans dans 33 territoires. Les résultats du N’Zi et du Worodougou restent à valider."
        if fr else "Estimated walking access around 2020 for children aged 6–11 in 33 areas. Results for N’Zi and Worodougou are pending review."
    )
    walking_cta = f'''<p>{walking_note}</p><p><a class="action" href="{atlas_url}#view=4" target="_blank" rel="noopener noreferrer">{walking_label} ↗</a></p>'''
    atlas_button = (
        f'<a class="action" href="{atlas_url}" target="_blank" rel="noopener noreferrer">'
        + ("Ouvrir l’atlas dans un nouvel onglet" if fr else "Open the atlas in a new tab") + "</a>"
    )
    map_title = ("Résultats du baccalauréat en Côte d’Ivoire" if fr
                 else "Baccalaureate exam results in Côte d’Ivoire")
    map_description = (
        "Des données publiques ont été préparées avec Python et pandas, intégrées dans QGIS et PostgreSQL, puis représentées sur une carte par région."
        if fr else "Public data was prepared with Python and pandas, integrated into QGIS and PostgreSQL, and mapped by region."
    )
    project_links = (
        ("Géocodage d’adresses historiques à Paris" if fr else "Geocoding historical addresses in Paris", f"{GITHUB}/PIR"),
        ("Serveur de calcul GNSS" if fr else "GNSS processing server", f"{GITHUB}/Projet-geomatique"),
    )
    h2 = next(row[3 if fr else 4] for row in SECTIONS if row[0] == section)

    if section == "home":
        title = "Conseil en géomatique et automatisation" if fr else "GIS and automation consulting"
        intro = ("Je vous aide à préparer vos données géographiques, à produire des cartes et à automatiser les tâches répétitives."
                 if fr else "I help you prepare geospatial data, produce maps and automate repetitive tasks.")
        service_cards = cards([
            (f'<a href="{offer_page}#{key}">{name}</a>',
             f"<p>{detail}</p>")
            for key, name, _, detail, _ in offers
        ])
        content = f'''{heading(title, intro)}
<p>{profile}</p>
<div class="intro-actions">{button}<a href="#services">{"Voir les services" if fr else "Browse services"}</a></div>
<section id="services"><h2>Services</h2>{service_cards}</section>
<section id="projects"><h2>{"Réalisations cartographiques" if fr else "Featured mapping projects"}</h2>
<h3>{atlas_title}</h3><p>{atlas_description}</p>
<p>{atlas_button}</p>
{walking_cta}
<p><a href="{maps}#baccalaureat">{map_title}</a></p>
<p>{map_description}</p></section>
<section id="contact"><h2>{"Parlons de votre projet" if fr else "Let’s talk about your project"}</h2>{button}</section>'''
    elif section == "about":
        work = (
            (("Cadrage", "Nous convenons de l’objectif, des données disponibles et du résultat attendu."),
             ("Validation", "Un premier résultat permet de vérifier que l’approche répond au besoin."),
             ("Livraison", "Je fournis les fichiers convenus et les instructions pour les réutiliser."))
            if fr else
            (("Scope", "We agree on the goal, available data and expected outcome."),
             ("Review", "We review an initial result and confirm the approach."),
             ("Delivery", "I hand over the agreed files and reuse instructions."))
        )
        content = (heading(h2, profile)
                   + f'<section><h2>{"Comment se déroule une mission ?" if fr else "How an assignment works"}</h2>'
                   + cards([(name, f"<p>{text}</p>") for name, text in work]) + "</section>")
    elif section == "services":
        label = "Livrable type" if fr else "Typical deliverable"
        detail = "".join(
            f'<section id="{key}"><h2>{name}</h2><p>{text}</p><p class="tools">{tools}</p>'
            f'<p><strong>{label}</strong> · {result}</p></section>'
            for key, name, tools, text, result in offers
        )
        content = heading(h2) + detail + button
    elif section == "maps":
        map_url = f"{asset}../image/Template_CI.png"
        content = f'''{heading(h2)}
<section id="atlas-scolaire"><h2>{atlas_title}</h2><p>{atlas_description}</p>
<p>{atlas_button}</p>
{walking_cta}</section>
<section id="baccalaureat"><h2>{map_title}</h2><p>{map_description}</p>
<a class="map-preview" href="{map_url}"><img src="{asset}assets/carte-baccalaureat.webp" width="960" height="679" alt="{map_title}"><span>{"Ouvrir la carte en grand" if fr else "Open the full-size map"}</span></a>
<p><a href="{GITHUB}/Geospatial_Portfolio">{"Voir le projet sur GitHub" if fr else "View the project on GitHub"}</a></p></section>
<section><h2>{"Autres projets géomatiques" if fr else "Other geomatics projects"}</h2>{links(project_links)}</section>'''
    elif section == "blog":
        notes = (
            (("controle", "Quoi vérifier avant de traiter un lot de données SIG ?",
              "Vérifiez les systèmes de coordonnées, les formats, les champs obligatoires et la validité des géométries. Testez le traitement sur un petit échantillon avant de le lancer sur l’ensemble des fichiers."),
             ("lecture", "Choisir l’échelle de lecture d’une carte",
              "Alignez le découpage de la carte sur les données et le public. Pour les résultats du baccalauréat, le découpage régional permet de comparer les régions représentées. Indiquez la source des données et ce que mesure précisément la légende."))
            if fr else
            (("controle", "What to check before processing a batch of GIS files",
              "Check coordinate systems, formats, required fields and geometry validity. Test the process on a small sample before running it across all files."),
             ("lecture", "Choosing the right scale for reading a map",
              "Match the map’s geographical units to the data and audience. The baccalaureate map uses regions so readers can compare them. State the data source and specify what the legend measures."))
        )
        content = heading(h2, "Notes pratiques sur les données SIG et la cartographie." if fr else "Practical notes on GIS data and mapping.")
        for key, title, text in notes:
            example = (f'<p><a href="{maps}#baccalaureat">{"Voir la carte" if fr else "View the map"}</a></p>'
                       if key == "lecture" else "")
            content += f'<article class="note" id="{key}"><h2>{title}</h2><p>{text}</p>{example}</article>'
    elif section == "training":
        content = heading(h2, ("Parcours en autonomie à partir de tutoriels et de modules publiés par les éditeurs."
                              if fr else "Self-paced learning through tutorials and modules from the software publishers."))
        lessons = (
            ("Manuel de formation QGIS" if fr else "QGIS Training Manual", "https://docs.qgis.org/latest/en/docs/training_manual/"),
            ("Tutoriel Python" if fr else "Python tutorial", DOCS[3][1]),
            ("Modules Microsoft Learn pour Power Platform" if fr else "Microsoft Learn modules for Power Platform", DOCS[4][1]),
        )
        content += links(lessons)
    elif section == "resources":
        repos = (
            ("Supports SQL spatial" if fr else "Spatial SQL materials", f"{GITHUB}/SQL-Course"),
            ("Exemples Google Earth Engine" if fr else "Google Earth Engine examples", f"{GITHUB}/GEE-Training"),
        )
        content = heading(h2)
        content += f'<section id="code"><h2>{"Code et supports publics" if fr else "Public code and materials"}</h2>{links(repos)}</section>'
        content += f'<section id="documentation"><h2>{"Documentation des outils" if fr else "Tool documentation"}</h2>{links(DOCS)}</section>'
    else:
        text = ("Pour discuter d’une mission, indiquez le résultat attendu, les données disponibles et votre échéance."
                if fr else "To discuss an assignment, share the expected outcome, available data and deadline.")
        content = heading(h2, text) + links((
            ("Me retrouver sur X" if fr else "Find me on X", "https://x.com/bkeita_"),
            ("Voir mon profil GitHub" if fr else "View my GitHub profile", GITHUB),
        ))

    submenus = {
        "maps": [("atlas-scolaire", atlas_title), ("baccalaureat", map_title)],
        "services": [(key, name) for key, name, *_ in offers],
        "resources": [
            ("code", "Code et supports publics" if fr else "Public code and materials"),
            ("documentation", "Documentation des outils" if fr else "Tool documentation"),
        ],
    }
    nav = []
    for key, _, _, label_fr, label_en in SECTIONS:
        label = label_fr if fr else label_en
        url = link_to(key, lang, page)
        active = ' aria-current="page"' if key == section else ''
        main_link = f'<a href="{url}"{active}>{label}</a>'
        if key in submenus:
            description = f"Sous-menu {label}" if fr else f"{label} submenu"
            children = links([(name, f"{url}#{fragment}") for fragment, name in submenus[key]])
            main_link = (
                f'<div class="nav-group">{main_link}<details>'
                f'<summary aria-label="{description}"><span aria-hidden="true"></span></summary>'
                f'{children}</details></div>'
            )
        nav.append(main_link)
    other_lang = "en" if fr else "fr"
    other_url = link_to(section, other_lang, page)
    nav.append(f'<a class="language" href="{other_url}" lang="{other_lang}" hreflang="{other_lang}">{"English" if fr else "Français"}</a>')
    descriptions = {
        "home": ("Conseil en géomatique, programmation Python et automatisation pour vos données et vos projets cartographiques.",
                 "GIS consulting, Python programming and automation for data and mapping projects."),
        "about": (profile, profile),
        "contact": ("Échanger sur une mission de géomatique, de programmation ou d’automatisation.",
                    "Discuss a GIS, programming or automation assignment."),
        "blog": ("Notes pratiques sur les contrôles de données SIG et la lecture des cartes.",
                 "Practical notes on GIS data checks and map reading."),
        "training": ("Tutoriels et parcours en autonomie pour QGIS, Python et Microsoft Power Platform.",
                     "Self-paced tutorials for QGIS, Python and Microsoft Power Platform."),
        "maps": (map_description, map_description),
        "services": ("Prestations de traitement de données, de cartographie SIG et d’automatisation de processus.",
                     "Data processing, GIS mapping and workflow automation services."),
        "resources": ("Supports et documentations pour les outils SIG, Python et Power Platform.",
                      "Learning materials and documentation for GIS tools, Python and Power Platform."),
    }
    description = descriptions[section][0 if fr else 1]
    alternates = "\n  ".join(
        f'<link rel="alternate" hreflang="{locale}" href="{public_url(section, locale)}">'
        for locale in ("fr", "en")
    )
    page_title = h2 if section != "home" else title

    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description, quote=True)}">
  <title>{page_title} | GeoData Intelligence</title>
  <link rel="canonical" href="{public_url(section, lang)}">
  {alternates}
  <link rel="alternate" hreflang="x-default" href="{public_url(section, "fr")}">
  <link rel="stylesheet" href="{asset}styles.css">
  <script src="{asset}navigation.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">{"Aller au contenu" if fr else "Skip to content"}</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{link_to("home", lang, page)}">GeoData Intelligence</a>
      <nav aria-label="{"Navigation principale" if fr else "Main navigation"}">
        {chr(10).join(nav)}
      </nav>
    </div>
  </header>
  <main id="main" class="wrap" tabindex="-1">
    {content}
  </main>
</body>
</html>
'''


def outputs():
    entries = {}
    locations = []
    for lang in ("fr", "en"):
        for section, *_ in SECTIONS:
            entries[page_path(section, lang)] = render(section, lang)
            locations.append(f"  <url><loc>{public_url(section, lang)}</loc></url>")
    entries[Path("sitemap.xml")] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(locations) + "\n</urlset>\n"
    )
    return entries


def main(check=False):
    for path, content in outputs().items():
        output = ROOT / path
        if check:
            if not output.is_file() or output.read_text(encoding="utf-8") != content:
                raise SystemExit(f"{path}: run python geodata-intelligence/_build.py")
        else:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main(check="--check" in sys.argv)
