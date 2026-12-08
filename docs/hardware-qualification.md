# Qualification matérielle H6 / référence Tanix TX6

État courant : Armbian déjà flashé (information propriétaire). Référence de travail H6/Tanix TX6. Les relevés physiques et logs ne sont pas encore disponibles dans le dépôt. Commencer par le système installé, sans nouveau flash ni retour à Android.

## Registre de qualification

| Sous-système | Données à établir | Preuve attendue | État |
|---|---|---|---|
| PCB | sérigraphie, révision, recto/verso, connecteurs | photos expurgées | À identifier |
| SoC | marquage, identifiant BootROM, CPU, ISA, révision | photo + FEL version + DT | À identifier |
| PMIC | référence, bus, adresse, rails CPU/GPU/DRAM/IO | marquage + DTS + mesures sûres | À identifier |
| RAM | référence puces, type, capacité, organisation, timings, fréquence | datasheet + log SPL + tests | À identifier |
| eMMC/SD | modèle, capacité, bus, partitionnement | inventaire local | À identifier |
| GPU | IP, pilote, fréquence, API réellement exposées | DT + DRM + renderer | À identifier |
| VPU | codecs/profils, résolution, débit, API | V4L2 + décodage mesuré | À identifier |
| Audio | codec interne/externe, HDMI, I2S | DT + ALSA | À identifier |
| Thermique | capteurs, trip points, OPP, cooling devices | traces temps/fréquence/température | À mesurer |
| Réseau | PHY, Wi-Fi/BT, bus, firmware | marquage + pilotes + tests | À identifier |

## Acquisition

1. Photographier PCB et composants, hors tension, sans publier numéros uniques. Établir la correspondance avec les datasheets des fabricants.
2. Sur Android stock, relever getprop ciblé (ro.board.platform, ro.hardware, ro.product.board, ro.build.version.release), uname -a, /proc/cpuinfo, /proc/meminfo, DT compatible et model si accessibles. Les propriétés Android et le DT sont déclaratifs et peuvent être erronés.
3. Capturer UART en réception seule initialement : identifier GND et tension logique avant connexion, ne jamais relier VCC de l'adaptateur. Archiver le démarrage BootROM/SPL/U-Boot/Linux s'il est observable.
4. Si FEL est disponible sur l'équipement autorisé, utiliser uniquement lsusb et sunxi-fel version pour cette phase. Ne pas écrire en mémoire ou en flash.
5. Collecter les données Linux avec scripts/collect-linux.sh. Conserver les preuves brutes hors Git, avec horodatage, contexte, SHA-256 et identifiant de test; ne publier que les extraits expurgés.

## PMIC, régulateurs et RAM

Lire les nœuds regulator, cpu-supply, mali-supply ou équivalents, les pilotes liés, les tensions déclarées et disponibles dans sysfs. Comparer au marquage réel et aux schémas/datasheets. Les familles AXP et les régulateurs discrets sont des hypothèses jusqu'à identification. Pas de balayage I2C indiscriminé, d'écriture de registre PMIC, de surtension ou de modification d'OPP. Mesures électriques uniquement avec équipement approprié et points vérifiés.

La RAM utilisable par Linux n'est pas forcément la capacité physique. Identifier le type DDR3/DDR4/LPDDR3/LPDDR4 et le nombre/référence des puces. Vérifier les paramètres DRAM du SPL, le rang, la largeur de bus et la fréquence avant tout portage. La DRAM est initialisée avant le noyau : changer le DTB Linux ne corrige pas un SPL incompatible. Tester la mémoire depuis un système stable, avec budget mémoire plafonné et surveillance des erreurs et de la température.

## Thermique et throttling

Comparer Android stock et Linux candidat avec alimentation, boîtier, température ambiante et charge identiques. Relever toutes les zones thermiques et politiques cpufreq, OPP, cooling states et fréquences réellement rapportées. Protocole : 5 min repos, montée en charge progressive, jusqu'à 15 min à charge stable si limites constructeur et seuils thermiques identifiés, 5 min récupération; échantillonnage 1 s. Arrêter si les limites sont inconnues avant charge soutenue, ou si erreurs, instabilité, seuil d'arrêt ou proximité du trip critique. Ne pas neutraliser la protection thermique.

Mesurer CPU (charge reproductible et débit), GPU et VPU séparément, puis charge combinée uniquement après validation individuelle. Comparer fréquence soutenue, débit, température stabilisée et temps avant réduction. Une baisse de fréquence seule ne prouve pas un throttling thermique : vérifier gouverneur, charge, contraintes DVFS, cooling states, alimentation et OPP. Répéter trois fois et documenter les conditions.

## GPU/VPU/audio

Le GPU 3D et le moteur vidéo sont distincts. Vérifier /dev/dri, pilote DRM, eglinfo/glxinfo -B si disponibles et renderer (éviter de confondre llvmpipe avec GPU). Tester V4L2 media-ctl et v4l2-ctl sur chaque nœud pertinent. Mesurer H.264, HEVC 8/10 bits, VP9, AV1 uniquement si annoncés par le matériel ou le pilote, avec fichiers de test autorisés; noter résolution, fps, images perdues, charge CPU, température et preuve d'accélération. Ne pas déduire le support de l'encodage du décodage. Audio : aplay -l, HDMI, sortie analogique, synchronisation A/V.

## Critères de validation

Une référence est confirmée seulement par preuves concordantes; un pilote est compatible seulement s'il est lié et fonctionnel; un périphérique est qualifié après test reproductible. Tenir un tableau des résultats par révision PCB, version U-Boot, version kernel et DTB. Aucun résultat de performance n'est actuellement revendiqué.
