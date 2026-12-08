# Cible H6 / Tanix TX6

## Décision de cible (09/12/2026)

Référence fournie par le propriétaire : sun50i-h6-tanix-tx6. Le nom commercial T95 MAX NN33951-MAX et les capacités annoncées 4 Go / 32 Go sont conservés comme informations commerciales, non mesures. Le dépôt conserve son nom historique x96-allwinner. La référence DTB ne démontre pas à elle seule une identité PCB Tanix TX6 : les différences de carte restent à relever. H616, H618, H313 et Mali-G31 sont écartés du plan actif.

## Baseline amont

| Élément | Référence | Statut |
|---|---|---|
| SoC | Allwinner H6, ARM64 Cortex-A53 | Cible déclarée; silicium à corroborer |
| GPU | Mali-T720 Midgard | Référence H6 |
| U-Boot | tanix_tx6_defconfig | Existence vérifiée dans 2025.01; build non effectué |
| DRAM | SUNXI_DRAM_H6_DDR3_1333 | Configuration TX6; puces réelles non identifiées |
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
