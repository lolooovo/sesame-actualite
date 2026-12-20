# sesame-actualite

Dossier de préparation pour l'épreuve **« Enjeux contemporains » du Concours SESAME**.

## Contenu

- `Actualite_SESAME_juin-decembre_2026.pdf` — **le document prêt à imprimer** (format A4).
- `Actualite_SESAME_juin-decembre_2026.md` — la source texte du document (facile à modifier).
- `make_pdf.py` — le script qui régénère le PDF à partir du Markdown.

Le dossier couvre l'actualité du **1er juin au 20 décembre 2026** : politique française, international, économie, tech/IA, Nobels 2026, environnement, sport, culture/people, sujets secondaires, page « personnalités » avec liens vers les portraits, chiffres-clés et un entraînement express de 8 QCM.

Sources : dépêches AFP datées et Wikipédia. Document établi le 20/12/2026.

## Imprimer

Ouvrir le PDF et l'imprimer en A4 (impression recto possible pour économiser du papier).

## Régénérer le PDF après modification du Markdown

```bash
pip install fpdf2
python3 make_pdf.py
```

## Mise à jour

Avant les épreuves écrites du **7 avril 2027**, refaire une passe sur l'actualité de janvier à avril 2027 et mettre à jour le Markdown, puis régénérer le PDF.

## Documents de révision par épreuve

Analyse des annales SESAME 2024, 2025 et 2026, avec fiches de notions, méthodes, pièges et exercices originaux corrigés :

- `revisions/Competences_digitales.pdf` — 20 QCM / 20 min, 5 domaines DIGCOMP (PIX).
- `revisions/Mathematiques.pdf` — 20 exercices / 40 min : pourcentages, probabilités, géométrie, fonctions.
- `revisions/Francais.pdf` — 40 questions / 30 min : culture littéraire, grammaire, conjugaison, vocab.
- `revisions/Anglais.pdf` — 40 questions / 30 min, niveau B1-B2 : compréhension, grammaire, faux-amis, dates/chiffres.
- `revisions/Autres_langues.pdf` — 40 questions / 30 min : les 10 langues proposées et leurs difficultés.
- `revisions/Analyse_documentaire.pdf` — 20 questions / 2 h : repérage (6 pts), analyse (6 pts), synthèse (8 pts), avec mini-dossier d'entraînement.

Chaque PDF a sa source `.md` dans le même dossier. Pour régénérer un PDF :

```bash
python3 make_pdf.py revisions/Francais.md revisions/Francais.pdf
```
