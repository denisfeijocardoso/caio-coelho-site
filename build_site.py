"""Generate the static academic website from the public bibliography and page content."""
from collections import defaultdict
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PUBLICATIONS = json.loads((ROOT / 'assets/publications.json').read_text(encoding='utf-8'))
ORCID = 'https://orcid.org/0000-0002-9695-5113'
LATTES = 'https://lattes.cnpq.br/4978912302419377'
ARCHIVE = 'https://web.archive.org/web/20260413023559/https://www.cptec.inpe.br/pesquisadores/caio.coelho/'
ARCHIVE_CV = 'https://web.archive.org/web/20250525091224/https://www.cptec.inpe.br/pesquisadores/caio.coelho/Caio_Coelho_cv.pdf'
FAPESP = 'https://bv.fapesp.br/pt/pesquisador/2836/caio-augusto-dos-santos-coelho/'
INPE = 'https://www.gov.br/inpe/pt-br/area-conhecimento/posgraduacao/met/docentes'
NAVIGATION = [('Home', 'index.html'), ('Research', 'research.html'), ('Publications', 'publications.html'), ('Teaching & talks', 'teaching.html'), ('CV', 'cv.html')]


def link(url, label, css=''):
    return f'<a class="{escape(css)}" href="{escape(url, quote=True)}">{escape(label)}</a>'


def header(active):
    current = ' aria-current="page"'
    nav = ''.join(f'<a href="{path}"{current if path == active else ""}>{escape(label)}</a>' for label, path in NAVIGATION)
    return f'''<header class="site-header">
      <div class="header-inner"><a class="wordmark" href="index.html" aria-label="Caio Coelho home"><span class="mark" aria-hidden="true">C<span>.</span></span><span>Caio Coelho<small>Climate scientist</small></span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu <span aria-hidden="true">☰</span></button>
      <nav id="site-nav" aria-label="Main navigation">{nav}<a class="contact-nav" href="mailto:caio.coelho@inpe.br">Contact <span aria-hidden="true">↗</span></a></nav></div>
    </header>'''


def sidebar():
    return f'''<aside class="profile" aria-label="Researcher profile">
      <img class="portrait" src="assets/caio-coelho.jpg" width="142" height="183" alt="Portrait of Dr. Caio Coelho">
      <h2>Dr. Caio A. S. Coelho</h2>
      <p class="role">Senior Research Scientist</p>
      <p class="affiliation">Centre for Weather Prediction and Climate Studies</p>
      <p class="institution">CPTEC / INPE<br>Brazil</p>
      <div class="profile-links">
        {link('mailto:caio.coelho@inpe.br', 'Email', 'profile-link')}
        {link(ORCID, 'ORCID', 'profile-link')}
        {link(LATTES, 'Currículo Lattes', 'profile-link')}
        {link(FAPESP, 'FAPESP profile', 'profile-link')}
      </div>
      <div class="profile-note"><span class="small-label">Institutional affiliation</span><a href="{INPE}">Graduate Program in Meteorology, INPE ↗</a></div>
    </aside>'''


def footer():
    return f'''<footer class="site-footer"><div><strong>Caio A. S. Coelho</strong><p>CPTEC / National Institute for Space Research · Brazil</p></div><div class="footer-right"><a href="mailto:caio.coelho@inpe.br">Contact</a><a href="sources.html">Sources & credits</a><p>Website demonstration · December 2026</p></div></footer>'''


def page(title, active, body, description):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{escape(description, quote=True)}"><meta name="theme-color" content="#143e49"><title>{escape(title)} | Caio Coelho</title><link rel="stylesheet" href="assets/style.css"><script src="assets/site.js" defer></script></head>
<body><a class="skip-link" href="#main">Skip to content</a>{header(active)}<div class="layout">{sidebar()}<main id="main">{body}</main></div>{footer()}</body></html>'''


def publication(item, compact=False):
    authors = item['authors']
    authors_text = ', '.join(authors[:5]) + (' et al.' if len(authors) > 5 else '')
    categories = {'article': 'Journal article', 'review': 'Review', 'book-chapter': 'Book chapter', 'book': 'Book', 'proceedings-article': 'Conference paper'}
    category = categories.get(item['type'], 'Publication')
    title = escape(item['title'])
    doi = escape(item['doi'], quote=True)
    venue = escape(item['venue'] or 'Publication')
    attributes = '' if compact else f' data-publication data-year="{item["year"]}" data-search="{escape(" ".join([item["title"], item["venue"], " ".join(authors), item["doi"]]), quote=True)}"'
    author_detail = '' if compact or len(authors) <= 5 else f'<details class="author-details"><summary>All authors</summary><p>{escape(", ".join(authors))}</p></details>'
    open_access = '<span class="oa">Open access</span>' if item.get('openAccess') else ''
    return f'''<article class="publication{' compact' if compact else ''}"{attributes}>
      <div class="publication-meta"><span>{item['year']}</span><span>{escape(category)}</span>{open_access}</div>
      <h3><a href="{doi}">{title}</a></h3>
      <p class="authors">{escape(authors_text)}</p>
      <p class="venue">{venue}</p>{author_detail}
      <a class="doi" href="{doi}" aria-label="DOI for {title}">DOI <span aria-hidden="true">↗</span></a>
    </article>'''


def section_heading(title, subtitle=''):
    return f'<header class="page-heading"><h1>{escape(title)}</h1>{f"<p>{escape(subtitle)}</p>" if subtitle else ""}</header>'


featured_dois = ['10.1175/bams-d-26-0012.1', '10.1002/met.70179', '10.1007/s00382-026-08091-6', '10.1002/qj.70035', '10.1093/acrefore/9780190228620.013.972']
featured = [next(item for item in PUBLICATIONS if item['doi'].lower().endswith(doi)) for doi in featured_dois]

home = f'''<section class="hero"><p class="eyebrow">CPTEC / INPE · CLIMATE SCIENCE</p><h1>Climate prediction<br>from weeks to seasons.</h1><p>Advancing probabilistic climate forecasts and their applications through research on predictability, forecast calibration and the climate of South America.</p><div class="hero-actions"><a class="button light" href="research.html">Explore research <span aria-hidden="true">→</span></a><a class="button outline" href="publications.html">Publications <span aria-hidden="true">↗</span></a></div></section>
<section class="section about"><div class="section-title"><h2>About</h2></div><p>I am a senior research scientist at the Centre for Weather Prediction and Climate Studies (CPTEC), part of Brazil's National Institute for Space Research (INPE), and a lecturer in the graduate program in Meteorology.</p><p>My research combines climate science and statistical methods to improve the reliability of subseasonal and seasonal predictions. I am particularly interested in South American rainfall, the El Niño–Southern Oscillation (ENSO), probabilistic forecasts, Bayesian statistics, and the verification of prediction systems.</p><p>I completed my undergraduate and master's studies at the University of São Paulo, followed by a PhD and postdoctoral research in Meteorology at the University of Reading, UK. Since joining CPTEC in 2006, my work has included international research collaborations and the development of operational climate prediction capabilities.</p><a class="text-link" href="cv.html">Academic background and CV →</a></section>
<section class="section"><div class="section-title"><h2>Research interests</h2><a class="text-link" href="research.html">All research →</a></div><div class="research-grid"><a class="research-card" href="research.html#prediction"><h3>Subseasonal &amp; seasonal prediction</h3><p>Predictability, numerical experiments and climate services for South America.</p></a><a class="research-card" href="research.html#verification"><h3>Calibration &amp; verification</h3><p>Probabilistic methods, multimodel ensembles and forecast quality.</p></a><a class="research-card" href="research.html#variability"><h3>Climate variability &amp; extremes</h3><p>ENSO, rainfall variability and climate impacts.</p></a></div></section>
<section class="section"><div class="section-title"><h2>Selected recent publications</h2><a class="text-link" href="publications.html">All publications →</a></div><div class="publication-list">{''.join(publication(item, compact=True) for item in featured)}</div></section>
<section class="section contact-panel"><h2>Get in touch</h2><p>For research collaboration and academic enquiries, contact me at CPTEC / INPE.</p><a class="text-link" href="mailto:caio.coelho@inpe.br">caio.coelho@inpe.br ↗</a></section>'''

research = section_heading('Research', 'Understanding climate predictability and turning forecasts into useful information.') + '''<section class="section research-detail" id="prediction"><h2>Subseasonal and seasonal climate prediction</h2><p>My work focuses on the ability of dynamical and statistical systems to predict climate variation on timescales of weeks to months, with particular interest in rainfall and temperature over South America. I investigate the role of multimodel ensembles and the use of retrospective simulations in improving operational predictions.</p><p>Climate prediction products have applications in water management, agriculture, energy and climate risk. Collaborative research connects modelling, evaluation and operational climate services.</p><a class="text-link" href="https://doi.org/10.1093/acrefore/9780190228620.013.972">Numerical seasonal predictions in South America ↗</a><br><a class="text-link" href="https://doi.org/10.1093/acrefore/9780190228620.013.973">Numerical subseasonal predictions in South America ↗</a></section>
<section class="section research-detail" id="verification"><h2>Forecast calibration, combination and verification</h2><p>Statistical calibration helps relate retrospective predictions to observations and quantify forecast uncertainty. My research investigates probabilistic methods, calibration and combination across prediction systems, and objective measures of forecast performance.</p><p>My doctoral research at the University of Reading investigated Bayesian approaches to assimilating and combining seasonal climate predictions. This work continues to inform research on probabilistic forecast products and evaluation.</p><a class="text-link" href="https://doi.org/10.1002/met.70179">Regional verification of calibrated multimodel forecasts ↗</a></section>
<section class="section research-detail" id="variability"><h2>Climate variability and extremes</h2><p>I investigate statistical characteristics of climate variations, including the El Niño–Southern Oscillation and relationships between sea surface temperature and rainfall over South America. I am also interested in extreme climate events, their predictability and the representation of South American climate variability in models.</p><a class="text-link" href="https://doi.org/10.1007/s00382-026-08091-6">Leading modes of subseasonal South American rainfall variability ↗</a></section>
<section class="section"><h2>Research collaborations and projects</h2><p>The projects below were listed on my previous academic website and reflect international collaborations in climate modelling, prediction and climate services.</p><div class="project-grid">
<article><h3>EUROBRISA</h3><p>Research on improved seasonal climate forecasts for South America.</p><a href="https://bv.fapesp.br/en/auxilios/4123/an-integrated-seasonal-forecasting-system-for-south-america/">Related FAPESP project ↗</a></article>
<article><h3>DEMETER &amp; ENSEMBLES</h3><p>European research projects associated with my doctoral and postdoctoral research on climate predictability and ensemble forecasts.</p><a href="https://www.ecmwf.int/">ECMWF ↗</a></article>
<article><h3>CLIMAX</h3><p>International collaboration linking climate research and applications in South America.</p><a href="https://doi.org/10.1016/j.cliser.2025.100570">Climate services research ↗</a></article>
<article><h3>CLARIS-LPB &amp; SPECS</h3><p>International research collaborations in climate variability and prediction.</p><a href="sources.html">Archived project references →</a></article>
<article><h3>S2S Prediction Project</h3><p>International activities on subseasonal-to-seasonal prediction and its evaluation.</p><a href="https://doi.org/10.1175/bams-d-24-0047.1">Project achievements ↗</a></article>
<article><h3>WMO climate prediction</h3><p>Contributions to international operational climate prediction and verification activities.</p><a href="https://community.wmo.int/events/workshop/fourth-wmo-international-workshop-operational-climate-prediction">WMO workshop ↗</a></article></div></section>
<section class="section"><h2>Climate prediction resources</h2><p>A selection of institutional resources for seasonal climate prediction over South America.</p><div class="resource-links"><a href="https://www.cptec.inpe.br/">CPTEC / INPE ↗</a><a href="https://www.ecmwf.int/">ECMWF ↗</a><a href="https://www.funceme.br/">FUNCEME ↗</a><a href="https://portal.inmet.gov.br/">INMET ↗</a><a href="https://iri.columbia.edu/">IRI ↗</a><a href="https://wmo.int/">WMO ↗</a></div></section>'''

by_year = defaultdict(list)
for item in PUBLICATIONS:
    by_year[item['year']].append(item)
options = ''.join(f'<option value="{year}">{year}</option>' for year in sorted(by_year, reverse=True))
year_sections = ''.join(f'<section class="year-section" data-year-group><h2>{year}</h2><div class="publication-list">{"".join(publication(item) for item in items)}</div></section>' for year, items in sorted(by_year.items(), reverse=True))
publications = section_heading('Publications', 'Research articles and academic contributions, organized by publication year.') + f'''<section class="publication-intro"><p>The bibliography is compiled from public academic metadata. See <a href="{ORCID}">ORCID</a> and <a href="{LATTES}">Currículo Lattes</a> for additional publication records.</p><div class="filters" id="publication-filters"><label for="publication-search">Search publications<input id="publication-search" type="search" placeholder="Title, author, journal or DOI" autocomplete="off"></label><label for="publication-year">Year<select id="publication-year"><option value="all">All years</option>{options}</select></label><button class="reset-button" id="clear-filters" type="button">Clear filters</button></div><p class="result-count" id="result-count" role="status" aria-live="polite">{len(PUBLICATIONS)} publications</p><noscript><p>Search filters require JavaScript. All publications are listed below.</p></noscript></section><div id="publication-results">{year_sections}<p id="no-results" hidden>No publications match your search.</p></div>'''

teaching = section_heading('Teaching & talks', 'Academic teaching, training and scientific exchange.') + '''<section class="section"><h2>Teaching and supervision</h2><p>I teach and supervise graduate research in Meteorology at INPE, with topics spanning climate predictability, statistical climate analysis, subseasonal and seasonal forecasts, and objective verification.</p><a class="text-link" href="https://www.gov.br/inpe/pt-br/area-conhecimento/posgraduacao/met/docentes">INPE graduate program faculty ↗</a></section><section class="section"><h2>Selected talks and training</h2><div class="timeline"><article><time datetime="2026-11">Nov 2026</time><div><h3>Subseasonal Applications in Warning Systems</h3><p>Online recording of a presentation on subseasonal forecasts and the role of CPTEC, associated with the SAWS workshop.</p><a class="text-link" href="https://www.youtube.com/watch?v=jYBAR9AA4-U">Watch presentation ↗</a></div></article><article><time datetime="2026-10-06">Oct 2026</time><div><h3>Verification of multi-model subseasonal predictions</h3><p>Training on teleconnection patterns and subseasonal-to-seasonal predictability, UNIFEI.</p><a class="text-link" href="https://meteorologia.unifei.edu.br/trainings/teleconnection_patterns_and_s2s_predictability_2026">Training programme ↗</a></div></article><article><time datetime="2026-06-29">Jun 2026</time><div><h3>Fourth WMO International Workshop on Operational Climate Prediction</h3><p>Verification of calibrated multimodel subseasonal precipitation predictions across spatial scales.</p><a class="text-link" href="https://community.wmo.int/events/workshop/fourth-wmo-international-workshop-operational-climate-prediction">Workshop programme ↗</a></div></article><article><time datetime="2023-10-10">Oct 2023</time><div><h3>Subseasonal prediction in Brazil</h3><p>Research, model development and operational implementation. Scientific seminar at CPTEC / INPE.</p><a class="text-link" href="https://www.gov.br/inpe/pt-br/eventos/seminario-da-cgct-de-divulgacao-cientifica-e-tecnologica/2023">INPE seminar information ↗</a></div></article><article><time datetime="2023-06">Jun 2023</time><div><h3>Seasonal prediction calibration training</h3><p>Training for the Southern South America Drought Information System (SISSA), including statistical calibration and multimodel forecast combination.</p><a class="text-link" href="https://euclidesonline.org/uploads/documento/archivo/3491/S4_2023_actividad_5.3_Curso_de_capacitaci%C3%B3n_calibraci%C3%B3n_predicci%C3%B3n_estacional.pdf">Course programme (PDF) ↗</a></div></article></div></section>'''

cv = section_heading('Curriculum vitae', 'Academic background, research appointments and professional profiles.') + f'''<div class="cv-actions"><a class="button primary" href="{LATTES}">Currículo Lattes ↗</a><a class="button secondary" href="{ARCHIVE_CV}">Archived CV (PDF) ↗</a><a class="button secondary" href="{ORCID}">ORCID ↗</a></div><section class="section"><h2>Academic appointments</h2><div class="timeline"><article><time>2006–present</time><div><h3>Senior Research Scientist</h3><p>Centre for Weather Prediction and Climate Studies (CPTEC), National Institute for Space Research (INPE), Brazil.</p><p>Graduate teaching and research in Meteorology.</p></div></article><article><time>2005–2006</time><div><h3>Postdoctoral Research Fellow</h3><p>Department of Meteorology, University of Reading, United Kingdom.</p></div></article></div></section><section class="section"><h2>Education</h2><div class="timeline"><article><time>2001–2005</time><div><h3>PhD in Meteorology</h3><p>University of Reading, United Kingdom. Doctoral research: <em>Forecast Calibration and Combination: Bayesian Assimilation of Seasonal Climate Predictions.</em></p><p>Supervisors: David B. Stephenson and Francisco J. Doblas-Reyes.</p><a href="https://web.archive.org/web/20250525091231/https://www.cptec.inpe.br/pesquisadores/caio.coelho/thesis.html">Archived thesis information ↗</a></div></article><article><time>1999–2001</time><div><h3>MSc in Meteorology</h3><p>University of São Paulo (USP), Brazil. Research on relationships between South American rainfall anomalies and Pacific and Atlantic sea surface temperature during ENSO events.</p></div></article><article><time>1996–1998</time><div><h3>BSc in Meteorology</h3><p>University of São Paulo (USP), Brazil.</p></div></article></div></section><section class="section"><h2>Professional activities</h2><p>Research contributions include climate prediction and forecast verification initiatives within the World Meteorological Organization, collaborations in South American climate services and academic editorial activities in meteorology and climatology.</p><p>See the public <a href="{FAPESP}">FAPESP researcher profile</a> for additional professional information.</p></section>'''

sources = section_heading('Sources & credits', 'Documentation for this academic website demonstration.') + f'''<section class="section"><h2>Biographical information</h2><ul class="source-list"><li><a href="{ARCHIVE}">Original CPTEC personal website — archived 13 April 2026</a>. Research interests, previous projects and professional information.</li><li><a href="https://web.archive.org/web/20250525091209/https://www.cptec.inpe.br/pesquisadores/caio.coelho/greeting.html">Archived personal introduction — 25 May 2025</a>.</li><li><a href="{LATTES}">Currículo Lattes</a>, as identified on the <a href="{INPE}">INPE faculty page</a>.</li><li><a href="{FAPESP}">FAPESP Virtual Library researcher profile</a>.</li><li><a href="https://web.archive.org/web/20250525091231/https://www.cptec.inpe.br/pesquisadores/caio.coelho/thesis.html">Archived doctoral thesis information</a>.</li><li>Portrait from the original academic website, archived <a href="https://web.archive.org/web/20250826072024/https://www.cptec.inpe.br/pesquisadores/caio.coelho/picture.jpg">26 August 2025</a>. Photograph reproduced for this demonstration.</li></ul></section><section class="section"><h2>Bibliography</h2><p>Publication records were collected on 18 December 2026 from the ORCID-linked <a href="https://openalex.org/">OpenAlex</a> author index and supplemented with <a href="https://www.crossref.org/">Crossref</a> DOI metadata for the two 2025 Oxford encyclopedia chapters. Records without DOIs, duplicate records and conference abstracts were excluded. Titles, author names and journals use bibliographic metadata; each publication links to its DOI. The list is a working bibliography and can be checked against <a href="{ORCID}">ORCID</a> and Lattes before formal publication.</p></section><section class="section"><h2>About this demonstration</h2><p>This is a proposed redesign for review. The text is a new synthesis of public academic information, and the original institutional and scholarly sources remain linked. The website can be transferred to the researcher's own GitHub Pages repository after approval.</p></section>'''

pages = {
    'index.html': ('Home', home, 'Academic website of Dr. Caio Coelho, climate researcher at CPTEC/INPE, focusing on subseasonal and seasonal climate prediction.'),
    'research.html': ('Research', research, 'Research interests in climate prediction, forecast calibration, verification and South American climate variability.'),
    'publications.html': ('Publications', publications, 'Searchable bibliography of Caio Coelho including recent journal articles and book chapters.'),
    'teaching.html': ('Teaching & talks', teaching, 'Academic teaching, talks and training in meteorology and climate prediction.'),
    'cv.html': ('CV', cv, 'Academic qualifications, appointments and links to the Lattes curriculum and ORCID.'),
    'sources.html': ('Sources & credits', sources, 'Public academic sources and bibliography methodology for the website demonstration.'),
}
for filename, (title, body, description) in pages.items():
    (ROOT / filename).write_text(page(title, filename, body, description), encoding='utf-8')
print(f'Generated {len(pages)} HTML pages with {len(PUBLICATIONS)} publication records.')
