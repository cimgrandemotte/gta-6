# Addendum S32 — 20 novembre 2026, deuxième jour

Corpus : **683 → 711 faits**, **386 → 402 sources**. Sept sections publiées sur quatre pages,
10 illustrations JPG, 0 audio. Date système : 2026-11-20 UTC.

---

## 1. Le fait central : toujours aucune note de version

Au 20 novembre 2026, la liste des articles de support de GTA VI ne contient **aucun billet de
notes de mise à jour**, et le Newswire n'a publié aucun billet de correctif. Ce qui circule
reste un ensemble de versions, de tailles et de calendriers, plus une liste de sept corrections
publiée avec la version 01.002.002 (PS5) / 1.0.2.2 (Xbox) : plantages, météo figée, sauvegarde
automatique, appels téléphoniques, niveau de recherche impossible à perdre, barre de soulevé de
terre, sacs non remis par les partenaires.

Les tailles annoncées pour ce correctif (environ 604 Mo sur PS5, 1,6 Go sur Xbox) viennent de
relevés de joueurs et de dataminers, pas de Rockstar : le site les donne comme tels.

## 2. Codes d'erreur PS5 : deux causes, deux réponses

| Code | Symptôme | Ce qui a marché | Ce qui n'a pas marché |
|---|---|---|---|
| CE-108255-1 | retour à l'écran d'accueil, souvent au même endroit (ouverture, mission Pipework) | rien de confirmé — mettre à jour jeu et système, sauvegarder souvent | cache, base de données, réinstallation, licences, **réinitialisation usine** |
| CE-107891-6 | « impossible de démarrer le jeu ou l'application » | supprimer l'installation et retélécharger depuis la bibliothèque | restaurer les licences |

Règle éditoriale appliquée : aucun code n'est présenté comme corrigé. Les notes publiées ne
nomment aucun code et ne parlent pas de cadence.

## 3. Les sept receleurs

Cinq achètent les marchandises volées, deux n'achètent que des véhicules. Les tarifs sont des
**paliers nommés par le jeu** (« très bas » à « élevé »), lisibles sur l'icône de chaque
receleur. Tyrone (La Perle) paie le mieux les stupéfiants, Yasmani (Little Cuba) les bijoux et
les billets marqués. Avant le chapitre 3, tous paient très mal les billets marqués : les stocker.

## 4. La facture d'une mort

Perdu : tout le liquide porté (plafond 20 000 $ par personnage), une petite part du compte
courant, les armes ramassées, les sacs portés. Survivant : compte BuckMe, épargne familiale
(plafond 2 000 000 $, jamais retirable), armes achetées et coffre d'un véhicule possédé.
Se rendre ne réduit pas la perte.

## 5. Logistique du butin

Deux sacs par personnage (le second occupe une main), deux de plus chez le partenaire,
2 à 6 sacs dans une berline, 8 et plus dans un fourgon, aucun sur une moto. Un véhicule garé
dans un garage possédé est sûr ; en fourrière, non.

## 6. Méthodes du 20 novembre

Se changer plutôt que fuir ; ranger l'arme longue (elle revient au coffre) ; détruire les images
de vidéosurveillance ; activer les mini-jeux simplifiés ; réparer et non modifier au chapitre 1 ;
ne pas tenter banques et prêteurs avant le chapitre 3 (cartouches de colorant, brouilleur
seulement au chapitre 3). Le changeur de personnage reste le meilleur retour accéléré.

## 7. Sections publiées

| Page | Ancre | Contenu | Faits |
|---|---|---|---|
| News | `#etat-j3` | état au 20/11, tableau publié / non publié | REL-40, REL-44, REL-45 |
| News | `#codes-erreur` | deux codes PS5, ce qui marche et ce qui ne marche pas | REL-43, REL-46, REL-47 |
| Économie | `#receleurs-j3` | sept receleurs et spécialisations | ECO-41 → 44 |
| Économie | `#cout-de-la-mort` | facture d'une mort, épargne familiale, boucles du chapitre 2 | ECO-45 → 48 |
| Tips | `#butin-et-partenaires` | capacité des sacs et des coffres, partenaire | TIP-67 → 69, 71 |
| Tips | `#methodes-du-20` | six méthodes publiées le 20/11 | TIP-70, 72 → 74 |
| Police | `#identifier-j3` | sept identifiants, sept gestes | POL-43 → 45, REV-32 |

## 8. Médias

10 JPG `jour3/` : barre de mise à jour, bouton de console en mode sans échec, carnet d'épargne,
sac de butin dans un coffre, arrière-boutique de receleur, changement de tenue en parking,
garage de Moses, fourgon à huit sacs, établi du brouilleur, sauvegarde manuelle au motel.
Toutes en 1920×1080 q86 progressif, badge **ILLUSTRATION IA**.

**Inventaire : 568 JPG, 548 emplacements dans les pages, 0 fichier inutilisé, 0 réutilisation.**

## 9. Correctifs d'outillage

- `tools/repack.py` remplace le script jetable : construction en deux temps dans
  `out/.publish_new`, refus d'écrire un paquet de moins de 400 fichiers, manifeste régénéré,
  `CREDITS.md` exclu du paquet.
- `assets/js/components.js` : deux entrées de recherche de démonstration qui pointaient vers des
  fichiers de travail (`research_data.json`, `workflow_master.yaml`) sont supprimées.
- `assets/js/main.js` : valeurs de repli des métriques alignées (711 / 402 / 21).
- `research_data.json` est désormais publié : les compteurs de la page d'accueil se mettent à
  jour à partir du corpus, avec repli statique si le fichier est absent.

## 10. Contrôles du 20/11/2026 (après S32)

```
python3 tools/check_s2.py            ✓ CP2
python3 tools/check_s3.py            ✓ CP3 — 711 faits / 402 sources
python3 tools/check_s4.py            ✓ CP4 — 29 pages, 365 JPG contrôlés
python3 tools/audit_s6.py            ✓ 33 pages, 0 erreur / 0 avertissement
node tools/check_links.js            ✓ 0 référence interne cassée
python3 tools/check_images_unique.py ✓ 548 / 548
python3 /tmp/nesting.py              ✓ 33 pages, 0 erreur
python3 tools/build_s6.py            ✓ 8/8 modules
python3 tools/repack.py              ✓ 663 fichiers, 133 Mo, manifeste régénéré
```
