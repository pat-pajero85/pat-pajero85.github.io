"""Génère le site statique (index.html + projets/*.html) à partir de contenu.py."""
from html import escape as e
from pathlib import Path

from contenu import A_PROPOS, COMPETENCES, CV, GITHUB, LINKEDIN, PROJETS, SOFT_SKILLS

RACINE = Path(__file__).resolve().parent.parent
TITRES = {p["slug"]: p["titre"] for p in PROJETS}

POLICE = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
          '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
          '<link href="https://fonts.googleapis.com/css2?family=Public+Sans:ital,wght@0,400;0,600;0,800;1,400'
          '&display=swap" rel="stylesheet">')


def page(titre: str, description: str, corps: str, prefixe: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="https://pat-pajero85.github.io/assets/img/valeur-verte.jpg">
{POLICE}
<link rel="stylesheet" href="{prefixe}assets/style.css">
<link rel="icon" href="{prefixe}assets/favicon.svg" type="image/svg+xml">
</head>
<body>
<a class="evitement" href="#contenu">Aller au contenu</a>
<header class="barre">
  <a class="marque" href="{prefixe}index.html">Patrick Mwania</a>
  <nav aria-label="Navigation principale">
    <a href="{prefixe}index.html#projets">Projets</a>
    <a href="{prefixe}index.html#competences">Compétences</a>
    <a href="{prefixe}index.html#contact">Contact</a>
    <a class="cv" href="{prefixe}{CV}" download>CV (PDF)</a>
  </nav>
</header>
<main id="contenu">
{corps}
</main>
{contact(prefixe)}
<script>
document.querySelectorAll('[data-u]').forEach(function (a) {{
  var m = a.dataset.u + '@' + a.dataset.d;
  a.href = 'mailto:' + m; a.textContent = m;
}});
</script>
</body>
</html>
"""


def contact(prefixe: str) -> str:
    return f"""<footer class="contact" id="contact">
  <div class="contact-interieur">
    <h2>Discutons de votre prochain projet data</h2>
    <p>Disponible immédiatement, en Pays de la Loire ou en télétravail.</p>
    <ul class="liens-contact">
      <li><span>E-mail</span><a data-u="mwania14" data-d="gmail.com" href="#contact">mwania14 [at] gmail.com</a></li>
      <li><span>LinkedIn</span><a href="{LINKEDIN}">patrick-mwania-data-analyst</a></li>
      <li><span>GitHub</span><a href="{GITHUB}">pat-pajero85</a></li>
      <li><span>CV</span><a href="{prefixe}{CV}" download>Télécharger le CV (PDF)</a></li>
    </ul>
  </div>
</footer>"""


def puces(items) -> str:
    return "".join(f"<li>{e(i)}</li>" for i in items)


def accueil() -> str:
    lignes = []
    for p in PROJETS:
        lignes.append(f"""<li class="projet">
  <a class="projet-lien" href="projets/{p['slug']}.html">
    <div class="projet-texte">
      <h3>{e(p['titre'])}</h3>
      <p class="question">{e(p['question'])}</p>
      <p class="reponse">{e(p['reponse'])}</p>
      <p class="outils">{e(', '.join(p['stack']))}{' · démo en ligne' if p['demo'] else ''}</p>
    </div>
    <img src="assets/img/{p['image']}.jpg" alt="Aperçu du projet {e(p['titre'])}" loading="lazy" width="560" height="315">
  </a>
</li>""")
    comp = []
    for nom, detail, projets in COMPETENCES:
        liens = ", ".join(f'<a href="projets/{s}.html">{e(TITRES[s])}</a>' for s in projets)
        comp.append(f"<tr><th scope=\"row\">{e(nom)}<span>{e(detail)}</span></th><td>{liens}</td></tr>")
    soft = "".join(f"<li><strong>{e(n)}.</strong> {e(d)}</li>" for n, d in SOFT_SKILLS)
    apropos = "".join(f"<p>{e(t)}</p>" for t in A_PROPOS)
    corps = f"""<section class="intro">
  <img class="photo" src="assets/photo.jpg" alt="Patrick Mwania Mazembe" width="200" height="200">
  <div>
    <h1>Patrick Mwania Mazembe</h1>
    <p class="titre-pro">Data analyst junior · données publiques et territoriales</p>
    <div class="apropos">{apropos}</div>
    <p class="actions"><a class="bouton" href="#projets">Voir les projets</a><a class="bouton secondaire" href="{CV}" download>Télécharger le CV</a></p>
  </div>
</section>

<section class="bloc" id="projets">
  <h2>Projets</h2>
  <p class="chapo">Chaque projet part d'une question concrète et y répond avec des données officielles.</p>
  <ol class="projets">{''.join(lignes)}</ol>
</section>

<section class="bloc" id="competences">
  <h2>Compétences</h2>
  <p class="chapo">Chaque compétence renvoie aux projets où je l'ai mise en œuvre.</p>
  <table class="competences">
    <thead><tr><th scope="col">Compétence</th><th scope="col">Mise en pratique</th></tr></thead>
    <tbody>{''.join(comp)}</tbody>
  </table>
  <h3 class="sous-titre">Savoir-être</h3>
  <ul class="soft">{soft}</ul>
  <p class="langues">Français (langue maternelle), anglais (B2), swahili (C2).</p>
</section>"""
    return page("Patrick Mwania Mazembe, data analyst",
                "Portfolio de Patrick Mwania Mazembe, data analyst junior : SQL, Python, Power BI, données publiques des Pays de la Loire.",
                corps)


def projet(p: dict, i: int) -> str:
    figures = "".join(
        f'<figure><img src="../assets/img/{img}.jpg" alt="{e(leg)}" loading="lazy"><figcaption>{e(leg)}</figcaption></figure>'
        for img, leg in p["illustrations"])
    suivant = PROJETS[(i + 1) % len(PROJETS)]
    demo = f'<a class="bouton" href="{p["demo"]}">Essayer la démo en ligne</a>' if p["demo"] else ""
    corps = f"""<article class="fiche">
  <p class="fil"><a href="../index.html#projets">Projets</a></p>
  <h1>{e(p['titre'])}</h1>
  <p class="question grande">{e(p['question'])}</p>
  <p class="reponse grande">{e(p['reponse'])}</p>
  <p class="outils">{e(', '.join(p['stack']))}</p>
  <p class="actions">{demo}<a class="bouton{' secondaire' if p['demo'] else ''}" href="{p['repo']}">Voir le code sur GitHub</a></p>

  <div class="sections">
    <section><h2>Contexte</h2><p>{e(p['contexte'])}</p></section>
    <section><h2>Données</h2><p>{e(p['donnees'])}</p></section>
    <section><h2>Démarche</h2><ol class="etapes">{puces(p['methode'])}</ol></section>
    <section><h2>Résultats</h2><ul class="resultats">{puces(p['resultats'])}</ul></section>
    <section><h2>Ce que j'en retiens</h2><p>{e(p['conclusion'])}</p></section>
  </div>
  <div class="galerie">{figures}</div>
  <p class="suivant">Projet suivant : <a href="{suivant['slug']}.html">{e(suivant['titre'])}</a></p>
</article>"""
    return page(f"{p['titre']} | Patrick Mwania Mazembe", p["question"], corps, prefixe="../")


if __name__ == "__main__":
    (RACINE / "index.html").write_text(accueil(), encoding="utf-8")
    (RACINE / "projets").mkdir(exist_ok=True)
    for i, p in enumerate(PROJETS):
        (RACINE / "projets" / f"{p['slug']}.html").write_text(projet(p, i), encoding="utf-8")
    print("ok")
