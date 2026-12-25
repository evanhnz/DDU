# Référentiel UX/UI — index

*Recherche web du 17/10/2026. Référentiel en 14 fichiers. Les règles sont des énoncés à tester sur le produit, pas des citations.*

## 1. Ce que contient le référentiel

- **866 règles et conventions**, une par ligne, chacune avec sa source (lien, organisme ou auteur, date affichée, statut de lecture), son consensus ou son débat, son chiffre éventuel et un critère d'audit. Elles couvrent les 19 thèmes demandés (T01 à T19) et neuf thèmes ajoutés (T20 à T28).
- **728 sources distinctes** (fichier 99), dont 700 lues, 4 connues par un extrait de recherche et 24 non lues (payantes, illisibles ou refusées).
- **Le catalogue des règles implicites** (thème 19, fichier 08) : 116 conventions, avec portée, origine, risque et source, ou « observée » quand aucune source ne la décrit.
- **Un tableau lisible par machine** (`referentiel-ux-regles.csv`), pour filtrer les règles par thème ou par ID.

### Statuts de lecture (en fin de cellule « Source »)

| Statut | Sens |
|---|---|
| **[lu]** | La page a été ouverte et la règle ou la valeur y figure. Les pages Apple HIG ont été lues en Markdown brut (adresse + `.md`). Les autres ont été lues par un outil qui en renvoie un résumé : les chiffres critiques ont été demandés avec leur phrase exacte, mais pas relus sur la page brute (sauf ceux de la section 5). |
| **[extrait]** | Valeur connue seulement par un extrait de résultat de recherche. |
| **[non lue]** | Page trouvée mais illisible, payante ou refusée. Elle n'étaye aucune règle sans le dire. |
| **observée** (catalogue) | Convention que personne ne décrit dans une source lue. Elle est notée comme observée, sans source inventée. |

**Les unités ne sont jamais converties.** Pixels CSS (WCAG), points (Apple), dp (Android) sont des unités différentes. Aucune source lue ne donne d'équivalence : l'audit mesure en pixels CSS et le dit.

## 2. Où trouver quoi

| Fichier | Thème | Règles |
|---|---|---|
| `referentiel-ux-01-principes-plateformes-evaluation.md` | **T01** Principes généraux | 27 |
| `referentiel-ux-01-principes-plateformes-evaluation.md` | **T02** Conventions des plateformes (Apple iOS / iPadOS · Android Material 3) | 30 |
| `referentiel-ux-01-principes-plateformes-evaluation.md` | **T18** Méthodes d'évaluation | 18 |
| `referentiel-ux-02-pwa-navigation-ordinateur.md` | **T03** Applications web installables (PWA) sur iOS/iPadOS et Android en 2026 | 35 |
| `referentiel-ux-02-pwa-navigation-ordinateur.md` | **T04** Navigation | 25 |
| `referentiel-ux-02-pwa-navigation-ordinateur.md` | **T17** Ordinateur | 18 |
| `referentiel-ux-03-tactile-saisie-lisibilite.md` | **T05** Ergonomie mobile et tactile | 30 |
| `referentiel-ux-03-tactile-saisie-lisibilite.md` | **T06** Saisie et formulaires | 30 |
| `referentiel-ux-03-tactile-saisie-lisibilite.md` | **T07** Lisibilité et mise en page | 24 |
| `referentiel-ux-04-couleur-retour-vitesse.md` | **T08** Couleur et thèmes | 30 |
| `referentiel-ux-04-couleur-retour-vitesse.md` | **T09** Retour, états et vitesse perçue | 30 |
| `referentiel-ux-05-accessibilite.md` | **T11** Accessibilité | 84 |
| `referentiel-ux-06-notifications-reglages-guidage-habitude.md` | **T10** Notifications | 25 |
| `referentiel-ux-06-notifications-reglages-guidage-habitude.md` | **T12** Paramètres et préférences | 18 |
| `referentiel-ux-06-notifications-reglages-guidage-habitude.md` | **T13** Prise en main et guidage | 18 |
| `referentiel-ux-06-notifications-reglages-guidage-habitude.md` | **T14** Habitude et usage quotidien | 22 |
| `referentiel-ux-07-donnees-sensibles-apprentissage.md` | **T15** Données sensibles et confiance | 40 |
| `referentiel-ux-07-donnees-sensibles-apprentissage.md` | **T16** Applications d'apprentissage | 34 |
| `referentiel-ux-08-regles-implicites.md` | **T19** Les règles implicites (lot 1 : navigation, gestes, icônes et symboles, comportements système) | 58 |
| `referentiel-ux-08-regles-implicites.md` | **T19** Les règles implicites : couleur et hiérarchie, boutons et dialogues, formulaires, retour et … | 58 |
| `referentiel-ux-09-hors-ligne-erreurs-authentification-mises-a-jour.md` | **T20** Hors-ligne, synchronisation et propriété des données (thème ajouté) | 24 |
| `referentiel-ux-09-hors-ligne-erreurs-authentification-mises-a-jour.md` | **T21** Erreurs, annulation et perte de données (thème ajouté) | 25 |
| `referentiel-ux-09-hors-ligne-erreurs-authentification-mises-a-jour.md` | **T22** Authentification et verrouillage (thème ajouté) | 24 |
| `referentiel-ux-09-hors-ligne-erreurs-authentification-mises-a-jour.md` | **T23** Mises à jour et versions d'une PWA (thème ajouté) | 24 |
| `referentiel-ux-10-langue-mouvement-icones-donnees-ecrans.md` | **T24** Langue française, microcopy et formats *(ajouté)* | 28 |
| `referentiel-ux-10-langue-mouvement-icones-donnees-ecrans.md` | **T25** Mouvement et animation *(ajouté)* | 22 |
| `referentiel-ux-10-langue-mouvement-icones-donnees-ecrans.md` | **T26** Iconographie *(ajouté)* | 20 |
| `referentiel-ux-10-langue-mouvement-icones-donnees-ecrans.md` | **T27** Visualisation de données et tableaux de bord *(ajouté)* | 22 |
| `referentiel-ux-10-langue-mouvement-icones-donnees-ecrans.md` | **T28** Écrans variés et appareils *(ajouté)* | 23 |
| `referentiel-ux-98-non-trouve-et-doutes.md` | Ce qui n'a pas pu être vérifié, par agent | — |
| `referentiel-ux-99-sources.md` | Liste complète des sources (adresse, date, statut) | 728 sources |
| `referentiel-ux-regles.csv` | Toutes les règles dans un tableau (ID, thème, texte, chiffre, source, débat, critère) | 866 lignes |

## 3. Désaccords entre sources, à trancher

| Sujet | Les positions | ID |
|---|---|---|
| Taille minimale des cibles | 24 px CSS (WCAG AA) ; 44 px CSS (WCAG AAA) ; 44 pt par défaut et 28 pt minimum (Apple) ; 48 dp (Android). Unités non converties. | T05-02, T11-40, T02-15, T02-16 |
| Ordre « Annuler » / validation | iOS et Android : Annuler à gauche, validation à droite ; Windows : l'inverse ; NN/g (2008) : suivre la plate-forme de ses utilisateurs. | I-110 à I-112 |
| Choix du thème dans l'application | Apple le déconseille ; Android et NN/g le recommandent. | T08-15, I-109 |
| Seuil de réponse | 400 ms (Doherty, via une source de synthèse) contre 0,1 s / 1 s / 10 s (NN/g). Mesures différentes, pas contradictoires. | T01-19 |
| Stockage Safari | Quota : environ 1 Go (web.dev 2024) contre 60 % ou 15 % du disque (WebKit 2023, MDN). Délai de 7 jours : présent dans le blog WebKit de 2020 et MDN 2026, absent du billet WebKit de 2023. Exemption des applications installées : « compteur propre » (blog 2020), à tester sur appareil sous iOS 26. | T03-22, T03-26, T15-02, T20 |
| Moment de la validation d'un champ | À la sortie du champ (Apple, NN/g, Baymard) ou à l'envoi (GOV.UK). | T06-15, I-122 |
| Marquage des champs | Astérisque (NN/g) contre « (facultatif) » sans astérisque (GOV.UK). | I-130 |
| Bouton « Valider » désactivé | Accepté grisé (NN/g) ; déconseillé (GOV.UK). | I-135 |
| Nombre de boutons proéminents | Un ou deux (Apple) ; un seul (GOV.UK). | I-105 |
| Position de la recherche | En haut à droite (NN/g 2014) ; en bas si possible (HIG 2026). | catalogue (partie 08) |
| Icônes | Libellés toujours visibles (NN/g) ; symboles en barre d'outils (HIG). | T26, catalogue |
| Menu hamburger | À éviter (NN/g 2016) ; tiroir de navigation (Material). | T04-09, catalogue |
| Libellés d'onglets | Toujours (HIG) ; seulement l'onglet actif à partir de 4 (Material). | catalogue |
| Dates | Trois champs (GOV.UK) ; calendrier (NN/g). | T06 |
| `type="number"` | À éviter pour codes et montants (GOV.UK) ; réservé aux quantités (MDN). | T06-08, T06-09 |
| Liquid Glass | Recommandé par Apple ; critiqué par NN/g (10/10/2025) pour les zones tactiles réduites. | T02-02, T02-28 |
| Typographie française | Espace insécable avant « ; ! ? » (document du CNRS, 1995-1996) ; l'OQLF (Québec) dit le contraire. | T24 |
| Boutons : forme verbale | Infinitif (DSFR) ; impératif (Canada.ca). | T24 |
| Écriture inclusive | Les textes officiels se contredisent. | T24-26 |
| Icône « maskable » | Deux pages web.dev se contredisent. | T26-18 |
| Critères d'installation Chrome | Divergent entre Chrome (2023), web.dev (2024) et MDN (2026). | T03-06 |
| Badge d'icône sur iOS | web.dev (2024) dit non pris en charge ; WebKit et Apple le documentent depuis iOS 16.4 (retenu). | T03 |
| Biométrie dans l'application | Apple la déconseille ; les gestionnaires de mots de passe la proposent. | T15 |
| Écran avant la permission | Apple HIG interdit une sortie ; NN/g et la CNIL demandent de faciliter le refus. | T15, T10 |
| APCA | Non normatif ; le brouillon WCAG 3 du 10/09/2026 dit que l'algorithme de contraste « reste à déterminer ». | T08-29 |
| Pull-to-refresh : année | 2008 (Wikipédia, page Brichter), 2009 (blog Figma), application développée en 2007. | catalogue (I-46) |

## 4. Ce qui n'a pas été vérifié, et pourquoi

- **Material Design 3 (m3.material.io)** et Material 2 sont des coques JavaScript, illisibles. Les règles Material viennent de developer.android.com, des dépôts GitHub de documentation (sans date) et, pour les notifications, de Material 1 (historique). La spécification M3 elle-même est **non lue**.
- **Recherche web** : la limite de 200 appels à `WebSearch` par tour, partagée entre les onze agents, a été atteinte. Les agents ont poursuivi par lecture directe de pages officielles. Références de recherche non lues ou écartées : Karpicke et Roediger 2008, Rowland 2014, Kornell 2009, Little et coll. 2012, Roediger et Marsh 2005, Kang 2016, Bjork et Bjork 2011, l'article FSRS de Ye et coll. 2022. Une recherche sur le sélecteur natif `type="date"` d'iOS et d'Android n'a pas pu être faite (T06).
- **PubMed et PMC** : refus anti-robot, non contourné. Certaines références de recherche ne sont lues que par un blog (Butler et Roediger 2008) ou par la liste de références d'un autre article (Butterfield et Metcalfe 2001).
- **Normes payantes** : ISO 9241-11 et -110 (159 CHF), ISO 80000-1, ISO 8601 : seules les pages de catalogue sont lues.
- **Apple HIG « Navigation bars »** : introuvable en Markdown (contenu fusionné dans « Toolbars » le 09/06/2025, page lue).
- **Dates de 2026** affichées par W3C, MDN, Android et Apple : reprises telles qu'affichées, sans comparaison avec une archive.
- **Sans source officielle** : le comportement de `theme-color` d'une PWA iOS installée, la prise en charge de l'API Vibration sur iOS, le bouton ou geste Retour d'une PWA installée (WebAPK Android, mode autonome iOS), les rappels locaux planifiés fiables, le masquage de l'aperçu dans le sélecteur d'applications, la mise à jour du manifeste et des icônes sur iOS, les passkeys dans une web app installée sur iOS, l'extension PRF de WebAuthn par version d'iOS.
- **Déductions des agents, signalées dans les lignes** : « hors champ légal d'une application personnelle » (T11), « pas de serveur, pas de push » (T03-16), centre de notifications interne (T10-21), portée appareil ou compte des réglages (T12-13), exemption iOS 26 du plafond de 7 jours (T03).
- **Appui faible** : une seule règle (T15-29) ne repose que sur un titre de page OWASP vu en extrait ; onze conventions du catalogue sont « observées », sans source de conception lue : I-10 et I-11 (second appui sur l'onglet actif ; seule trace lue : la documentation d'un framework tiers), I-26 (croix en haut à droite sur le web), I-32 et I-33 (engrenage, cloche), I-41 (icône de partage d'Android), I-143, I-144, I-148, I-154 (ligne entière touchable, séparateurs de liste, tri du plus récent au plus ancien, double-clic), I-147 (heure sur 24 h en France ; seule une source québécoise lue).
- **Aucune source lue** sur l'évaluation par un seul utilisateur qui est aussi le concepteur : les adaptations de la partie 01 (T18) sont étiquetées « adaptation / raisonnement ».
- Le détail par partie est dans le fichier 98.

## 5. Contrôles effectués par le rédacteur

1. **Adresses** : chaque adresse citée dans les onze parties a été comparée, par un script, aux pages que l'agent qui la cite a réellement ouvertes. Sur 760 adresses distinctes citées, 757 ont été ouvertes par l'agent qui les cite (dont 17 pages Apple HIG citées sans le suffixe `.md` et lues dans leur version `.md`). Les 3 autres ne sont pas des sources de règle : ce sont des adresses que l'agent déclare lui-même refusées ou en échec (« non lue »).
2. **Chiffres clés relus sur la page officielle**, avec la phrase exacte et la date affichée : WebKit (blog du 24/03/2020, 7 jours et compteur propre des applications installées), NN/g (0,1 s, 1 s, 10 s), WCAG 2.5.5 (44 px, AAA, mise à jour 06/09/2026), WCAG 2.5.8 (24 px, mise à jour 11/05/2026), WCAG 2.2.6 (20 h, AAA), Android (48 dp, mise à jour 22/09/2026), Baymard (59 %, 20/07/2020), WebAIM Million (83,9 % et 95,9 %, 30/03/2026), MDN (best-effort, persistant, 7 jours, 05/01/2026), Laws of UX (400 ms, Doherty, 1982), Apple HIG Alerts (ordre des boutons, change log du 02/02/2024), Apple HIG Accessibility (44 pt et 28 pt, 09/06/2025), web.dev Web Vitals (LCP 2,5 s, INP 200 ms, CLS 0,1, 31/10/2024), WebKit (push web iOS 16.4, 16/02/2023), NN/g (10 heuristiques, révision 30/01/2024).
3. **Vérification indépendante sur échantillon** : 32 lignes tirées au hasard (trois par fichier de thèmes, quatre pour l'accessibilité et le catalogue), relues contre leurs pages sources par trois agents qui n'avaient pas participé à la rédaction. **22 confirmées** (dont 8 avec une nuance), **10 partiellement confirmées** (règle plus forte que la source, détail de chiffre ou source qui n'en couvre qu'une partie : I-18, I-19, T02-12, T11-79, T12-09, T16-18, T16-24, T23-10, T24-26, T27-22), **0 contredite, 0 sans appui, 0 illisible**. Les réserves et nuances sont ajoutées dans la colonne « Consensus ou débat » (« Risque » pour le catalogue) des 19 lignes concernées, en gras. Environ un tiers de l'échantillon appelle une réserve : il est raisonnable de penser que des lignes non échantillonnées ont le même défaut. **Lire les règles comme des énoncés à tester sur l'application, pas comme des citations mot pour mot.** Les agents de vérification ont, comme les premiers, lu les pages par un outil qui en renvoie un extrait ou un résumé.
4. **Une correction** : la ligne T03-22 disait que les applications installées sont « exemptées » du plafond de 7 jours. La page WebKit dit qu'elles ont **leur propre compteur de jours d'utilisation**. La ligne a été corrigée dans le fichier 02.
