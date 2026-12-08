# Portage sunxi : BootROM, U-Boot, kernel et Device Tree

## Hypothèses et sources

Ne pas assimiler X96T à X96Q, X96Q Pro, X96 Mate ou T95. Identifier d'abord le silicium. H6 et famille H616/H618/H313 sont des pistes à confronter à la carte, pas des spécifications confirmées. Un compatible générique commun ne suffit pas à distinguer toutes les variantes. Le support amont est à établir sur un tag précis, jamais uniquement sur master.

- U-Boot Allwinner : https://docs.u-boot.org/en/latest/board/allwinner/sunxi.html
- Outils FEL : https://github.com/linux-sunxi/sunxi-tools
- Linux Device Tree : https://docs.kernel.org/devicetree/usage-model.html
- DTSI H616 (référence évolutive, pas une identification X96T) : https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/allwinner/sun50i-h616.dtsi
- Mesa Panfrost : https://docs.mesa3d.org/drivers/panfrost.html
- Cedrus : https://linux-sunxi.org/Sunxi-Cedrus
- Travaux H616 VPU juillet 2026 : https://lkml.iu.edu/hypermail/linux/kernel/2607.1/08719.html
- X96Q Pro, H313 : https://lkml.iu.edu/hypermail/linux/kernel/2411.1/03254.html

Le DTSI H616 amont consulté expose notamment GPU, capteur thermique et moteur vidéo; cela ne démontre ni la présence sur une version distribuée ni le fonctionnement sur X96T. Vérifier les commits, tags, pilotes, configuration et tests. Panfrost couvre des GPU Mali compatibles dont G31, sous réserve d'identification et intégration du pilote. Cedrus et V4L2 doivent être qualifiés indépendamment.

## Chaîne de démarrage

BootROM -> SPL (DRAM, horloges, alimentation selon carte) -> firmware EL3/TF-A BL31 si requis -> U-Boot proper -> noyau + DTB + initramfs/rootfs.

Inventorier le boot stock et relever les versions, paramètres DRAM, media de boot, UART, mode FEL, format des images et mécanismes de vérification. Examiner les fichiers extraits localement et légalement, sans exposer de secrets. Choisir ensuite un defconfig amont proche sur la base de SoC, DRAM, PMIC et révision PCB; ne jamais supposer la compatibilité d'une autre TV box.

Pour chaque candidat consigner dépôt, tag, SHA, toolchain, defconfig, configuration résultante, version BL31, DTB, hashes et logs. Voir documentation U-Boot pour le build sunxi. Démarrage temporaire SD/FEL seulement après contrôle de la compatibilité électrique et DRAM et préparation d'un moyen de restauration. Aucune écriture eMMC/SPI ni modification du boot stock dans cette phase.

## Inventaire kernel

Relever uname -a, architecture, version Android/Linux, config réelle (/proc/config.gz ou /boot/config-*), ligne de commande expurgée, modules intégrés/chargés et erreurs de probe. Dans les sources de la version cible, vérifier Kconfig et pilotes pour ARM64/sunxi, CCU, resets, pinctrl, thermal, cpufreq, OPP, regulator/MFD PMIC, MMC, USB, Ethernet/PHY, Wi-Fi, DRM sun4i, Panfrost si approprié, Cedrus/V4L2 et ASoC. Ne pas présumer que les symboles sont identiques entre BSP et mainline.

## DTS/DTSI/DTB

DTS = description carte, DTSI = description partagée SoC, DTB = forme binaire. DTP interprété ici comme Device Tree, à confirmer si autre signification.

Extraire le DT effectivement démarré avec dtc -I fs -O dts /sys/firmware/devicetree/base (si disponible). Comparer au DTB d'origine du firmware; plusieurs DTB/overlays peuvent exister. Conserver les originaux localement, expurger identifiants et bootargs avant partage. Le DTS décompilé ne restitue pas les macros, labels et includes d'origine.

Comparer systématiquement :
- model, compatible, aliases, chosen, memory et reserved-memory ;
- CPUs, OPP, clocks, resets, power domains, thermal-zones et cooling maps ;
- bus PMIC et régulateurs, tensions et dépendances des rails ;
- pinctrl, GPIO, IRQ, bus I2C/SPI/UART ;
- MMC, SDIO Wi-Fi, PHY Ethernet, USB OTG/host, VBUS ;
- HDMI/DRM, GPU, VPU, audio, DMA, IOMMU si applicable.

Créer un DTS carte spécifique à partir du DTSI SoC correspondant seulement après identification. Valider syntaxe et bindings avec make ARCH=arm64 dtbs puis dtbs_check selon la version et les outils de l'arbre kernel. Ne pas recopier des tensions, GPIO, timings DRAM ou trip points d'une autre carte sans preuve.

## Matrice de décision

| Phase | Critère de passage |
|---|---|
| G0 Identification | SoC/PCB/DRAM/PMIC confirmés, boot stock documenté |
| G1 Récupération | Sauvegarde vérifiée et retour arrière documenté |
| G2 Boot temporaire | SPL/DRAM/BL31/U-Boot stables, console fonctionnelle |
| G3 Kernel minimal | Boot stable, RAM correcte, stockage et thermal sûrs |
| G4 Périphériques | Réseau, USB, GPU, VPU et audio testés individuellement |
| G5 Endurance | Reboots répétés, charge stable, erreurs et throttling caractérisés |

État courant : Armbian déjà flashé selon le propriétaire. Les preuves de démarrage, versions SPL/U-Boot/kernel, DTB actif et résultats des tests restent à collecter. G0 à G5 restent non validés sur preuves; pas de nouveau flash. Les hypothèses H616 ci-dessus sont historiques et hors du plan actif H6/Tanix TX6.
