# Affectation d'ambulances aux appels d'urgence

Test :Affecter 10 appels d'urgence à 5 ambulances (coordonnées fictives).

## Lancer le code
```
pip install numpy matplotlib
python affectation_ambulances.py
```

## Carte
![Carte](carte_affectation.svg)

## Résultat
| Appel | Priorité | Ambulance | Arrivée (min) |
|---|---|---|---|
| C1 | 1 | A1 | 3,4 |
| C3 | 1 | A3 | 3,4 |
| C8 | 1 | A5 | 3,4 |
| C2 | 2 | A2 | 3,4 |
| C5 | 2 | A4 | 21,5 |
| C7 | 2 | A1 | 37,1 |
| C10 | 2 | A3 | 37,4 |
| C6 | 3 | A2 | 34,7 |
| C4 | 3 | A5 | 44,9 |
| C9 | 3 | A4 | 56,0 |

Temps moyen d'arrivée pour les cas vitaux (priorité 1) : 3,4 min.

## Logique
- Les appels sont triés par priorité (1 = vital, 2 = urgent, 3 = non critique).
- Chaque appel est affecté à l'ambulance qui arrive le plus tôt (attente avant disponibilité + temps de trajet à 40 km/h).
- Une ambulance affectée est indisponible 25 min, puis repart depuis le lieu de l'appel.

## Limites
- Algorithme glouton : décisions locales, pas d'optimisation globale.
- Distance à vol d'oiseau : pas de réseau routier ni de trafic.
- Durée d'intervention fixe ; tous les appels arrivent en même temps.

## Améliorations possibles
- Algorithme hongrois (`scipy.optimize.linear_sum_assignment`) pour minimiser le coût global.
- Temps de trajet réels (OSRM / Google Maps).
- Réaffectation dynamique, types d'ambulances, hôpital de destination.
