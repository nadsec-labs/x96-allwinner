# Allwinner H6 / Tanix TX6 — Linux embarqué et audit de sécurité

## Objectif

Étudier la réutilisation d'une box Android Allwinner H6 (référence DT Tanix TX6) comme plateforme Linux embarquée à faible coût et alternative expérimentale à un ordinateur monocarte.

## Périmètre

- Identification matérielle et des variantes de carte.
- Inventaire du firmware, du démarrage et des interfaces.
- Analyse statique et dynamique du firmware dans un laboratoire isolé.
- Observation du trafic réseau et recherche de comportements indésirables.
- Qualification d'un environnement Linux et de ses usages pratiques.
- Documentation des résultats reproductibles, limites et procédures de restauration.

## État

Armbian est déjà installé sur la plateforme. Le projet est en phase de qualification de l'installation existante, sans reflash. La version installée, le support de démarrage et les résultats du laboratoire ne sont pas encore synchronisés. Aucun résultat de test ni compatibilité matérielle n'est affirmé à ce stade.

## Confidentialité

Ne pas publier de secrets, identifiants, clés privées, captures brutes contenant des données personnelles ni images propriétaires de firmware sans autorisation. Les analyses doivent porter sur des équipements autorisés dans un environnement isolé.

## Qualification technique

- [Inventaire et protocole matériel](docs/hardware-qualification.md)
- [Portage sunxi, U-Boot, kernel et Device Tree](docs/sunxi-boot-kernel-dt.md)
- [Collecteur Linux en lecture seule](scripts/collect-linux.sh)
- [Échantillonnage passif température/DVFS](scripts/sample-thermal.sh)

Sur la box Linux autorisée, depuis une copie locale du dépôt :

```sh
sh scripts/collect-linux.sh
mkdir -p evidence
sh scripts/sample-thermal.sh 300 > evidence/thermal-idle.csv
```

Les sorties brutes restent locales. Les outils sont à tester sur la cible; aucune exécution matérielle n'a été effectuée à distance. La cible H6/Tanix TX6 est déclarée; le silicium, les puces RAM, la régulation et le DTB démarré restent à corroborer. Ne pas flasher ni modifier les tensions.

## Cible active et veille amont

[Allwinner H6 / Tanix TX6 : références, images candidates et compatibilité](docs/target-h6-tanix-tx6.md). Le nom historique du dépôt est conservé.

## Étape active

Collecter la configuration réellement installée (`/etc/armbian-release`, `uname -a`, DT actif, `/boot/armbianEnv.txt` si présent, stockage racine, pilotes et thermique). Préserver le système actuel. Aucun changement de bootloader, kernel, DTB ou firmware sans baseline et retour arrière.


## Android firmware security — ADB IOC scanner

A read-only Android triage tool for publicly documented indicators associated with Corejava/BADBOX, Android.Vo1d, BB2DOOR and BADBOX 3.0. It correlates selected filesystem, package, process, hash and network indicators without contacting malicious infrastructure.

- [ADB IOC scanner](scripts/adb-ioc-scan.py)
- [Technical documentation, detection scope and usage](docs/android-ioc-scanner.md)
- [Offline regression tests](tests/test_adb_ioc_scan.py)

```bash
adb devices -l
python scripts/adb-ioc-scan.py --serial DEVICE_SERIAL --out evidence/android-ioc-report.json
```

Android ADB access is required. Do not reflash the existing Armbian installation to run this scanner. A negative result does not establish firmware integrity. Reports and raw evidence remain local.
