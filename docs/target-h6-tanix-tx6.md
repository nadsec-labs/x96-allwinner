# Cible H6 / Tanix TX6

## Décision de cible (09/12/2026)

Référence fournie par le propriétaire : sun50i-h6-tanix-tx6. Le nom commercial T95 MAX NN33951-MAX et les capacités annoncées 4 Go / 32 Go sont conservés comme informations commerciales, non mesures. Le dépôt conserve son nom historique x96-allwinner. La référence DTB ne démontre pas à elle seule une identité PCB Tanix TX6 : les différences de carte restent à relever. H616, H618, H313 et Mali-G31 sont écartés du plan actif.

## Baseline amont

| Élément | Référence | Statut |
|---|---|---|
| SoC | Allwinner H6, ARM64 Cortex-A53 | Cible déclarée; silicium à corroborer |
| GPU | Mali-T720 Midgard | Référence H6 |
| U-Boot | tanix_tx6_defconfig | Existence vérifiée dans 2025.01 et dans le fichier master consulté; build non effectué |
| DRAM | SUNXI_DRAM_H6_DDR3_1333 | Configuration TX6; CONFIG_DRAM_CLK=648; puces réelles non identifiées |
| DTS | sun50i-h6-tanix-tx6.dts | Référence amont |
| DTSI | sun50i-h6-tanix.dtsi et sun50i-h6.dtsi | Références amont |
| RAM / eMMC | 4 Go / 32 Go | Annonce commerciale seulement |
| CPU/GPU rail | Régulateur fixe partagé dans le DTS TX6 | Topologie de référence; tension réelle non mesurée |
| GPU Linux | Panfrost | Support T720 documenté; rendu réel à vérifier |
| VPU | Cedrus, Hantro G2 | Pilotes candidats; formats et performances à mesurer |
| Ethernet | AC200, RMII, 100 Mbit/s | Référence TX6; intégration kernel à vérifier |
| Wi-Fi / BT | Dépend de la révision PCB | À identifier |

## Sources vérifiées

- Linux DTS : https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/allwinner/sun50i-h6-tanix-tx6.dts
- SoC DTSI : https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/allwinner/sun50i-h6.dtsi
- U-Boot 2025.01 : https://sources.debian.org/src/u-boot/2025.01-3/configs/tanix_tx6_defconfig/
- Configuration FEX historique : https://github.com/linux-sunxi/sunxi-boards/blob/master/sys_config/h6/tanix_tx6.fex
- Régulateur CPU/GPU : https://lists.openwall.net/linux-kernel/2020/05/08/1794
- Refactor DTS/DTSI : https://lkml.iu.edu/hypermail/linux/kernel/2112.0/00863.html
- Panfrost : https://docs.mesa3d.org/drivers/panfrost.html
- Cedrus : https://linux-sunxi.org/Sunxi-Cedrus
- Ethernet, série du 15/11/2026 : https://patchwork.armbian.eu/project/patchwork/cover/20261115171148.37784-1-jernej.skrabec%40gmail.com/
- Suivi Patchwork : https://patchwork.armbian.eu/project/patchwork/list/?series=948&state=%2A

Certaines pages n'étaient accessibles que par les extraits indexés. Les références master sont évolutives. Avant build, récupérer les sources intégrales et figer les SHA/tags. La série Ethernet est identifiée comme proposition, pas comme fonctionnalité intégrée à une version publiée.

## Plan d'exécution sur Lenovo

1. Relever model et compatible du DT démarré, uname, logs SPL, capacité mémoire et marquages PCB/SoC/DRAM/régulateurs. Distinguer DT de référence et DT effectivement utilisé.
2. Comparer les sources Linux LTS candidates (6.12 et 6.18 à vérifier sur kernel.org) et les tags U-Boot maintenus; relever SHA, dépendances TF-A BL31, defconfig et patchs AC200. U-Boot 2025.01 sert seulement de témoin de configuration, pas de choix production.
3. Vérifier la topologie de régulation, tables OPP et thermal zones. Ne pas imposer de tension à partir du DTS ni désactiver les protections.
4. Compiler et valider sur hôte les DTB et bindings; qualifier ensuite le démarrage temporaire après préparation restauration. Pas d'écriture eMMC/SPI.
5. Prioriser console, RAM, stockage, USB, Ethernet et stabilité thermique avant GPU et VPU. Pour l'Ethernet, vérifier les pilotes AC200 et la série de patchs réellement présente dans la branche choisie.
6. Mesurer GPU (renderer matériel, fréquence, charge) et VPU (formats, fps, images perdues, charge CPU); tester H.264, HEVC et VP9 séparément. Panfrost T720 documente OpenGL ES 2.0 et OpenGL 2.1; ne pas supposer Vulkan.
7. Exécuter les scripts passifs du dépôt; conserver localement les traces et ne publier que les résultats expurgés.

## Statut

Référence de portage fixée. Aucun build, test physique, mesure de tension, validation de capacité RAM, test thermique ou flash exécuté dans cette session.

## Veille vérifiée — 09/12/2026

### Sources amont lues

- https://raw.githubusercontent.com/u-boot/u-boot/master/configs/tanix_tx6_defconfig : ARM sunxi H6, SPL, DDR3-1333, DRAM_CLK=648, DT TX6, second contrôleur MMC activé. Horloge déclarée, pas mesure physique.
- https://raw.githubusercontent.com/torvalds/linux/master/arch/arm64/boot/dts/allwinner/sun50i-h6-tanix.dtsi : rail fixe CPU/GPU 1,135 V, IO 1,8/3,3 V, eMMC 8 bits HS200, SD 4 bits, SDIO, USB 2/3, HDMI, S/PDIF. Ce ne sont pas des consignes de tension à appliquer.
- https://raw.githubusercontent.com/torvalds/linux/master/arch/arm64/boot/dts/allwinner/sun50i-h6-tanix-tx6.dts : compatible oranth,tanix-tx6 et allwinner,sun50i-h6, Bluetooth RTL8822CS déclaré. La puce réelle peut varier.
- https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/allwinner/sun50i-h6-cpu-opp.dtsi : OPP jusqu'à 1,8 GHz dans la source générique; fréquence admissible réelle à vérifier (régulateur, binning, température).
- https://docs.mesa3d.org/drivers/panfrost.html : T720 GLES 2.0, GL 2.1, OpenCL 3.0 via Rusticl selon build; pas de Vulkan. Validation sur cible nécessaire.
- https://linux-sunxi.org/Sunxi-Cedrus et https://lkml.iu.edu/2111.3/07021.html : Cedrus H264/HEVC, Hantro G2 VP9; vérifier pilotes et utilisateurspace. Ne pas confondre décodage et encodage.

### Images candidates et problèmes connus

- https://github.com/ophub/amlogic-s9xxx-armbian/releases : image communautaire Armbian_26.11.0_allwinner_tanix-tx6_bookworm_6.18.66_server_2026.12.01.img.gz, identifiée dans l'index. Candidat serveur, provenance tierce; vérifier hash, build, paquets et scripts avant démarrage sur réseau isolé.
- https://libreelec.tv/downloads/LE13/ et https://test.libreelec.tv/13.0/Allwinner/tanix-tx6/ : images TX6 recensées en novembre 2026; candidat qualification multimédia, pas distribution serveur. Index consultables par extraits seulement.
- https://www.kernel.org/ et https://www.kernel.org/releases.html : 6.18.67 LTS publié le 06/12/2026; maintenance 6.18 annoncée jusqu'en décembre 2028. Candidat pour notre build reproductible; inclusion AC200 non démontrée.
- https://lists.openwall.net/linux-kernel/2026/11/15/1056 : série AC200 Ethernet proposée le 15/11/2026. Vérifier statut merge dans le tag retenu.
- https://forum.armbian.com/topic/62254-tanix-tx6-h6-recent-armbian-boot-fix-cold-boot-mmcemmc-hang-workaround/ : signalement récent de démarrage à froid MMC/eMMC; détails non accessibles, ne pas appliquer un correctif non examiné.
- https://forum.libreelec.tv/thread/25527-t95-mini-cpu-temperature-issues-causing-shutdowns/ : signalements historiques de températures élevées; pas de mesure sur notre carte. Ne jamais désactiver les protections thermiques.

### Décision

Armbian est déjà flashé selon le propriétaire. Ne pas reflasher. Priorité à l'inventaire de l'installation réelle, à sa sauvegarde et à la qualification thermique, RAM, stockage, GPU/VPU et réseau. Les images recensées restent uniquement des références comparatives. Ne présumer ni la version du noyau installé ni le support de démarrage. Aucun téléchargement, build, test ou flash effectué dans cette session. Les pages indexées ne valent pas vérification des binaires.
