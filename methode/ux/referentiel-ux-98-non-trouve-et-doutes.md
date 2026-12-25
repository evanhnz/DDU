# Référentiel UX/UI — partie 98 : non trouvé, non lu, doutes

*Reprise telle quelle, par agent, de la section « Non trouvé / non lu / doutes ». C'est la liste de ce qui n'a pas pu être vérifié, des contradictions entre sources et des adresses refusées. A=01, B=02, C=03, D=04, E=05, F=06, G=07, H1+H2=08, I1=09, I2=10.*


## Agent A — thèmes T01, T02, T18

**Pages refusées ou illisibles**
- **m3.material.io** (spécification Material 3 et blog, dont « What's new at Google I/O 2026 ») : JavaScript requis, **non lue**. Une page « Building with M3 Expressive » sur ce même site a été essayée (adresse déduite d'un lien) : même résultat. Conséquence : la spécification Material 3 (ordre des boutons des dialogues, règles du rail de navigation, titre centré ou non, taille minimale du FAB) n'est connue que par la documentation de développeur et par les fichiers GitHub, qui ne la remplacent pas.
- **HIG « Navigation bars »** : l'ouverture a échoué (erreur client) ; la page Toolbars dit avoir « incorporé » ses recommandations le 09/06/2025 (T02-05).
- **NN/g, page dédiée au temps sur tâche** (adresse devinée, jamais vue dans un résultat) : le proxy a refusé la requête (HTTP 429, limite de débit, consigne de ne pas réessayer). La mesure du temps sur tâche repose donc sur la seule page NN/g « Usability Metrics » (T18-11).
- **usability.gov, page SUS** (adresse recopiée de mémoire) : redirection vers une page générique ; **non lue**. Le texte original de Brooke (1996) et sa rétrospective dans le Journal of Usability Studies (essai d'ouverture : erreur) ne sont **pas lus** ; le SUS est décrit d'après MeasuringU, un praticien, pas d'après la source primaire.
- **Normes ISO 9241-11 et 9241-110** : payantes (159 CHF chacune), non lues en entier. Lu : catalogue ISO, sommaire et avant-propos (ANSI), définitions de la clause 3 (SIST). **Non lues** : définition de chacun des sept principes, annexe A (liste de vérification) de la 9241-110.
- **Livre de Norman** (« The Design of Everyday Things ») : non lu ; les contraintes (constraints) viennent d'un blog (UX Magazine, 18/12/2025). La page jnd.org « Affordances and Design » affiche la même date (17/11/2008) que « Signifiers, not affordances » : date possiblement de migration, à ne pas utiliser comme date de rédaction.
- Études d'origine citées par Laws of UX et non lues : Fitts 1954, Hick et Hyman 1952, Miller 1956, Cowan (« The Magical Mystery Four »), Doherty et Thadani 1982, Kahneman et al. 1993, Sweller.

**Contradictions ou tensions entre sources**
- Taille de cible Apple : 44 × 44 pt recommandé (HIG Buttons) contre 28 × 28 pt « taille minimale » (HIG Accessibility) (T02-15). Android : 48 dp (T02-16). Unités différentes : non converties, et l'équivalence pt/dp ↔ px CSS n'est établie par aucune des pages lues.
- Seuils de contraste pour le gras : Apple (3:1 pour tout texte gras) contre Android (3:1 seulement à partir de 14 sp en gras) (T02-24).
- Délais de réponse : 400 ms (Doherty, via Laws of UX) contre 0,1 s / 1 s / 10 s (NN/g, 1993) (T01-19) : pas contradictoires, mesures de nature différente.
- Barre d'onglets visible (HIG Tab bars) contre barre réduite au défilement sous iOS 26 (même page) ; NN/g juge ce type de changement imprévisible (T02-02). Liquid Glass : Apple recommande, NN/g critique (T02-28).
- Nombre d'évaluateurs : NN/g 2023 (3 à 5, sans pourcentage) ; chiffres 35 % / 75 % trouvés uniquement dans un support de cours de 2009 (T18-02).

**Non trouvé**
- Ordre des boutons d'un dialogue Material (Android) : non trouvé dans les pages lues (T02-14).
- Règle de taille de texte agrandissable côté Android (équivalent du 200 % d'Apple) : non trouvée ; la page d'accessibilité Android lue dit ne pas fixer de taille minimale de texte.
- Police système Android (Roboto ou autre) : non confirmée par les pages lues ; Apple : famille San Francisco (SF) citée par le HIG.
- Échelle exacte de notation du NASA-TLX : non donnée par la page NASA lue (T18-16). Version « raw TLX » : non mentionnée.
- Vibration (API Vibration) dans une PWA, comportement du retour système dans une PWA installée, et effet de Liquid Glass sur une page web : non traités par les sources de cette partie (pages natives uniquement).
- Aucune source lue ne décrit une évaluation menée par un seul participant qui est aussi le concepteur ; les adaptations de la partie T18 sont des raisonnements (indiqués « adaptation »).
- Critique NN/g de Material 3 Expressive : non cherchée (quota de recherche épuisé).

**Limites de la collecte**
- **Intitulés des liens** : l'adresse et la date font foi. Quand le texte rendu par WebFetch ne montrait pas le titre exact d'une page, l'intitulé est un libellé descriptif (signalé « titre d'après l'URL » ou « titre exact non relevé ») ; pour les autres pages (NN/g, MeasuringU, Android Developers), l'intitulé est celui d'usage et n'a pas été recopié depuis la page rendue.
- Le quota partagé de recherches web a été épuisé en cours de travail ; les recherches effectuées ne renvoyaient que des titres et des adresses, sans extrait : **aucune source n'a le statut « extrait »**, toutes ont été ouvertes par WebFetch. Les pages Apple HIG ont été restituées en Markdown brut (valeurs vérifiables telles quelles) ; pour les pages NN/g, Laws of UX, MeasuringU, NASA et Android, le texte vient d'un résumé fait par le modèle de WebFetch, avec phrases exactes demandées pour les chiffres critiques.
- Les dates « maj » Android sont celles de « Last updated » (UTC) ; les pages GitHub de Material Components et Laws of UX n'ont pas de date de contenu.


## Agent B — thèmes T03, T04, T17

- **Pages refusées ou illisibles** : `developer.apple.com/design/human-interface-guidelines/navigation-bars.md` (erreur client à trois essais ; le journal de la fiche Toolbars indique que les conseils sur les barres de navigation y ont été intégrés le 09/06/2025) ; `developer.chrome.com/docs/capabilities/web-apis/badging-for-an-app-icon`, `developer.chrome.com/docs/web-platform/window-controls-overlay` et `web.dev/articles/badging-api` (erreur client) ; `m2.material.io` et `m3.material.io` (JavaScript) ; `raw.githubusercontent.com` pour les données de compatibilité MDN (erreur client) ; `github.com/WebKit/standards-positions` (refus par le fichier robots) ; `caniuse.com/mdn-manifest_share_target` (aucune donnée affichée). Aucun contournement n'a été tenté.
- **Quota de recherche** : le plafond de 200 recherches par tour partagé par tous les agents est atteint pendant ma session ; les dernières pages ont été lues par WebFetch sur des adresses vues dans des résultats ou des pages lues, sauf les billets WebKit « Safari 17.0 » (`/blog/14445/`) et « Safari 26.0 » (`/blog/17333/`) : le premier a été testé directement (titre déduit du contenu), le second figurait dans une liste lue. La page Apple d'aide utilisateur « Ajouter un site à l'écran d'accueil » n'a pas pu être cherchée ni lue.
- **Contradictions entre sources** :
  - Pastille sur iOS : web.dev Learn PWA (20/09/2024) dit « non prise en charge » ; WebKit (16/02/2023), la documentation Apple et caniuse la donnent prise en charge depuis iOS 16.4. J'ai retenu WebKit/Apple.
  - Quota Safari : web.dev « Storage for the web » (23/09/2024) annonce environ 1 Go ; WebKit (10/08/2023) et MDN (05/01/2026) donnent 60 % / 15 % du disque. J'ai retenu WebKit.
  - Installabilité Chrome : web.dev (19/09/2024) cite clic plus 30 s ; Chrome (05/12/2023) dit que l'invite exige encore un gestionnaire `fetch` ; MDN (06/10/2026) dit que le service worker n'est pas requis. Non tranché (T03-06).
  - WebAPK : web.dev « WebAPKs » (21/05/2017) parle de Chrome seul ; web.dev Learn PWA (2024) et MDN (2026) ajoutent Samsung Internet.
  - Nombre d'onglets : Android 3 à 5, NN/g 4 à 5 (2015) et « 4 ou moins » en navigation visible (2016), Apple sans chiffre pour l'iPhone.
- **Non trouvé dans une source officielle** :
  - Support de Web Share Target sur iOS (seul le blog de Firtman l'indique non pris en charge) ; support du membre `orientation` du manifeste et de `screen.orientation.lock()` sur iOS ; absence d'un équivalent local de notifications planifiées (« Notification Triggers ») : la page Firtman ne le liste pas, MDN n'a pas été lue sur ce point, donc aucune affirmation.
  - Comportement du bouton ou du geste Retour système dans une application web installée (WebAPK Android, mode autonome iOS) : aucune source primaire lue ; la barre d'état et le retour ne figurent pas dans la page Firtman.
  - Exemption du plafond de 7 jours pour les sites ouverts « comme application web » avec l'interrupteur d'iOS 26 : la page WebKit sur la prévention du suivi (maj 27/04/2023) précède iOS 26 et ne parle que des « applications ajoutées à l'écran d'accueil » ; l'extension aux sites sans manifeste est une inférence non confirmée.
  - Retour prédictif Android : applicabilité à une application web (WebAPK) non trouvée.
  - Dimensions minimales des cibles tactiles, contrastes et autres chiffres d'ergonomie mobile : hors de ma partie.
  - Pour l'UE : le texte original d'Apple (février 2024) n'a pas été lu en première main ; la page DMA actuelle d'Apple ne mentionne aucune application web.
  - NN/g n'a pas d'article dédié à la barre d'onglets mobile dans mes lectures : j'ai utilisé « Basic Patterns for Mobile Navigation » (2015).
- **Sources anciennes (plus de 10 ans)** : NN/g « Flat vs. Deep » (2013), « Icon Usability » (2014), « You Are Here » (2015), « Mobile Navigation Patterns » (2015), « Hamburger menus » (2016), W3C « Cool URIs » (1998), heuristiques NN/g (1994, relues 2024). Sources de 5 à 9 ans : web.dev app shortcuts, maskable, Web Share, Chrome a2hs, Badging, WCO, persistent storage (2018 à 2021).
- **Unités** : les paliers de fenêtre d'Android sont en dp, les ratios et tailles Apple en pt, WCAG en px CSS ; aucune conversion n'a été faite.
- **Note de méthode** : les pages web.dev et Chrome affichent « Last updated » sans date de publication ; MDN, WebKit, Apple, NN/g et W3C WAI affichent les dates indiquées ci-dessus. Les dates des pages « Understanding » de W3C WAI (2026) sont celles de mise à jour du texte d'aide, non celles de création des critères.


## Agent C — thèmes T05, T06, T07

**Pages refusées ou illisibles**
- **Proxy de WebFetch, HTTP 429** : `https://www.nngroup.com/articles/scanning-pattern/` (schémas de lecture NN/g) a été refusé par le proxy (limitation de débit, avec la consigne de ne pas réessayer). Non lue ; les règles T07 s'en passent. Le proxy a aussi conseillé que d'autres pages pourraient être refusées : aucune autre ne l'a été ensuite.
- **Quota de recherche** : la limite de WebSearch partagée entre agents (200 appels) a été atteinte avant la dernière recherche prévue, sur le comportement du sélecteur natif `type="date"` sur iOS et Android ; elle n'a pas été refaite. Seize recherches avaient été faites avant (au-delà de la douzaine conseillée).
- **web.dev Page Lifecycle** (`https://web.dev/articles/page-lifecycle-api`) : erreur de récupération, non lue. Un billet ancien d'Ilya Grigorik (igvita, 2015) sur Page Visibility est apparu dans un résultat de recherche mais n'a pas été ouvert.
- **m3.material.io** (feuilles du bas, échelle typographique, densité) : illisible (JavaScript) ; **m2.material.io/design/layout/applying-density.html** : page rendue sans contenu (« requires JavaScript »). Substituts lus : le dépôt GitHub de documentation (tailles en sp, sans interlignes) et la page Compose des feuilles du bas, qui ne décrit que l'API (aucune règle de fermeture ni d'accessibilité).
- **Apple Support, Reachability à jour** : `https://support.apple.com/guide/iphone/reachability-iph66e10a71c/ios` n'a renvoyé que l'index du guide ; seule la version « iOS 12 » du guide (adresse en `/12.0`) a pu être lue, sans date.
- **Bringhurst** (livre) : non lue ; Ruder n'est connu que par la citation de Baymard.

**Valeurs ou règles non vérifiées par une source lue**
- **Seuil de 16 px contre le zoom d'iOS** : aucune source WebKit/Apple trouvée ; web.dev (1 rem « prevents a page zoom ») et un blog (Rick Strahl, qui précise que le seuil n'est dans aucune spécification). Le même blog attribue à MDN un seuil `maximum-scale` inférieur à 3 ; la page MDN lue ne le dit pas (elle mentionne 2× exigé et 5× recommandé).
- **Retour haptique sur iOS Safari par `<input type="checkbox" switch>`** : évoqué par des contributeurs d'une discussion GitHub (date et auteur non affichés) ; la page WebKit sur le switch de Safari 17.4 ne mentionne aucun retour haptique. Non confirmé.
- **Vibration API sur Chrome Android** : la ligne de caniuse lue est ambiguë (« à partir de la version 154 ») ; non utilisée. Le tableau de compatibilité de MDN n'est pas rendu dans les pages lues.
- **Heure en 24 h en France** : aucune source officielle française lue (Imprimerie nationale, Légifrance, Académie) ; seule la documentation technique MDN (`type="time"`, `Intl.DateTimeFormat`) a été lue, sans exemple `fr-FR`.
- **Virgule décimale et séparateurs `fr-FR`** : MDN `Intl.NumberFormat` montre `de-DE` et `en-IN`, pas `fr-FR` ; le séparateur de milliers du français n'est donc pas vérifié ici.
- **Sélecteur natif `type="date"` sur iOS et Android** : la page MDN lue dit seulement que l'aspect varie selon navigateur et système ; web.dev (module « Internationalization ») ne traite pas les formats de date ; non trouvé.
- **Autosave et éviction du stockage d'une PWA iOS** : aucune source primaire lue ; la règle T06-22 s'appuie sur un motif W3C non normatif et sur la description de `visibilitychange`.
- **Dynamic Type dans une PWA installée sur iOS** : le billet de blog lu ne le traite pas.
- **Densité d'interface** : aucun seuil chiffré trouvé dans une source lue.
- **`text-size-adjust`** : page MDN lue (expérimentale, non Baseline) ; non retenue comme règle.

**Contradictions ou débats entre sources**
- **Taille minimale d'une cible** : 24 px CSS (WCAG AA), 44 px CSS (WCAG AAA), 44 pt (Apple), 48 dp (Google), 48 px (web.dev), 1 cm (NN/g), 9,2 à 9,6 mm (Parhi), 7 à 12 mm (Hoober). Unités différentes, non converties ; les écarts tiennent à la norme (plancher) versus la recommandation (confort).
- **Zone du pouce** : Hoober (2013 puis 2017) conteste le schéma classique et dit que le bas est moins précis ; Smashing (blog, 2019) place la navigation en bas ; Apple place la barre d'onglets en bas tout en offrant Reachability.
- **Interligne** : WCAG 1.4.8 (AAA) 1,5 ; Apple Body 17 pt / 22 pt (≈ 1,29, calcul).
- **Longueur de ligne** : 45-90 (Butterick), 50-75 (Baymard), ≤ 80 (WCAG 1.4.8).
- **`type="number"`** : GOV.UK le déconseille presque toujours ; MDN l'admet pour des quantités incrémentables.
- **Dates** : trois champs (GOV.UK) contre calendrier pour les dates proches et saisie libre (NN/g).
- **Validation** : Baymard (à la sortie du champ, erreur effacée à la frappe), Apple (selon le type de champ), web.dev Dutton (« pendant la saisie »).
- **Baymard — validation en ligne** : l'article annonce 31 % des sites sans validation (l'introduction dit 32 %) ; le « 4 % » du titre n'apparaît pas dans le texte rendu ; effectif non indiqué.
- **Annulation après coup** (NN/g) contre minimisation des éléments temporisés (HIG Accessibility) : tension non tranchée par les sources.
- **Dates des pages HIG** : certaines pages (Action sheets) n'ont pas de Change log ; la page Accessibility mentionne des vidéos WWDC 2026 alors que sa dernière entrée de Change log est du 09/06/2025.
- **Android Developers** : la page `/accessibility/principles` ne contient pas la règle des 48 dp ; elle figure sur `/accessibility/apps`.
- **Auteur NN/g « Confirmation Dialogs »** : le nom (Jakob Nielsen) est celui que la page affiche ; il n'a pas été recoupé.
- **Hoober 2013** : une note de la rédaction signale que l'auteur a mis à jour ses recommandations depuis ; ses chiffres (49/36/15 %) mesurent la prise en main, ceux de 2017 (75 % pouce seul) le doigt utilisé.


## Agent D — thèmes T08, T09

- **m3.material.io et m2.material.io** : pages en JavaScript, illisibles. Non lus : valeurs M3 de couches d'état au survol, au focus, au pressé (la fraction 38 % et 12 % du désactivé vient d'un fichier de données Flutter), directives M3 des snackbars et squelettes, rôles de couleur M3 Expressive. Les consignes Material citées viennent des dépôts GitHub de documentation (sans date) et du composant web archivé.
- **Doherty (400 ms)** : source primaire (IBM, 1982) refusée par robots.txt ; seule la synthèse de Laws of UX est lue. Nom des auteurs (« Doherty et Thadani » chez Laws of UX) et support de publication (Laws of UX dit *IBM Systems Journal*) non vérifiés dans une source primaire.
- **PWA iOS** : comportement de `theme-color` et du fond dans une PWA installée sur l'écran d'accueil non trouvé (WebKit documente Safari 15, pas le mode standalone). Comportement de `-webkit-tap-highlight-color` et de `:active` au toucher sur iOS non trouvé dans MDN.
- **API Vibration sur iOS** : MDN la déclare à disponibilité limitée sans nommer iOS ; non vérifié.
- **Android AccessibilityManager / délai recommandé** : page de référence tronquée par WebFetch ; seule la page d'aide Google « Time to take action » est lue. Aucune valeur de minuterie recommandée pour les snackbars trouvée.
- **Durée des toasts** : aucun standard lu ; MDC Web (archivé) 4–10 s défaut 5 s, Flutter 4,0 s, Android sans valeur en ms. Spécification M3 non lue.
- **Pur noir** : l'article NN/g lu ne traite pas du fond noir pur ; Material utilise du gris foncé (sans valeur hexadécimale dans la page lue, `#121212` non confirmé) ; la HIG décrit le fond de base comme « noir » seulement dans les légendes d'illustrations. Pas de source de recherche (OLED, fatigue) lue.
- **APCA** : contradiction entre l'auteur (Myndex : candidat à WCAG 3, valeurs Lc) et la critique de xi (affirme que toute mention d'APCA a été retirée du brouillon WCAG 3 en 2023, non vérifié sur une page W3C). Le brouillon WCAG 3 du 10/09/2026 dit que l'algorithme de contraste « reste à déterminer ». La page WCAG 3 Introduction ne mentionne pas APCA.
- **DevTools** : l'émulation de `prefers-contrast` et `forced-colors` n'est pas mentionnée dans la page Rendering lue (maj 12/03/2024) ; la page « emulate-vision-deficiencies » demandée a échoué (erreur de récupération), remplacée par « apply-effects ». La page DevTools sur le contraste ne mentionne pas APCA.
- **URL refusées ou en échec** : https://www.vm.ibm.com/devpages/jelliott/evrrt10.html (ROBOTS_DISALLOWED, respecté) ; https://www.nei.nih.gov/learn-about-eye-health/... (erreur de récupération, remplacée par l'adresse trouvée en recherche) ; https://m2.material.io/design/color/dark-theme(.html) et https://m3.material.io/foundations/interaction/states/state-layers (coque JavaScript).
- **Core Web Vitals** : aucune version plus récente de web.dev/articles/vitals que celle du 31/10/2024 ; recherche limitée aux domaines web.dev, developer.chrome.com, developers.google.com. L'ouverture du billet CrUX « release notes » n'a pas été faite.
- **Dates 2026** : les pages W3C, MDN, Android et Apple affichent des mises à jour en 2026 ; elles sont reprises telles quelles, sans comparaison avec une archive.
- **Quota** : 18 appels WebSearch (au-delà de la douzaine conseillée, car des résultats étaient pauvres) ; aucun quota épuisé.
- **Études non lues** : aucune étude médicale primaire sur la prévalence (seuls NEI et une association sont lus) ; MedlinePlus et des articles PubMed apparus en recherche n'ont pas été ouverts.


## Agent E — thèmes T11

- **Total de critères** : aucune page W3C lue n'affiche le nombre total (86) ni la ventilation 31 A / 24 AA / 31 AAA ; ces nombres sont un décompte du documentaliste à partir de l'index Understanding (87 entrées avec 4.1.1) et des niveaux affichés page par page. La répartition ne contredit pas les pages lues mais n'est pas citée telle quelle par une source.
- **Rendu tronqué de la page normative** : l'outil de lecture s'arrête à 2.5.8 ; les niveaux de 3.x et 4.x viennent des pages Understanding. Les énoncés cités par les pages Understanding sont ceux affichés par chaque page (certains résumés de l'outil ont été recoupés : l'énoncé de 2.4.4 a été relu après une première réponse incohérente).
- **Dates « Updated » des pages Understanding** : beaucoup datent de 2026 sans changement de critère connu ; elles ne datent pas le critère.
- **RGAA** : la page d'ensemble des obligations (accessibilite.numerique.gouv.fr/obligations/) et Légifrance n'ont pas pu être lues (erreurs serveur répétées) ; le texte de l'article 47 est relayé par le décret (copie privée) et la page sur la déclaration. Le chiffre « 13 thématiques » vient d'info.gouv.fr, pas du site RGAA (rendu tronqué). La date de la version 4.1.2 du RGAA (18/04/2023) vient de l'accueil du site. Le contenu de la version 5 est inconnu.
- **Hors champ d'une application personnelle** : aucune source ne le dit explicitement ; c'est une déduction à partir des catégories d'organismes (décret 2019-768) et des opérateurs économiques (EAA). Le DGCCRF résume l'exemption des microentreprises de deux façons dans la même page (effectif et chiffre d'affaires dans le détail, chiffre d'affaires seul dans « L'essentiel »).
- **EAA** : le corps de la directive sur EUR-Lex n'a pas été rendu (métadonnées seules) ; l'article 4(5) n'a donc pas été lu directement, l'exemption est relayée par Your Europe, le résumé EUR-Lex et la DGCCRF. EN 301 549 v4.1.1 : une seule source (blog d'éditeur), norme ETSI non lue ; la date de citation au JOUE (≈ 30/11/2026) est une attente de ce blog.
- **Gestes VoiceOver** : la page d'Apple n'a pas rendu le contenu des gestes ; la source lue est un tutoriel d'éditeur (Deque) qui ne décrit ni l'exploration au toucher ni le geste Échap. Comportement exact de `aria-live` dans Safari iOS et Chrome Android : non lu.
- **WebAIM #11** : la valeur « principal » des lecteurs mobiles n'est pas fournie ; les 72,2 % / 29,5 % sont des usages courants (réponses multiples) ; l'écart JAWS 55,0 % (#11) contre 40,5 % (#10) sur ordinateur n'est pas expliqué dans les pages lues (méthode non lue).
- **Texte du système sur le Web** : l'affirmation « Safari iOS : aucun effet » repose sur un brouillon CSSWG et sur un blog ; la documentation WebKit/Apple correspondante n'a pas été trouvée. Le comportement dans une PWA installée (mode autonome) n'est distingué par aucune source lue. Chrome 146 : plateforme exacte de `meta text-scale` non précisée dans les notes de version, syntaxe `content="scale"` tirée de blogs.
- **Compatibilité par navigateur** (tables MDN non rendues) : la prise en charge de `prefers-contrast`, `forced-colors` et `prefers-reduced-transparency` sur Safari iOS et Chrome Android n'a pas été vérifiée ; seuls les statuts Baseline affichés par MDN sont rapportés.
- **Pages qui datent** : web.dev « Focus » (31/10/2022) cite encore le nom provisoire « Focus Appearance (Minimum) » ; web.dev « prefers-reduced-motion » (11/03/2019) ne mentionne pas iOS ; Android « design accessibility » (08/05/2023) ne dit rien sur les animations ni le zoom à 200 %. Le change log HIG « Accessibility » s'arrête au 09/06/2025 alors que la page liste des vidéos WWDC 2026 : contenu plus récent éventuellement non daté.
- **Différences d'unités non converties** : px CSS (WCAG), pt (Apple), dp et sp (Android) ; l'écart 24 px CSS / 44 pt / 48 dp reflète des conventions de plateformes, pas une équivalence.
- **Quota** : le quota de recherche partagé a été épuisé en fin de travail ; les dernières vérifications (RGAA, EAA) ont été faites par lecture directe de pages officielles déjà connues.


## Agent F — thèmes T10, T12, T13, T14

**Pages refusées ou illisibles (WebFetch)**
- MDN, [Notification Triggers API](https://developer.mozilla.org/en-US/docs/Web/API/Notification_Triggers_API) : erreur de récupération. L'état « abandonné » repose sur la seule page Chrome for Developers (2019). Statut dans les autres navigateurs : non vérifié.
- Android Developers, page `design/ui/mobile/guides/patterns/notifications` : erreur de récupération (non lue). Les règles Android viennent des pages « About notifications », « Notification channels » et « Notification runtime permission ».
- Système de design de l'État (DSFR), page « Paramètres d'affichage » : erreur de récupération, deux adresses essayées. Aucune règle DINUM/DSFR n'est donc citée.
- `m2.material.io` (empty states, onboarding) : la page répond « This website requires JavaScript » ; `m3.material.io` non essayé (illisible selon le brief). Les règles Material viennent de **Material 1** (`m1.material.io`), sans date affichée et historiques ; à ne pas prendre pour l'état actuel de Material 3.
- PubMed (Ryan & Deci) : page vide sans JavaScript ; texte lu sur le PDF hébergé par selfdeterminationtheory.org. PubMed Central (Singh et coll. 2024) : écran reCAPTCHA ; seuls le résumé du dépôt de l'université d'Adélaïde et le digest BPS ont été lus.
- Article de Lally et coll. (2010) : texte intégral non lu ; la page Surrey ne contient que les métadonnées ; les chiffres viennent du digest BPS de 2010 (source secondaire).
- Considérants et articles du DSA : la page EUR-Lex lue s'arrête dans les considérants (169 096 caractères au total, deux tranches lues) ; l'article 25 n'y figure pas dans la partie rendue. Il a été lu sur une reproduction non officielle (Springlex). Le considérant 67 sur les « dark patterns » a été vu par résumé, non cité.
- Cahier IP n° 6 de la CNIL : seul le texte de présentation est lu (le PDF n'a pas été ouvert) ; sa typologie n'est donc pas restituée ici. Écart de date : 16/04/2019 sur le site de la CNIL contre « 1 Jan 2019 » sur la fiche de deceptive.design.
- EDPB 03/2022 : seule la **version néerlandaise** du PDF a été lue ; les noms des six familles (Overloading, Skipping, Stirring, Obstructing, Fickle, Left in the dark) ne sont pas relus sur la version anglaise. Écart de date apparent : « 24/02/2023 » (page du CEPD) contre « adopté le 14/02/2023 » (PDF).
- COGA (W3C Note du 29/04/2021) : la page est rendue de façon tronquée (sections 4.6.1 « Limit Interruptions » et 4.8.7 « Provide Reminders » non lues dans le corps). Seul le sommaire a été exploité et aucune règle n'en est tirée.
- Apple Support : la page « Use notifications on your iPhone or iPad » renvoie vers le guide du résumé programmé sans le décrire ; ses options d'aperçus (Toujours, Déverrouillé, Jamais) ne sont pas détaillées dans la page lue.

**Contradictions et écarts entre sources**
- Plafonds de longueur : Material 1 (titre < 30 caractères, texte < 40) contre NN/g (push de 50 à 240 caractères).
- Nombre de réglages : sous-écrans dès 15 réglages (Android, Material 1) contre « quatre ou cinq » au total (Microsoft Learn, formulation relevée telle quelle, ambiguë entre réglages et groupes ; à confirmer sur la page).
- Thème : Apple déconseille un réglage d'apparence propre à l'app ; un blog (opinion) défend un sélecteur Système/Clair/Sombre ; web.dev n'en parle pas.
- Habitude : « 55 à 66 jours » (digest BPS 2025) contre « 59 à 66 jours » (résumé du dépôt d'Adélaïde) pour la médiane de Singh et coll.
- Pielot et coll. 2014 : 63,5 notifications par jour dans le résumé et les conclusions, 65,3 dans la section des résultats (incohérence interne signalée par la lecture de l'article).
- Silverman & Barasch : numéro d'avril 2023 (citation) contre date de dépôt 30/06/2022 (mise en ligne anticipée probable ; non vérifié).

**Non trouvé (règles sans source suffisante, donc écartées ou marquées « inférence »)**
- Un mécanisme local fiable et sans serveur pour des rappels programmés dans une PWA (iOS ou Android) : aucune source lue n'en décrit.
- Une source primaire sur la **signalisation de la portée** d'un réglage (appareil, installation, compte) ; T12-13 est une inférence documentée.
- Une source primaire sur le **centre de notifications interne** d'une application ; T10-21 est déduite des règles de notification système.
- Un seuil normatif de nombre de notifications par jour.
- Une règle sur la taille du texte système pour une **PWA** (Dynamic Type est décrit pour les apps natives) ; une page HIG dédiée au bien-être numérique (non trouvée dans les pages consultées, recherche non exhaustive).
- Une validation indépendante du modèle de Fogg ; des études de longue durée sur les séries.
- Équivalent web des canaux Android et des niveaux d'interruption iOS ; contrôle de la visibilité à l'écran verrouillé depuis une page web.
- Exemption éventuelle des apps de l'écran d'accueil iOS vis-à-vis de la suppression à 7 jours : la page WebKit lue dit que le quota est identique et que la demande de persistance tient compte de l'ouverture comme app de l'écran d'accueil ; la page MDN ne mentionne pas d'exemption. À vérifier sur appareil.

**Limites de lecture**
- Les résumés renvoyés par WebFetch sont produits par un petit modèle ; les courtes citations de Ryan & Deci (2000) et de Peters et coll. (2018) viennent de ce rendu et n'ont pas été relues mot à mot dans le PDF.
- Chrome : le billet Google du 10/10/2025 annonce un retrait automatique qui « sera lancé » sans numéro de version ni date de déploiement ; état réel à vérifier.
- Le quota de WebSearch (partagé entre agents) s'est épuisé en fin de session ; la page de la CNIL sur la portabilité a été lue directement.
- Applicabilité juridique : DSA art. 25 (fournisseurs de plateformes en ligne), RGPD et lignes directrices CNIL/EDPB (responsables de traitement), FTC (droit américain) ne s'imposent pas telles quelles à une application personnelle mono-utilisateur ; ils sont cités comme référentiel de bonnes pratiques.
- Apple : aucun changement lié à « Liquid Glass » relevé dans les journaux des pages lues (dernière entrée 16/12/2025, page Typography) ; l'absence de changement sur les autres pages n'a pas été vérifiée au-delà de ces journaux.


## Agent G — thèmes T15, T16

**Limites techniques et quota**
- Le quota partagé de WebSearch (200 par tour, tous agents confondus) s'est épuisé en cours de route. Non recherchés ou non lus pour cette raison : Karpicke et Roediger 2008 (*Science* ; la page de la revue a renvoyé une erreur), Rowland 2014 (méta-analyse de l'effet de test), Kornell 2009 (cartes, espacement contre bachotage), Little et coll. 2012 et Roediger et Marsh 2005 (QCM), Kang 2016, Bjork et Bjork 2011, Ryan et Deci 2000 (autodétermination), Ye et coll. 2022 (article de FSRS, DOI non trouvé). Aucune de ces références n'est donc citée comme règle.
- PubMed : la page de recherche a répondu HTTP 429 (« ne pas la rejouer ») ; les fiches de Roediger et Karpicke 2006 et de Butler et Roediger 2008, ainsi que PMC3079415, ont renvoyé un contrôle anti-robot, non contourné. Leurs PMID (16507066 et 18491500) ne sont connus que par l'URL d'un résultat de recherche. L'API d'interrogation d'NCBI (eutils) est interdite aux robots.
- super-memory.com interdit les robots (fichier robots) : l'algorithme SM-2 a été lu sur supermemo.com (même auteur). supermemo.guru et une page Springer ont renvoyé une erreur. Une page CNIL sur le droit d'accès (URL essayée) a renvoyé une erreur.
- Corps de page non rendu pour OWASP MASVS et MASWE : seuls les titres des faiblesses (MASWE-0036, 0037, 0038) et les identifiants de contrôles ont été lus ; les énoncés officiels des contrôles MASVS ne l'ont pas été. T15-25, T15-28 et T15-29 s'appuient donc sur des titres ([extrait]).

**Références incomplètes**
- Cepeda et coll. 2006 : les auteurs n'apparaissent pas dans la fiche PubMed lue ; l'ordre des noms n'a pas été confirmé. Butler et Roediger 2008 : revue, volume et pages relevés dans un blog ; DOI non trouvé. Butterfield et Metcalfe 2001 : référence relevée dans la liste d'un autre article (Fazio et Marsh 2010), l'article lui-même n'a pas été ouvert.
- Ebbinghaus : le tableau des économies est en images, seules les valeurs approximatives du texte ont été relevées. Le manuel d'Anki affirme que l'on oublie « environ 75 % » de la matière en 48 heures sans citer d'étude : non repris.
- Valeurs par défaut d'Anki absentes du texte lu : nouvelles cartes par jour, révisions maximales par jour, étapes d'apprentissage, intervalle de sortie, intervalle « Easy ».
- Dunlosky 2013 : le détail par technique a été lu dans le résumé et le communiqué, pas dans l'article de 58 pages.

**Contradictions entre sources**
- Quota de Safari : web.dev (23/09/2024) « environ 1 Go » contre MDN et WebKit (Safari 17) « environ 60 % du disque ». La page web.dev paraît périmée.
- Délai de 7 jours de Safari : présent dans WebKit (24/03/2020) et web.dev (2024), absent de la page WebKit de 2023 sur les quotas.
- Biométrie : la HIG déconseille un réglage propre à l'application ; les gestionnaires de mots de passe en proposent un.
- Écran préalable aux autorisations : la HIG déconseille tout bouton de sortie ; NN/g et la CNIL demandent de faciliter le refus.
- CNIL fiche « Applications mobiles – conception et développement » : la lecture automatique a signalé que le texte de la page ne nomme pas la CNIL et cite l'ANSSI ; sa date (14/03/2024) est celle rapportée par la lecture. À recontrôler à l'ouverture directe.
- Les pages RGPD de la CNIL affichent « 23 mai 2016 » : probablement la date du texte, non une date de mise à jour.

**Non trouvé**
- Texte officiel EUR-Lex du RGPD (la reproduction de la CNIL a été lue à la place) ; Guide RGPD du développeur de la CNIL ; durées de conservation chiffrées de la CNIL pour une application personnelle ; jurisprudence sur l'interprétation de l'exemption domestique (art. 2 §2 c).
- Lignes directrices dédiées aux indicateurs de sauvegarde et de synchronisation (Apple, Material, NN/g) ; délai de verrouillage recommandé pour une application locale (seules des valeurs de sessions web OWASP) ; masquage de l'aperçu du sélecteur d'applications pour une PWA sur iOS et Android ; visibilité d'une notification web sur l'écran de verrouillage ; enregistrement d'un fichier d'export depuis une PWA installée sur iOS ; page Apple sur la clé de récupération (la page ouverte en parle à peine) ; articles NN/g sur le chiffrement de bout en bout.
- Durée ou plafond optimal d'une séance de révision quotidienne : aucune source lue ne le chiffre (T16-17 s'appuie sur la seule logique d'une file finie d'Anki). Évidence comparative FSRS contre SM-2 : seule l'affirmation de l'éditeur (Anki) a été lue.
- Motivation, autodétermination et séries : renvoyés au thème T14 ; aucune source lue ici.


## Agent H1 — thèmes T19

**Conventions sans source lue (marquées « observée »)** : second appui sur l'onglet actif qui ramène à la racine de la pile (I-11) ; second appui qui remonte en haut, seulement attesté par un framework tiers (I-10) ; engrenage = réglages (I-32) ; cloche = notifications (I-33) ; croix de fermeture en haut à droite sur le web et sur ordinateur (I-26) ; icône de partage d'Android (trois points reliés, I-41) ; orientation verticale ou horizontale des trois points selon la plateforme (I-42) ; rafraîchir en tirant vers le bas pour révéler la recherche sur iOS (non traité : aucune source lue). Les HIG pages « Tab bars » et « Scroll views » ne disent ni le second appui ni le toucher de la barre d'état ; ce dernier n'est décrit que par la documentation d'API (I-47).

**Origines non documentées** : pour presque toutes les lignes. Origines documentées seulement pour : hamburger (Norm Cox, Xerox Star, 1981, via Wikipédia, source tertiaire, et non via la page Xerox), tirer-pour-rafraîchir (Loren Brichter, Tweetie), balayage de retour iOS (nouveauté d'iOS 7, par un billet de blog), boutons Retour d'Android (premiers téléphones de 2008, par un article de presse), retour prédictif (Android 13). Rien sur la pastille de notification, la loupe, le bouton d'action flottant : la documentation lue décrit l'usage, pas l'historique.

**Contradictions entre sources** : année de Tweetie et du geste (2007 pour le développement selon Wikipédia/Pull-to-refresh, 2008 selon Wikipédia/Loren Brichter, 2009 selon le blog Figma ; MacStories ne donne pas d'année) ; position de la recherche (NN/g 2014 : haut droit sur mobile ; HIG 2026 : en bas si possible, ou en onglet) ; libellés d'icônes (NN/g : toujours visibles ; HIG barres d'outils : symboles préférés, sauf Modifier) ; libellés d'onglets (HIG : toujours ; Material automatique : seulement l'onglet actif à partir de 4) ; navigation cachée (NN/g 2016 contre Material, qui garde le tiroir) ; toucher extérieur (Material oui, défaut web non, HIG silencieux).

**URL refusées ou illisibles** : HIG « navigation-bars.md » (erreur client ; la page « Toolbars » du 09/06/2025 indique avoir intégré les barres de navigation) ; DSFR « page d'erreur » (erreur client) ; blog Xerox (`connect.blogs.xerox.com/?p=9987`, redirigé vers xerox.com, non suivi) ; Material Components Android « Badges.md » (erreur client) ; m2.material.io/components/dialogs (nécessite JavaScript) ; GOV.UK Design System (en-tête : ne dit pas que le logo mène à l'accueil ; « problem with the service pages » ne couvre pas la page introuvable) ; NN/g « Modal & Nonmodal Dialogs » (ne parle pas de la fermeture : non utilisée) ; documentation Android du tiroir (Compose) : ne décrit ni le toucher extérieur ni le retour.

**Fiabilité** : WebFetch renvoie un résumé produit par un petit modèle ; les chiffres cités (NN/g 27/48/50 %, 57/86 %, plus de 20 %, 39 % ; Baymard 21/68/35 % ; Elie Bursztein 38,8/29,4/18,2 % ; web.dev 1 sur 5 et 1 sur 10 ; HIG « about three points », « 15 characters ») sont ceux de ces résumés, non revérifiés sur la page brute. Une valeur de Baymard (part de sites qui ne personnalisent pas la touche « Entrée » du clavier iOS) est incohérente sur la page (17 % ou 9 %) et n'a pas été reprise. La version actuelle de l'étude NN/g sur le hamburger (2016) porte sur des sites web, pas sur des applications natives. L'API CloseWatcher est à disponibilité limitée (MDN, 02/03/2026).

**Règles qui ont changé récemment** : HIG Liquid Glass (barre d'onglets flottante, bouton Retour sans texte, boutons de feuille du 24/03/2026, recherche en onglet du 08/06/2026) ; retour prédictif Android (Android 13, doc de design du 24/10/2024) ; WCAG 2.2 (critère 2.5.7 Dragging Movements, nouveau dans cette version). **Règles qui datent (> 10 ans)** : NN/g de 2014 à 2016 (hamburger, icônes, loupe, navigation mobile), NN/g Top 10 de 2011, Norman et Nielsen 2010, billet de 2013, blog de 2014 ; NN/g sur le balayage de ligne (2017) et l'article Chrome sur overscroll-behavior (2017) approchent 10 ans.

**Budget** : 13 recherches WebSearch (mode standard) et environ 95 appels WebFetch, dont une dizaine en erreur ou sans réponse utile ; aucun quota atteint.


## Agent H2 — thèmes T19

- **Spécification Material 2/3 illisible** : `m3.material.io/components/dialogs/guidelines` et `m2.material.io/components/{dialogs,snackbars,buttons}` ne renvoient que « This website requires JavaScript ». Les conventions Android (ordre des boutons, snackbar) reposent donc sur la documentation d'implémentation (dépôts GitHub Material, Android Developers). La page Compose d'Android Developers ne dit pas où chaque bouton est placé. Aucune page lue ne donne en toutes lettres « annuler à gauche, valider à droite » pour Android ; la lecture « confirmation en dernier, aligné en fin » vient du README MDC Web et de l'ordre neutre/négatif/positif de Dialog.md.
- **Gras de l'action préférée d'une alerte iOS** : la documentation Apple lue dit « mise en évidence » ; le gras est observé, non lu. La page HIG Alerts ne parle pas de gras.
- **Contradictions entre sources** (à citer ensemble, pas à trancher) : ordre des boutons (Apple/Android contre Windows, I-110 à I-112) ; mode sombre dans l'application (Apple contre Android, I-109) ; moment de la validation (Apple, NN/g, Baymard contre GOV.UK, I-122) ; astérisque contre « (facultatif) » (NN/g contre GOV.UK, I-130) ; bouton désactivé (NN/g et Apple contre GOV.UK et web.dev, I-135) ; liens soulignés (NN/g 2004 contre sa propre note de 2026, I-108) ; nombre de boutons proéminents (un ou deux chez Apple, un chez GOV.UK, I-105).
- **Chiffre incohérent dans la source** : Baymard, validation en ligne, 31 % dans le titre contre 32 % dans l'introduction ; le « 4 % » du titre n'est pas repris dans le corps (I-122).
- **Pages refusées ou introuvables** : `developer.apple.com/design/human-interface-guidelines/refresh-content-controls.md` (erreur ; contenu repris de Progress indicators) ; `nngroup.com/articles/placeholders/` (erreur) ; `nei.nih.gov/.../color-blindness` (erreur, remplacée par Colour Blind Awareness) ; la page Compose Button et la page Material Button.md (index) ne donnent pas de nombre maximal de boutons principaux.
- **Sans source de conception lue** : ligne entière touchable (I-143), séparateurs de liste (I-144), tri du plus récent au plus ancien (I-148), heure sur 24 h pour la France (I-147, source québécoise seulement), croix d'effacement sur le web (I-127), pull-to-refresh sur le web et en PWA (I-139), double-clic hors Windows 7 (I-154), titre de page d'une PWA installée (I-151).
- **Sources anciennes (> 10 ans)** : NN/g cases et radios (2004), liens (2004, avec note 2026), Alertbox boutons (2008), masquage des mots de passe (2009), liste de contrôle des champs mobiles (2015, 11 ans), Baymard étiquettes (2013), Raskin (2007), temps de réponse (1993), guide Windows 7 (écrit pour Windows 7, dernière date affichée 2022). Leur conclusion n'a pas été confirmée par une source récente, sauf mention contraire dans le tableau.
- **Choix de recherche** : WebSearch ne renvoie que titres et adresses dans cet environnement, donc aucune ligne n'est en [extrait]. Quinze recherches ont été lancées (au-dessus de la douzaine du BRIEF) ; aucun quota épuisé.


## Agent I1 — thèmes T20, T21, T22, T23

- **HIG Apple « Assistive Access »** : trois lectures ont échoué (adresse normale et .md). La « double confirmation » indiquée dans la consigne **n'est pas vérifiée** ; seule la vidéo WWDC23 (« Meet Assistive Access ») a été lue et ne parle que d'instructions claires pour les actions significatives (T21-18).
- **Material 3 / Material 2 (snackbars)** : pages vides sans JavaScript ; la durée normative d'un snackbar Material n'a pas été trouvée. Android (Compose) ne donne que « quelques secondes » sans valeur.
- **RGAA** : la page des critères est tronquée à 91 762 caractères, avant la thématique 11 (formulaires) ; les critères français équivalents à 3.3.1, 3.3.3, 3.3.4, 3.3.8 n'ont pas pu être lus. L'intégration de WCAG 2.2 au RGAA n'a pas été vérifiée.
- **NIST SP 800-63B-4** : la page ne montre pas de date de publication ; seule la ligne d'horodatage (26/08/2025) apparaît. Les seuils (15, 8, 64, 100, 5 caractères ou échecs) viennent de phrases exactes rapportées par WebFetch et n'ont pas été relus une seconde fois. Les sections 4.2 (récupération) et l'annexe B (authentificateurs synchronisables, donc passkeys) n'ont pas été lues ; le mot « passkey » n'apparaît pas dans la partie lue.
- **Support de l'extension WebAuthn PRF** : aucune source officielle lisible ne donne les versions d'iOS ou de Safari. Le blog d'éditeur Corbado (dates internes incohérentes) et un fil des forums Apple (février 2025) donnent des indications divergentes ; MDN ne donne pas de support par navigateur dans le texte rendu.
- **Passkeys ou biométrie dans une web app installée sur l'écran d'accueil iOS** : non trouvé en source officielle ; la page Progressier (éditeur) ne le confirme pas. **WebAuthn dans une application sans serveur** : non trouvé ; la déduction de T22-15 est la mienne.
- **Verrouillage au retour au premier plan** et **masquage de l'aperçu du sélecteur d'applications dans une PWA** : aucune source trouvée. La note Apple QA1838 (12/05/2014, plus de 10 ans) traite des apps natives.
- **Récupération d'accès pour une application locale chiffrée** : non trouvé (NIST §4.2 non lu ; fiche OWASP sur l'oubli de mot de passe non lue).
- **Mise à jour du manifeste et des icônes sur iOS** : non trouvé. La page de web.dev ne traite pas iOS ; le blog de Copeland n'en parle pas ; WebKit (09/06/2025) confirme seulement l'usage des icônes du manifeste. **DMA / UE** : la page Apple lue ne mentionne pas les web apps ; l'état des PWA dans l'UE n'a pas pu être documenté.
- **Numéro de version affiché, journal des changements, « nouveautés »** : aucune source de conception trouvée (les résultats étaient des bibliothèques et des blogs) ; T23-13 repose sur un blog personnel et T23-23 sur Apple HIG par déduction.
- **Brouillons et enregistrement automatique** : pas de source NN/g trouvée ; T21-21 s'appuie sur l'exemple de Mail du HIG et T21-23 sur Page Lifecycle. **Durée de conservation de la corbeille** : non précisée (NN/g le dit explicitement).
- **Conflits de synchronisation et compteur de modifications en attente** : la page Google Open Health Stack ne donne aucune consigne sur les conflits ni sur un compteur ; seule la source Ink & Switch traite la fusion (T20-05), à partir de prototypes.
- **Compatibilité de Background Sync et de `showSaveFilePicker()`** : les tableaux de compatibilité MDN n'apparaissent pas dans le texte rendu ; seules les mentions « Limited availability » sont lues.
- **Contradictions ou nuances entre sources** : (1) règle des 7 jours — WebKit 2020 (compteur propre à l'écran d'accueil) contre MDN 2026 (silence sur ce point) ; (2) quotas Safari — WebKit 2023 « jusqu'à 60 % » contre MDN 2026 « environ 60 % » ; (3) cache d'abord (Offline Cookbook) contre réseau d'abord pour le HTML (Workbox) ; (4) horodatage de synchronisation — web.dev l'encourage, Google Open Health Stack le limite ; (5) ton des messages — GOV.UK proscrit plus de mots que NN/g ; (6) WebKit annonce un correctif de la mise à jour du service worker en 2022, un blog de 2023 rapporte encore des mises à jour manquées ; (7) HIG Apple déconseille un réglage de biométrie propre à l'app tout en recommandant la biométrie pour protéger les apps.
- **Dates affichées à prendre avec prudence** : plusieurs pages Understanding de WCAG et pages MDN affichent une « mise à jour » récente (août à septembre 2026), qui peut refléter une republication plutôt qu'un changement de règle ; les fiches OWASP n'affichent aucune date.
- **Résumés WebFetch** : toutes les valeurs ont été relevées dans des réponses d'un petit modèle de résumé ; celles qui sont critiques (NIST, quotas, durées) ont été demandées avec la phrase exacte, mais ne sont pas relues sur la page elle-même.


## Agent I2 — thèmes T24, T25, T26, T27, T28

**Sources non lues ou refusées**
- *Lexique des règles typographiques en usage à l'Imprimerie nationale* : livre ; seules des copies PDF non autorisées sont ressorties, écartées. Les règles « France » pour « ; ! ? » reposent donc sur le document du CNRS (1995-1996), qui s'y réfère. L'emploi de l'espace fine insécable (U+202F) avant « ; ! ? » dans l'usage français : **non trouvé** (l'OQLF la mentionne, pour le Québec).
- Code de rédaction interinstitutionnel de l'Union européenne : seul le sommaire de la page d'accueil a été lu ; l'environnement d'acceptation a été refusé (ROBOTS_DISALLOWED, respecté). Guide de style de l'OCDE : la page lue ne contenait pas le texte des règles.
- Normes ISO 80000-1 (NF ISO 80000) et ISO 8601 : payantes, non lues. Le BIPM (Brochure SI) a servi de substitut ; le texte lu n'énonce pas de règle pour le signe « % » ni pour l'espace avant °C (ces points reposent sur l'OQLF et le CNRS).
- Material Design 3 (rédaction, mouvement, icônes, visualisation) et Material Design 2 « Speed » : illisibles (JavaScript). Les durées et courbes viennent de la documentation du dépôt GitHub Material Components Android (jetons par défaut), pas du guide de design. La page Chrome for Developers sur les pliables a échoué (erreur de récupération). Le graphique CLDR des règles de pluriel n'a pas livré la ligne du français : le fichier `plurals.xml` du dépôt CLDR l'a remplacé.
- Livres et articles payants : Few (*Information Dashboard Design*), Knaflic (*Storytelling with Data*), Cleveland et McGill (1984). Aucun n'est cité comme source d'une règle.

**Non trouvé**
- Source recommandant le tutoiement ou le vouvoiement dans une application française à utilisateur unique : non trouvée (seul Canada.ca, « vous » par défaut, a été lu). Les pratiques d'applications grand public ne sont pas documentées ici.
- Texte imposant ou interdisant l'écriture inclusive dans une application privée : non trouvé ; les textes lus visent l'État et l'enseignement. Sort final de la proposition de loi n° 404 après le vote du Sénat du 30/10/2023 : non vérifié. Rendu du point médian par les lecteurs d'écran : non trouvé.
- Jour logique et fuseau horaire : aucune norme ni consigne éditoriale lue, uniquement des demandes d'utilisateurs sur des forums d'éditeurs (Day One, Bevel, Fitbit). Règles de gestion du fuseau horaire en voyage : **non trouvé**.
- Règles FALC détaillées (taille de police, longueur de phrase) : les pages lues (Inclusion Europe, Unapei) n'en contiennent pas le détail ; la norme date de 2010.
- Accessibilité de Lottie : aucune consigne propre trouvée (le README dotLottie n'évoque ni mouvement réduit ni accessibilité).
- Chiffres sensibles masqués par défaut dans les finances et la santé : aucune source lue.
- Nombre minimal de points pour tracer une tendance : non trouvé. Comportement tactile précis des info-bulles de graphique : non trouvé (WCAG 1.4.13 ne parle pas du tactile).
- Mode « atteignabilité » (Reachability) d'iOS : aucune page Apple identifiée ; le quota de recherche était épuisé. Taille visuelle minimale d'une icône : aucune valeur publiée trouvée (seule la cible de 24 × 24 px CSS de WCAG 2.5.8 l'est). Tailles recommandées d'`apple-touch-icon` aujourd'hui : non trouvées (la page Apple lue date de 2016 et renvoie au HIG).
- Android « Adaptive differentiated » (niveau 1) : lu seulement dans la synthèse de la page principale.

**Contradictions et débats entre sources**
- Boutons : infinitif (DSFR) contre impératif (Canada.ca) — T24-02.
- Ponctuation : insécable avant « ; ! ? » (CNRS, usage français) contre aucune espace ou espace fine (OQLF, Québec) — T24-13.
- Écriture inclusive : Académie française, circulaires de 2017 et 2021 et Sénat contre recommandations du HCE (2016) — T24-26.
- Icône « maskable » : web.dev « Maskable icon » (2019) déconseille `"any maskable"` alors que web.dev « Add a web app manifest » (2024) l'utilise dans son exemple — T26-18.
- Material Symbols : la page Google Fonts donne deux tailles optiques par défaut (48 et 24) ; le document Material Components donne deux valeurs pour la courbe « standard » — T26-07, T25-06.
- Hoober (2013) : l'auteur a demandé en 2017 d'ignorer ses schémas de zones d'atteinte — T28-22.
- `prefers-reduced-motion` : réduction ciblée (WebKit) contre approche statique par défaut (web.dev) — T25-13.
- Prévalence du daltonisme : 8 % des hommes et 0,5 % des femmes (Crameri), jusqu'à 4,5 % de la population (NN/g) : populations de référence différentes, pas de contradiction réelle — T27-12.

**Précisions sur la méthode**
- Les mentions « observé localement » proviennent d'une exécution de Node 22.22.0 (ICU de la machine) : `Intl.NumberFormat`, `Intl.DateTimeFormat`, `Intl.PluralRules` et `Intl.Locale('fr-FR').getWeekInfo()`. Ce sont des illustrations de comportement, pas des sources ; elles peuvent varier selon la version du moteur du navigateur.
- Les résumés de WebFetch ont parfois ajouté des éléments absents de la page (par exemple une date « 2 août 2018 » sur la circulaire de 2017, ou un lien WCAG 2.3.3 attribué « de mémoire » à la page MDN) : ces éléments ont été écartés.
- Quota de recherche : environ 19 recherches utilisées avant que la limite partagée de l'itération ne soit épuisée ; les pages restantes ont été lues par WebFetch sur des adresses officielles déjà vues (résultats de recherche, redirections, liens de pages lues) ou dont le contenu a été confirmé à l'ouverture.
- Dans l'ensemble, les valeurs en dp (Android), en pt (Apple) et en px CSS (WCAG) ne sont pas converties entre elles.
