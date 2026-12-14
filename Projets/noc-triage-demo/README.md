# Qualification d'alarmes NOC — démonstration

Petit exercice Python qui lit un CSV d'alarmes, garde le dernier état de chaque alarme, écarte celles qui sont rétablies et classe les alarmes encore actives par gravité et par service/équipement. La sortie JSON peut servir de base à un tableau de suivi.

**Toutes les données de l'exemple sont fictives.** Ce programme n'est relié à aucun réseau réel et ne déclenche aucune action technique. Il illustre une logique de tri, pas une procédure d'exploitation de Covage.

## Utilisation

Python 3.9+ ; aucune dépendance externe.

```bash
python3 triage.py sample_alarms.csv
python3 -m unittest -v test_triage.py
```

Le CSV attend les colonnes `timestamp` (ISO 8601), `alarm_id`, `equipment`, `service`, `severity` (`CRITICAL`, `MAJOR`, `MINOR`) et `state` (`ACTIVE`, `CLEARED`). Le dernier événement horodaté d'une alarme fait foi.

## Pistes d'évolution

Ajouter une fenêtre de corrélation temporelle, un modèle d'impact dépendant des services et une interface de consultation avant toute intégration à un environnement réel.
