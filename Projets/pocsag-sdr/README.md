# Récepteur POCSAG 1200 avec SDR — projet académique

Prototype de réception et de décodage d'un signal POCSAG 1200 pour un cas d'étude de radiomessagerie. La chaîne expérimentale utilise une clé RTL-SDR, Gqrx, SoX et multimon-ng sur Raspberry Pi.

```text
RTL-SDR → Gqrx (NFM) → SoX (rééchantillonnage) → multimon-ng → message décodé
```

Le décodage a été validé pendant le projet. L'affichage sur LCD et l'intégration finale du boîtier n'étaient pas achevés ; ils ne sont pas présentés comme une solution prête à l'emploi.

Le poster et les documents de projet ne sont pas publiés. [Contactez-moi](mailto:abdelmedjidmhali@gmail.com) pour échanger sur la démarche et mon rôle dans ce projet.
