[![GitHub Release][releases-shield]][releases]
[![GitHub Activity][commits-shield]][commits]
[![License][license-shield]](LICENSE)
[![hacs][hacs_badge]][hacs]
[![BuyMeCoffee][buymecoffeebadge]][buymecoffee]

![Icon](https://github.com/jmcollin78/solar_optimizer/blob/main/images/icon.png?raw=true)

> ![Tip](https://github.com/jmcollin78/solar_optimizer/blob/main/images/tips.png?raw=true) Cette intégration permet d'optimiser l'utilisation de votre énergie solaire. Elle commande l'allumage et l'extinction de vos équipements dont l'activation est différable dans le temps en fonction de la production et de la consommation électrique courante.

- [Qu'est-ce que Solar Optimizer ?](#quest-ce-que-solar-optimizer-)
- [Comment fonctionne-t-elle ?](#comment-fonctionne-t-elle-)
  - [Anti-cyclage](#anti-cyclage)
  - [Utilisabilité](#utilisabilité)
  - [Priorisation des équipements](#priorisation-des-équipements)
  - [Respecter les changements manuels](#respecter-les-changements-manuels)
  - [Réglage des coûts d'achat et de revente](#réglage-des-coûts-dachat-et-de-revente)
- [Installation](#installation)
  - [Procédure de migration d'une version 2.x vers la 3.x](#procédure-de-migration-dune-version-2x-vers-la-3x)
  - [Installation avec HACS (recommandée)](#installation-avec-hacs-recommandée)
  - [Installation manuelle](#installation-manuelle)
- [La configuration](#la-configuration)
  - [Configurer l'intégration pour la première fois](#configurer-lintégration-pour-la-première-fois)
  - [Configurer les équipements](#configurer-les-équipements)
    - [Configurer un équipement simple (on/off)](#configurer-un-équipement-simple-onoff)
    - [Définir le template d'activation](#définir-le-template-dactivation)
  - [Configurer un équipement avec une puissance variable](#configurer-un-équipement-avec-une-puissance-variable)
    - [Forçage en heures creuses](#forçage-en-heures-creuses)
      - [Conditions de validité](#conditions-de-validité)
  - [Exemples de configurations](#exemples-de-configurations)
    - [Commande d'une recharge de Tesla](#commande-dune-recharge-de-tesla)
    - [Commande d'une climatisation](#commande-dune-climatisation)
    - [Commande du preset d'une climatisation](#commande-du-preset-dune-climatisation)
    - [Commande d'un chauffe-eau](#commande-dun-chauffe-eau)
    - [Commande d'un déshumidificateur](#commande-dun-déshumidificateur)
    - [Commande pour une lampe](#commande-pour-une-lampe)
    - [Commande pour une lampe dimmable](#commande-pour-une-lampe-dimmable)
  - [Configurer l'algorithme en mode avancé](#configurer-lalgorithme-en-mode-avancé)
- [Entités disponibles](#entités-disponibles)
  - [L'appareil "configuration"](#lappareil-configuration)
  - [Les appareils](#les-appareils)
- [La gestion de la priorité](#la-gestion-de-la-priorité)
  - [Le poids de la priorité](#le-poids-de-la-priorité)
  - [La priorité d'un équipement](#la-priorité-dun-équipement)
- [Les évènements](#les-évènements)
- [Les actions](#les-actions)
  - [reset\_on\_time](#reset_on_time)
  - [start\_device](#start_device)
  - [stop\_device](#stop_device)
  - [clear\_override](#clear_override)
- [Créer des modèles de capteur pour votre installation](#créer-des-modèles-de-capteur-pour-votre-installation)
- [Carte Lovelace officielle](#carte-lovelace-officielle)
  - [Informations globales](#informations-globales)
  - [Informations par équipement](#informations-par-équipement)
  - [Statuts des équipements](#statuts-des-équipements)
  - [Informations secondaires](#informations-secondaires)
  - [Barre d'historique d'activation](#barre-dhistorique-dactivation)
  - [Actions disponibles](#actions-disponibles)
  - [Utilisation de la carte officielle](#utilisation-de-la-carte-officielle)
- [Les contributions sont les bienvenues !](#les-contributions-sont-les-bienvenues)

> ![Nouveau](https://github.com/jmcollin78/solar_optimizer/blob/main/images/new-icon.png?raw=true) _*Nouveautés*_
> * **release 3.9.1** :
>   - **Consigne `offpeak_power` imposée pendant le forçage heures creuses** (issue [#231](https://github.com/jmcollin78/solar_optimizer/issues/231)) : lorsque le forçage heures creuses est actif sur un équipement à puissance variable, la consigne `offpeak_power` est désormais appliquée **quel que soit l'état demandé par l'algorithme**. Précédemment (issue #186), la valeur de l'algorithme prévalait dès que sa solution était active ; cette priorité sur la valeur est remplacée. La décision on/off reste inchangée (forçage ou algorithme) ; les limites de durée et la temporisation `duration_power_min` continuent de primer sur le forçage. La valeur est résolue une fois par cycle (si `offpeak_power` est un template, elle peut évoluer d'un cycle à l'autre) et le système ne ré-émet plus la consigne quand la mesure de puissance est indisponible.
> * **release 3.9.0** :
>   - `offpeak_power` : consigne envoyée à un équipement à puissance variable lorsqu'il est forcé en heures creuses ; `power_max` est utilisée par défaut.
>   - `max_on_time_offpeak_min` : durée maximale pendant laquelle tout équipement peut être forcé en heures creuses ; elle ne remplace pas l'objectif de durée minimale quotidienne.
> * **release 3.8.1** :
>   - **Activation forcée minutée** : nouveau sélecteur de durée (1h, 4h, 12h, 24h) à côté du bouton START. Lorsqu'une durée est sélectionnée, l'équipement est allumé en mode MANUEL pour la durée choisie puis s'éteint automatiquement et rend la main à SO. Le timer est persisté entre les redémarrages de HA. Cf. [start\_device](#start_device) et [stop\_device](#stop_device)
> * **release 3.8.0** :
>   - **Clarification des statuts** : nouveau statut `MANUEL` (ambre) lorsqu'un équipement est physiquement actif mais la gestion SO est désactivée. La bordure gauche reflète désormais toujours l'état physique (vert = allumé, gris = éteint), indépendamment de l'état de contrôle SO. Cf. [Statuts des équipements](#statuts-des-équipements)
>   - **Informations secondaires** : nouvelle option `secondary_info` pour afficher des informations personnalisées par équipement via des templates. Cf. [Informations secondaires](#informations-secondaires)
>   - **Blocs fermés par défaut** : tous les blocs équipement sont fermés au premier chargement. L'état ouvert/fermé de chaque bloc est persisté dans le `localStorage` du navigateur.

# Qu'est-ce que Solar Optimizer ?
Cette intégration vous permet de maximiser l'utilisation de votre production solaire. Vous lui déléguez le contrôle des équipements dont l'activation peut être différée (chauffe-eau, pompe de piscine, recharge de véhicule électrique, lave-vaisselle, lave-linge, etc.) ; elle les met en marche lorsque la puissance produite est suffisante.

Elle tente en permanence de minimiser les importations et les exportations d'énergie en démarrant ou en arrêtant les équipements, ou en ajustant leur puissance.

2 types d'équipements sont gérés :
1. les équipements commandés par un switch (ou, plus généralement, par un service) et dont la consommation électrique est fixe et prédéterminée ;
2. les équipements dont la consommation est réglable (Tesla, Robotdyn). En ajustant leur puissance, Solar Optimizer rapproche autant que possible la consommation de la production.

L'idéal est d'avoir au moins un équipement dont la puissance est ajustable dans la liste des équipements gérés par Solar Optimizer.

# Comment fonctionne-t-elle ?
Le fonctionnement est le suivant :
1. À intervalles réguliers (paramétrables), l'algorithme simule des changements d'état des équipements (marche/arrêt ou puissance allouée) et calcule le coût de chaque configuration. En simplifiant, ce coût est égal à `a * puissance_importée + b * puissance_exportée`, où les coefficients `a` et `b` dépendent du prix de l'électricité au moment du calcul.
2. L'algorithme conserve la configuration de coût minimal et en recherche d'autres jusqu'à ce qu'il trouve un minimum.
3. La meilleure configuration est ensuite appliquée.

L'algorithme utilisé est un algorithme de type recuit simulé dont vous trouverez une description ici : https://fr.wikipedia.org/wiki/Recuit_simul%C3%A9

Avant d'appliquer le résultat, Solar Optimizer examine le plan complet. Si au moins un équipement doit être arrêté, il commande les arrêts prévus mais n'allume aucun autre équipement pendant ce cycle, y compris lorsqu'une activation forcée en heures creuses était prévue. Les allumages sont recalculés au cycle habituel suivant depuis les états observés : ils ne sont ni rejoués automatiquement ni soumis à l'attente d'une nouvelle mesure globale. Le remplacement d'une charge par une autre peut donc demander au moins un cycle supplémentaire. `measured_power_entity_id` reste optionnelle et réservée à l'affichage. Cette règle porte sur les transitions marche/arrêt ; une variation de consigne d'un équipement qui reste actif n'est pas considérée comme un allumage ou un arrêt.

## Anti-cyclage
Pour éviter les allumages et extinctions répétés d'un cycle à l'autre, une durée minimale de fonctionnement peut être définie pour chaque équipement avec `duration_min`. Par exemple, un chauffe-eau doit rester allumé au moins une heure pour que son activation soit utile, et la recharge d'une voiture électrique peut devoir durer au moins deux heures.

De même, le paramètre `duration_stop_min` permet de définir une durée minimale d'arrêt.

## Utilisabilité
À chaque équipement configuré est associée une entité de type switch nommée `enable`, qui autorise ou non l'algorithme à utiliser cet équipement. Pour chauffer le ballon d'eau chaude manuellement, par exemple, désactivez ce switch : l'algorithme ignorera alors l'équipement et Solar Optimizer ne le pilotera plus.

Il est également possible de définir une règle de disponibilité pour chaque équipement. Par exemple, si la voiture est chargée à plus de 90 %, l'algorithme peut considérer que l'équipement qui gère sa recharge n'est plus utilisable. Cette règle prend la forme d'un template configurable qui renvoie `True` lorsque l'équipement peut être utilisé.

Si une batterie est configurée dans l'intégration et que le seuil `battery_soc_threshold` est défini, l'équipement ne sera utilisable que si le niveau de charge (SOC) de la batterie est supérieur ou égal à ce seuil.

Une durée maximale d'utilisation quotidienne peut être configurée. Lorsqu'elle est atteinte, l'équipement n'est plus utilisable par l'algorithme, ce qui laisse davantage de puissance aux autres équipements.

Une durée minimale de fonctionnement quotidienne peut être configurée afin de garantir que l’équipement fonctionne pendant une durée minimale. Pour définir les heures creuses, vous pouvez saisir une heure de début (offpeak_time) ou activer le mode entité externe (offpeak_use_entity) et sélectionner une entité (offpeak_entity_id) : seul son état on indique que les heures creuses sont en cours. Définissez ensuite la durée minimale en minutes (min_on_time_per_day_min). Si elle n’est pas atteinte pendant les heures creuses, Solar Optimizer force l’équipement jusqu’à ce qu’elle le soit, jusqu’à ce que la durée maximale applicable soit atteinte (max_on_time_offpeak_min, ou max_on_time_per_day_min par défaut), ou jusqu’à la remise à zéro quotidienne (05:00 par défaut, configurable dans l’intégration). Cela permet, par exemple, de garantir un temps de chauffe ou de recharge suffisant avant le lendemain matin, même si la production solaire n’a pas suffi.

Ces règles permettent à l'algorithme de ne piloter que les équipements réellement utiles à un instant donné. Elles sont réévaluées à chaque cycle.

## Priorisation des équipements
La gestion de la priorité est décrite [ici](#la-gestion-de-la-priorité).

## Respecter les changements manuels
Par défaut, Solar Optimizer pilote les équipements qu'il gère : si un équipement est allumé ou éteint en dehors de lui (à la main, depuis un autre tableau de bord, un assistant vocal, une autre automatisation...), Solar Optimizer le remet dans l'état qu'il a décidé au cycle suivant. Par exemple, un VE qui démarre sa charge quand on le branche est arrêté tant que les conditions ne sont pas réunies. Pour forcer un équipement, utilisez les boutons START/STOP de la [carte](#carte-lovelace-officielle).

Chaque équipement a un switch **Respecter les changements manuels** (`switch.respect_manual_changes_solar_optimizer_<name>`) pour changer ce comportement, pour cet équipement uniquement :
- **Désactivé (par défaut)** : rien ne change, Solar Optimizer se comporte exactement comme dans les versions précédentes.
- **Activé** : un changement manuel de l'équipement est respecté. Par exemple, quelqu'un allume la pompe de la piscine depuis son propre interrupteur pour aller se baigner : Solar Optimizer la laisse allumée au lieu de l'éteindre au cycle suivant. L'équipement est mis en pause (une *reprise en main manuelle*, indiquée par `binary_sensor.solar_optimizer_override_<name>`) jusqu'à ce qu'il revienne à l'état voulu par Solar Optimizer, l'heure de remise à zéro (`raz_time`), la réactivation du switch Enable, l'appel de l'action [clear\_override](#clear_override), ou la désactivation de ce switch.
- Allumer ou éteindre `switch.solar_optimizer_<name>` (le switch **Active**) est par défaut une simple commande, que l'algorithme peut annuler à sa prochaine décision. Cochez **Considérer l'action sur le switch Active comme une reprise en main** dans la configuration de l'équipement pour la respecter aussi comme une reprise en main manuelle.

Ce switch conserve son état après un redémarrage. Pour l'activer, ouvrez la page de l'équipement (**Paramètres > Appareils et services > Solar Optimizer**, puis sélectionnez l'équipement), ou affichez-le dans la carte (voir [Utilisation de la carte officielle](#utilisation-de-la-carte-officielle)).

## Réglage des coûts d'achat et de revente
Le comportement de l'algorithme dépend fortement des valeurs des capteurs de **coût du kWh importé** et de **coût du kWh exporté**. Il calcule le coût théorique de différentes combinaisons d'états (marche/arrêt) et de puissances demandées aux équipements pilotés.

Si ces deux valeurs sont égales, importer 500 W du réseau coûte autant qu'y exporter 500 W. L'algorithme considère donc ces deux situations comme équivalentes, sous réserve de la puissance disponible.

Les valeurs des capteurs de coût d'achat et de revente doivent être réglées comme suit :

1. Si elles sont égales, SO traite de la même manière l'importation et l'exportation : importer 500 W lui « coûte » autant qu'exporter 500 W.
2. Si le coût d'achat est très supérieur au coût de revente, SO minimise les achats, au risque d'exporter davantage d'énergie.
3. Si le coût de revente est très supérieur au coût d'achat, SO minimise les exportations et peut importer davantage, ce qui augmente la facture.

👉 Si vous voulez éviter toute importation depuis le réseau, définissez un coût d'achat très supérieur au coût de revente.
👉 Avec un contrat d'autoconsommation sans revente, l'énergie exportée est perdue. Il peut donc être intéressant de réduire les exportations, quitte à importer un peu plus. Dans ce cas, définissez un coût de revente très supérieur au coût d'achat.

De mon côté, j'utilise les tarifs réels d'achat (qui varient selon le jour et l'heure avec mon contrat Tempo) et le tarif réel de revente, soit 13 centimes par kWh. Lorsque le coût d'achat est faible (heures creuses bleues), je peux importer davantage ; lorsqu'il est élevé (heures pleines rouges), je ne veux aucune importation. Ce réglage correspond à mon contrat de revente à 13 centimes/kWh et peut ne pas convenir à votre situation.

**⚠️ ATTENTION** : les coûts ne doivent pas être nuls !

# Installation

## Procédure de migration d'une version 2.x vers la 3.x
La version 3.0.0 amène une IHM de configuration qui permet d'ajouter facilement des nouveaux équipements à contrôler et de changer facilement leur configuration.

Cette procédure ne s'applique que si vous avez déjà installé et configuré une version 2.x.

L'installation de la v 3.0.0 impose de recréer tous les équipements via l'IHM et de supprimer la configuration du fichier `configuration.yaml`. La procédure à suivre est la suivante, elle doit être suivie scrupuleusement :
1. Si Solar Optimizer apparaît dans **Paramètres > Appareils et services**, supprimez son entrée de configuration.
2. Supprimez la configuration de Solar Optimizer de votre fichier `configuration.yaml`.
3. Dans HACS, recherchez « Solar Optimizer » et installez la version 3.0.0.
4. Dans **Paramètres > Appareils et services**, sélectionnez **Ajouter une intégration**, puis « Solar Optimizer ».
5. La page de configuration des paramètres communs s'affiche ; elle est décrite [ici](#configurer-lintégration-pour-la-première-fois).


## Installation avec HACS (recommandée)

1. Installez [HACS](https://hacs.xyz/). De cette façon, vous obtenez automatiquement les mises à jour.
2. Ajoutez ce dépôt GitHub comme dépôt personnalisé dans les paramètres de HACS.
3. Recherchez « Solar Optimizer » dans HACS et installez-le.
4. Redémarrez Home Assistant.
5. Ajoutez ensuite l'intégration Solar Optimizer depuis la page des intégrations. Une seule instance de Solar Optimizer peut être installée.

## Installation manuelle
Une installation manuelle est possible. Elle n'est pas recommandée et donc elle ne sera pas décrite ici.

# La configuration
## Configurer l'intégration pour la première fois
Lors de l'ajout de l'intégration Solar Optimizer, la page de paramétrage des paramètres communs s'ouvre :

![common configuration page](images/config-common-parameters.png)

Vous devez spécifier :
1. **Une période de rafraîchissement**, en secondes. Plus elle est courte, plus le suivi est précis, mais plus la charge du serveur augmente, car les calculs sollicitent le processeur. Une période de 5 minutes (300 secondes) constitue un bon compromis.
2. Le capteur qui fournit **la consommation nette instantanée** du logement, en watts. Sa valeur doit être négative lorsque la production dépasse la consommation.
3. Le capteur qui fournit **la production photovoltaïque instantanée**, également en watts. Sa valeur doit être positive ou nulle.
4. Un capteur ou un `input_number` indiquant **le coût du kWh importé** (obligatoire, valeur strictement positive).
5. Un capteur ou un `input_number` indiquant **le prix du kWh exporté** (obligatoire, valeur strictement positive). Sans contrat de revente, vous pouvez reprendre le capteur ou la valeur du coût d'importation. N'indiquez pas 0, car cela fausserait l'algorithme.
6. Un capteur ou un `input_number` indiquant **le taux de taxe applicable aux kWh exportés**, en pourcentage (valeur positive ou 0 si vous ne revendez pas d'énergie ou ne connaissez pas ce taux). Cette valeur dépend de votre contrat et n'est pas déterminante pour l'algorithme ; 0 convient donc également.
7. Éventuellement, un capteur indiquant **le niveau de charge de la batterie solaire**, en pourcentage. Si votre installation n'a pas de batterie, laissez ce champ vide.
8. Un capteur indiquant **la puissance nette instantanée de charge de la batterie**, en watts. Sa valeur doit être négative lorsque la batterie charge et positive lorsqu'elle se décharge. Elle est ajoutée à la puissance nette consommée : par exemple, une consommation nette de −1 000 W et une charge de batterie de −500 W donnent un surplus de 1 500 W pour l'algorithme.
9. **L'heure de début de journée**, à laquelle les compteurs d'utilisation des équipements sont remis à zéro. La valeur par défaut est 05:00. Choisissez une heure antérieure à la première production solaire, mais aussi tardive que possible pour permettre les activations nocturnes en heures creuses.


À l'exception du niveau de charge de la batterie, ces informations sont indispensables au fonctionnement de l'algorithme. Les capteurs et les entités `input_number` permettent de réévaluer les valeurs à chaque cycle. Ainsi, le début des heures creuses peut modifier le coût de l'importation et donc l'état des équipements : tout est recalculé dynamiquement à chaque cycle.

## Configurer les équipements
Chaque équipement pilotable doit ensuite être configuré en sélectionnant **Ajouter un équipement** sur la page de l'intégration :

![common configuration page](images/config-add-device.png)

Le menu suivant vous permet de choisir un équipement simple (marche/arrêt) ou un équipement à puissance variable, afin d'adapter sa consommation à la puissance disponible :

![device type](images/config-device-type.png)

### Configurer un équipement simple (on/off)
Un équipement simple est commandé uniquement par une mise en marche ou un arrêt (un switch). Si l'algorithme décide de l'activer, il est mis en marche ; sinon, il est arrêté. Configurez-le comme suit :

![simple device configuration](images/config-simple-device.png)

Vous devez spécifier les attributs suivant :

| attribut                      | valable pour                            | signification                                                                                                                                                                                                                                | exemple                                               | commentaire                                                                                                                                                                                                                                         |
| ----------------------------- | --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`                        | tous                                    | Nom de l'équipement.                                                                                                                                                                                                                         | VMC sous-sol                                          | Ce nom sert à identifier les entités de l'équipement.                                                                                                                                                                                               |
| `entity_id`                   | tous                                    | Identifiant de l'entité à piloter.                                                                                                                                                                                                           | `switch.vmc_sous_sol`                                 | Peut être un `switch`, un `input_boolean`, un `humidifier`, un `climate`, un `fan`, un `select`, un `light` ou un `water_heater`. Si l'entité n'est pas un `switch`, adaptez `activation_service` et `deactivation_service`.                         |
| `device_power` ou `power_max` | tous                                    | Puissance maximale consommée par l'équipement lorsqu'il est allumé, en watts.                                                                                                                                                                | 250                                                   | -                                                                                                                                                                                                                                                   |
| `check_usable_template`       | tous                                    | Template qui renvoie `True` si Solar Optimizer peut utiliser l'équipement.                                                                                                                        | `{{ is_state('cover.porte_garage', 'closed') }}` | Dans cet exemple, Solar Optimizer ne pilotera pas la VMC du sous-sol si la porte du garage est ouverte. Utilisez `{{ True }}` si vous n'avez pas besoin de cette condition. |
| `check_active_template`       | tous                                    | Template qui renvoie `True` si l'équipement est actif. Il est inutile lorsque l'état `on`/`off` reflète directement son activité.                                                                 | `{{ is_state('climate.clim_salon', 'cool') }}` | Dans cet exemple, le climatiseur est considéré comme actif lorsque son état est `cool`. Laissez le champ vide pour les équipements dont l'état `on`/`off` suffit. |
| `duration_min`                | tous                                    | Durée minimale de fonctionnement, en minutes.                                                                                                                                                                                                | 60                                                    | La VMC du sous-sol restera allumée pendant au moins une heure.                                                                                                                                                                                      |
| `duration_stop_min`           | tous                                    | Durée minimale d'arrêt, en minutes. Cette valeur est égale à `duration_min` si elle n'est pas précisée.                                                                                                                                      | 15                                                    | La VMC du sous-sol restera éteinte pendant au moins 15 minutes avant de redémarrer.                                                                                                                                                                |
| `action_mode`                 | tous                                    | Mode d'action utilisé pour allumer ou éteindre l'équipement : `action_call` ou `event` (*).                                                                                                                                                  | `action_call`                                         | `action_call` appelle un service ; `event` émet un événement lorsque l'état doit changer. Voir (*) ci-dessous.                                                                                                                                   |
| `activation_service`          | si `action_mode="action_call"`         | Service à appeler pour activer l'équipement, au format `domaine/service[/paramètre:valeur]`. À adapter si l'équipement n'est pas un switch.                                                                                                   | `switch/turn_on`                                      | Le service `switch/turn_on` est appelé sur l'entité indiquée par `entity_id`.                                                                                                                                                                       |
| `deactivation_service`        | si `action_mode="action_call"`         | Service à appeler pour désactiver l'équipement, au format `domaine/service[/paramètre:valeur]`. À adapter si l'équipement n'est pas un switch.                                                                                                 | `switch/turn_off`                                     | Le service `switch/turn_off` est appelé sur l'entité indiquée par `entity_id`.                                                                                                                                                                     |
| `battery_soc_threshold`       | tous                                    | Niveau minimal de charge de la batterie requis pour que l'équipement soit utilisable, en pourcentage.                                                                                                                                         | 30                                                    | L'équipement ne sera pas utilisé si la batterie solaire est chargée à moins de 30 %. L'entité de niveau de charge doit être configurée dans les paramètres communs. Voir ci-dessus.                                                                   |
| `max_on_time_per_day_min`     | tous                                    | Durée maximale quotidienne de fonctionnement de l'équipement, en minutes. Une fois cette limite atteinte, l'algorithme ne l'utilise plus.                                                                                                    | 10                                                    | L'équipement fonctionnera au maximum 10 minutes par jour.                                                                                                                                                                                          |
| `min_on_time_per_day_min`     | tous                                    | Durée minimale quotidienne de fonctionnement de l'équipement, en minutes. Si elle n'est pas atteinte au début des heures creuses, l'équipement est activé selon les limites quotidiennes.                                                      | 5                                                     | L'équipement fonctionnera au moins 5 minutes par jour, pendant la production solaire ou les heures creuses.                                                                                                                                         |
| `measured_power_entity_id`    | tous (optionnel)                        | Un capteur qui mesure la puissance réellement consommée par l'équipement, en W ou kW (ex : prise connectée)                                                                                                                                  | sensor.lave_linge_puissance                           | Affichage seulement : la carte montre la puissance mesurée dans la barre et le graphique de puissance, avec la puissance configurée en pointillés. L'algorithme continue d'utiliser `power_max` comme budget.                                       |
| `active_switch_is_override`   | tous (optionnel, décoché par défaut)    | Seulement si le switch **Respecter les changements manuels** est activé : allumer ou éteindre `switch.solar_optimizer_<name>` est respecté comme une reprise en main manuelle.                                                               | coché                                                 | Décoché : le switch Active est une simple commande que l'algorithme peut annuler. Un changement fait sur l'équipement lui-même est toujours respecté.                                                                                               |
| `offpeak_time`                | tous                                    | L'heure de début des heures creuses au format hh:mm. Utilisée lorsque le mode capteur externe est désactivé.                                                                                                                                 | 22:00                                                 | L'équipement pourra être allumé à partir de 22h00 si sa durée minimale n'a pas été atteinte                                                                                                                                                         |
| `offpeak_use_entity`          | tous (optionnel, décoché par défaut)    | Utiliser une entité booléenne externe à la place de l'horaire pour détecter les heures creuses.                                                                                                                                              | coché                                                 | Lorsque l'option est activée, l'état `on` indique les heures creuses. Les états `off`, `unknown` ou `unavailable` ne déclenchent pas le forçage et ne provoquent pas de repli sur l'horaire.                                                         |
| `offpeak_entity_id`           | lorsque `offpeak_use_entity` est activé | Une entité `binary_sensor`, `input_boolean` ou `switch` qui indique l'état des heures creuses.                                                                                                                                               | `binary_sensor.zlinky_offpeak`                       | L'entité doit être à l'état `on` pour déclencher le forçage. Un changement d'état déclenche un nouveau cycle d'optimisation.                                                                                                                       |

Par défaut, Solar Optimizer utilise `offpeak_time`. Pour utiliser les données TIC de Lixee/ZLinky, activez `offpeak_use_entity` et sélectionnez une entité booléenne à l'état `on` pendant les heures creuses. Les états `off`, `unknown` ou `unavailable` ne déclenchent pas le forçage. Décocher `offpeak_use_entity` conserve l'entité sélectionnée dans la configuration : elle est ignorée en mode horaire et pourra être réutilisée si vous réactivez l'option. Solar Optimizer ne décode pas directement les données ZLinky ; créez d'abord un capteur binaire Template Home Assistant comme expliqué ci-dessous.

#### Créer un capteur binaire HC à partir du ZLinky

Dans Home Assistant, allez dans **Paramètres > Appareils et services > Assistants > Créer un assistant > Template > Capteur binaire**. Créez un capteur binaire pour votre contrat et renseignez les deux champs **État** et **Disponibilité** avec les formules ci-dessous. Sélectionnez manuellement l'appareil LiXee dans le champ **Appareil** si ce sélecteur est disponible. `sensor.zlinky_ptec` et les valeurs PTEC ci-dessous sont des exemples : adaptez l'identifiant à votre entité TIC et les valeurs aux états réellement exposés par votre ZLinky et à votre contrat.

Pour un contrat HP/HC :

**État :**

```jinja
{% set ptec = states('sensor.zlinky_ptec') | upper %}
{{ ptec == 'HC..' }}
```

**Disponibilité :**

```jinja
{% set ptec = states('sensor.zlinky_ptec') | upper %}
{{ ptec in ['HC..', 'HP..'] }}
```

Pour Tempo (`HCJB`, `HCJW` et `HCJR` indiquent les heures creuses ; les variantes `HP` indiquent les heures pleines), créez un capteur binaire distinct avec les deux formules suivantes :

**État :**

```jinja
{% set ptec = states('sensor.zlinky_ptec') | upper %}
{{ ptec in ['HCJB', 'HCJW', 'HCJR'] }}
```

**Disponibilité :**

```jinja
{% set ptec = states('sensor.zlinky_ptec') | upper %}
{{ ptec in ['HCJB', 'HPJB', 'HCJW', 'HPJW', 'HCJR', 'HPJR'] }}
```

Si votre ZLinky expose `LTARF` plutôt que `PTEC`, ses libellés peuvent différer : adaptez les exemples aux valeurs réellement observées dans votre entité. La disponibilité rend le capteur indisponible en cas d'état TIC inattendu, au lieu de le traiter à tort comme des heures pleines. Sélectionnez ensuite ce capteur binaire dans `offpeak_entity_id`. Voir la [documentation LiXee du ZLinky](https://github.com/fairecasoimeme/Zlinky_TIC#subscription-optarif-values) et la [documentation des helpers Template](https://www.home-assistant.io/integrations/template/).

### Définir le template d'activation

Le champ `check_active_template` indique à Solar Optimizer si l'équipement est effectivement actif. Laissez-le vide lorsque l'état `on` / `off` de l'entité représente directement son activité. Sinon, renseignez un template qui retourne `True` pour le mode actif configuré.

Dans les formulaires de configuration de Home Assistant, les champs `check_usable_template` et `check_active_template` utilisent l'éditeur de template natif, avec saisie multiligne et autocomplétion.

| Domaine                                                 | Valeur recommandée pour `check_active_template`                                                                                                                     |
| ------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `switch`, `input_boolean`, `light`, `humidifier`, `fan` | Laisser vide si l'état `on` signifie que l'équipement est actif.                                                                                                    |
| `climate` avec un mode HVAC                             | `{{ is_state('climate.mon_appareil', 'heat') }}` ou le mode choisi, par exemple `cool`.                                                                             |
| `climate` avec un preset                                | `{{ is_state_attr('climate.mon_appareil', 'preset_mode', 'boost') }}` ou le preset choisi.                                                                          |
| `water_heater`                                          | `{{ is_state('water_heater.mon_chauffe_eau', 'eco') }}` ou le mode d'activation choisi. Les modes disponibles dépendent de l'intégration.                             |
| `select`                                                | `{{ is_state('select.mon_appareil', 'option_active') }}` avec l'option sélectionnée comme état actif.                                                               |
| `button`                                                | Utiliser l'entité qui reflète l'activité réelle, par exemple `{{ is_state('binary_sensor.mon_appareil_actif', 'on') }}`. Un bouton n'a pas d'état actif persistant. |

## Configurer un équipement avec une puissance variable
Ce type d'équipement permet de moduler sa consommation en fonction de la production solaire et des décisions de l'algorithme. Il joue le rôle d'un routeur solaire logiciel et peut, par exemple, moduler la recharge d'une voiture électrique pour n'utiliser que le surplus de production.

### Forçage en heures creuses

- **`max_on_time_offpeak_min`** — Disponible pour tous les équipements. Cette durée optionnelle, exprimée en minutes, limite le temps de fonctionnement **forcé** pendant les heures creuses lorsque la durée minimale quotidienne n'est pas encore atteinte. Elle peut être un nombre ou un template ; si elle est vide, Solar Optimizer utilise `max_on_time_per_day_min`. Elle ne remplace pas `min_on_time_per_day_min`, qui reste l'objectif à atteindre : elle constitue uniquement une limite de sécurité. Sa valeur doit être positive ou nulle, ne pas dépasser le maximum quotidien et ne pas être inférieure à la durée minimale quotidienne lorsque celle-ci est positive.
- **`offpeak_power`** — Disponible uniquement pour les équipements à puissance variable. Cette consigne, sous forme de nombre ou de template, est envoyée explicitement lorsque Solar Optimizer force l'activation pendant les heures creuses. Elle est notamment utile lorsque l'équipement remet sa puissance à zéro après une extinction. Si elle est vide, Solar Optimizer envoie `power_max`. Sa valeur doit être strictement positive, comprise entre `power_min` et `power_max`, et alignée sur `power_step`. Les équipements on/off n'exposent ni n'utilisent ce réglage.

Lorsque le forçage heures creuses est effectif, l'équipement reste actif ou est activé avec cette consigne, quel que soit le niveau de puissance demandé par l'algorithme (issue #231, qui remplace la priorité de la valeur de l'algorithme introduite par l'issue #186). Le recuit tient compte du forçage comme d'une contrainte : un équipement déjà actif ne peut pas être choisi pour un arrêt simulé. Une activation forcée d'un équipement inactif est toutefois reportée au cycle suivant si le plan comporte un arrêt. À chaque cycle, les logs de niveau `debug` indiquent la consigne heures creuses imposée et, si `offpeak_power` n'est pas configurée, le repli sur `power_max`, ou une décision « non applicable » avec les indicateurs `forcing` et `can_change_power`.

#### Conditions de validité

| Paramètre                 | Conditions                                                                                                                                                                                                                                                     |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `max_on_time_offpeak_min` | Disponible pour tous les équipements. La valeur résolue doit être numérique et finie, supérieure ou égale à `0`, inférieure ou égale à `max_on_time_per_day_min`, et supérieure ou égale à `min_on_time_per_day_min` lorsque cette dernière est positive.      |
| `offpeak_power`           | Disponible uniquement pour les équipements à puissance variable. La valeur résolue doit être numérique et finie, strictement supérieure à `0`, comprise entre `power_min` et `power_max`, et correspondre à un palier de `power_step` à partir de `power_min`. |

Lorsqu'un template est utilisé, Solar Optimizer valide sa valeur actuelle à l'enregistrement lorsque cela est possible, puis la contrôle de nouveau à chaque utilisation.

Tous les paramètres décrits [ici](#configurer-un-équipement-simple-onoff) s'appliquent ; ajoutez-y les paramètres suivants :

| attribut                      | valable pour                    | signification                                                 | exemple                                                  | commentaire                                                                                                                                                                                                                                                                                                                                                                                        |
| ----------------------------- | ------------------------------- | ------------------------------------------------------------- | -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `power_entity_id`             | équipement à puissance variable | Identifiant de l'entité qui gère les niveaux de puissance.    | `number.tesla_charging_amps`                             | Le changement de puissance se fait en appelant `change_power_service` sur cette entité. Elle peut être un `number`, un `input_number`, un `fan` ou un `light`. Si ce n'est pas un `number`, adaptez `change_power_service`.                                                                                                                                  |
| `power_min`                   | équipement à puissance variable | La puissance minimale de l'équipement, en watts               | 100                                                      | Si la consigne passe sous cette valeur, l'équipement est arrêté par l'appel du `deactivation_service`. Avec `power_max`, ce paramètre définit la plage de réglage de la puissance.                                                                                                                                                          |
| `power_step`                  | équipement à puissance variable | Le pas de réglage de la puissance, en watts                   | 10                                                       | Pour une voiture, utilisez 230 (230 V × 1 A).<br/>Pour une entité `light`, utilisez `power_max / 255`.<br/>Pour une entité `fan`, utilisez `power_max / 100`.                                                                                                                                                                                                 |
| `change_power_service`        | équipement à puissance variable | Service à appeler pour modifier la puissance.                | `number/set_value`<br/>ou<br/>`light/turn_on/brightness` | Pour une entité de puissance `fan` ou `light`, indiquez l'attribut à régler, généralement `percentage` ou `brightness`.                                                                                                                                                                                                                                                                               |
| `convert_power_divide_factor` | équipement à puissance variable | Diviseur utilisé pour convertir la puissance dans l'unité attendue | 50                                                 | Dans cet exemple, le service `number/set_value` reçoit la consigne de puissance divisée par 50. Pour une Tesla en triphasé, utilisez 690 (230 V × 3) afin de convertir les watts en ampères ; en monophasé, utilisez 230. Pour une entité `light` ou `fan`, utilisez la même valeur que pour `power_step`. |

## Exemples de configurations
Les exemples ci-dessus sont à adapter à votre cas.

### Commande d'une recharge de Tesla
Pour commander la recharge d'une voiture de type Tesla avec modulation de l'intensité de charge, si la batterie solaire est chargée à 50%, en tri-phasé avec recharge en heures creuses à partir de 23h00, voici les paramètres :

```yaml
  name: "Recharge Tesla"
  entity_id: "switch.tesla_charger"
  # 3 x 230 v
  power_min: 690
  # 18 x 230 v
  power_max: 4140
  power_step: 690
  check_usable_template: "{{ is_state('input_select.charge_mode', 'Solaire') and is_state('binary_sensor.tesla_wall_connector_vehicle_connected', 'on') and is_state('binary_sensor.tesla_charger', 'on') and states('sensor.tesla_battery') | float(100) < states('number.tesla_charge_limit') | float(90) }}"
  # 2 heures
  duration_min: 120
  # 15 min stop
  duration_stop_min: 15
  # Power management
  power_entity_id: "number.tesla_charging_amps"
  # 5 min
  duration_power_min: 5
  action_mode: "action_call"
  activation_service: "switch/turn_on"
  deactivation_service: "switch/turn_off"
  change_power_service: "number/set_value"
  convert_power_divide_factor: 690
  battery_soc_threshold: 50
  min_on_time_per_day_min: 300
  offpeak_time: "23:00"
```

En monophasé, remplacez les 690 par des 230. Vous devez adapter, la puissance maximale et le `check_usable_template` au minimum.

### Commande d'une climatisation
Pour allumer une climatisation si la température est supérieure à 27° :
```yaml
    name: "Climatisation salon"
    entity_id: "climate.clim_salon"
    device_power: 1500
    check_usable_template: "{{ states('sensor.temperature_salon') | float(0) > 27 }}"
    check_active_template: "{{ is_state('climate.vtherm', 'cool') }}"
    # 1 h minimum
    duration_min: 60
    action_mode: "action_call"
    activation_service: "climate/set_hvac_mode/hvac_mode:cool"
    deactivation_service: "climate/set_hvac_mode/hvac_mode:off"
```

### Commande du preset d'une climatisation
Pour changer le preset d'une climatisation si la température est supérieure à 27° :

```yaml
    name: "Climatisation salon"
    entity_id: "climate.clim_salon"
    device_power: 1500
    check_usable_template: "{{ states('sensor.temperature_salon') | float(0) > 27 }}"
    check_active_template: "{{ is_state_attr('climate.clim_salon', 'preset_mode', 'boost') }}"
    # 1 h minimum
    duration_min: 60
    action_mode: "action_call"
    activation_service: "climate/set_preset_mode/preset_mode:boost"
    deactivation_service: "climate/set_preset_mode/preset_mode:eco"
```

  ### Commande d'un chauffe-eau
  Pour commander le mode de fonctionnement d'un chauffe-eau :

  ```yaml
    name: "Chauffe-eau"
    entity_id: "water_heater.ballon_eau_chaude"
    device_power: 1500
    check_usable_template: "{{ True }}"
    check_active_template: "{{ is_state('water_heater.ballon_eau_chaude', 'eco') }}"
    duration_min: 60
    action_mode: "action_call"
    activation_service: "water_heater/set_operation_mode/operation_mode:eco"
    deactivation_service: "water_heater/set_operation_mode/operation_mode:off"
  ```

  Les modes `eco` et `off` sont indicatifs. Les modes disponibles dépendent de l'intégration Home Assistant qui fournit l'entité de chauffe-eau.

### Commande d'un déshumidificateur
Pour allumer un déshumidificateur si l'humidité dépasse un seuil pendant au moins une heure par jour, avec possibilité de l'activer en heures creuses :

```yaml
  name: "Déshumidificateur de la pièce musique"
  entity_id: "humidifier.humidifier_musique"
  device_power: 250
  # 1 h
  duration_min: 60
  duration_stop_min: 30
  check_usable_template: "{{ states('sensor.humidite_musique') | float(50) > 55 }}"
  action_mode: "action_call"
  activation_service: "humidifier/turn_on"
  deactivation_service: "humidifier/turn_off"
  max_on_time_per_day_min: 180
  min_on_time_per_day_min: 60
  offpeak_time: "02:00"
```

### Commande pour une lampe
Pour allumer une lampe témoin de production disponible:

```yaml
  name: "Eclairage"
  entity_id: "light.lampe_temoin_production"
  device_power: 100
  check_usable_template: "{{ True }}"
  action_mode: "action_call"
  activation_service: "light/turn_on"
  deactivation_service: "light/turn_off"
  offpeak_time: "02:00"
```

### Commande pour une lampe dimmable
Pour allumer une lampe témoin de production disponible:
```yaml
  name: "Eclairage dimmable"
  entity_id: "light.shelly_dimmer"
  power_min: 10
  power_max: 100
  # power_max / 255
  power_step: 0.4
  check_usable_template: "{{ True }}"
  power_entity_id: "light.shelly_dimmer"
  # 5 min
  duration_power_min: 5
  action_mode: "action_call"
  activation_service: "light/turn_on/brightness:0"
  deactivation_service: "light/turn_off"
  change_power_service: "light/turn_on/brightness"
  # même valeur que power_step
  convert_power_divide_factor: 0.4
  offpeak_time: "02:00"
```

## Configurer l'algorithme en mode avancé
La configuration avancée permet de modifier les paramètres de l'algorithme. Il est déconseillé d'y toucher, sauf besoin particulier. L'algorithme utilise le recuit simulé pour rechercher des configurations optimales (combinaisons d'états marche/arrêt) en évaluant une fonction de coût à chaque itération.

À chaque itération, l'algorithme modifie aléatoirement l'état de certains équipements et évalue le coût obtenu. Il conserve une solution si elle est meilleure que la précédente ; si elle est moins bonne, il peut tout de même la conserver selon un paramètre de « température ». Cette température diminue progressivement, ce qui permet à l'algorithme de converger vers une solution quasi optimale.

Pour utiliser la configuration avancée, vous devez :

- ajouter la ligne suivante dans votre `configuration.yaml`:

  ```solar_optimizer: !include solar_optimizer.yaml```

- Créez également un fichier `solar_optimizer.yaml` au même niveau que `configuration.yaml`, contenant les paramètres suivants :

```yaml
algorithm:
  initial_temp: 1000
  min_temp: 0.1
  cooling_factor: 0.95
  max_iteration_number: 1000
```

Les paramètres ont le rôle suivant :
- `initial_temp` : température initiale. Dans les premières itérations, des augmentations du coût allant jusqu'à 1 000 peuvent être acceptées. Augmentez cette valeur si vos équipements consomment beaucoup ; réduisez-la s'ils consomment peu.
- `min_temp` : température minimale. En fin de recherche, seules de faibles variations de coût (0,1) sont acceptées. Il est déconseillé de modifier ce paramètre.
- `cooling_factor` : facteur de refroidissement appliqué à chaque itération. La valeur 0,95 assure une diminution progressive. Une valeur plus faible accélère la convergence, au risque de réduire la qualité de la solution. Une valeur plus élevée (strictement inférieure à 1) augmente le temps de calcul, mais peut améliorer la solution.
- `max_iteration_number` : nombre maximal d'itérations. Une valeur plus faible réduit le temps de calcul, mais peut dégrader la solution si l'algorithme n'a pas trouvé de solution stable.

Les valeurs par défaut conviennent à des configurations avec une vingtaine d'équipements (donc avec beaucoup de possibilités). Si vous n'avez que quelques équipements, disons moins de 5, et pas d'équipements avec une puissance variable, vous pourriez utiliser ce jeu de paramètres (non testés) :

```yaml
algorithm:
  initial_temp: 1000
  min_temp: 0.1
  cooling_factor: 0.90
  max_iteration_number: 300
```

Vous ne devriez pas constater de différence dans la qualité des solutions trouvées mais l'algorithme ira plus vite et sera beaucoup moins gourmand en ressources CPU.
Tout changement dans la configuration avancée nécessite un arrêt / relance de l'intégration (ou de Home Assistant) pour être pris en compte.

# Entités disponibles
## L'appareil "configuration"
Une fois l'intégration correctement configurée, un appareil nommé « configuration » est créé. Il contient plusieurs entités :
1. un capteur nommé `total_power`, qui correspond à la puissance totale de tous les équipements pilotés par Solar Optimizer ;
2. un capteur nommé `best_objective`, qui indique la valeur de la fonction de coût (voir le fonctionnement de l'algorithme). Plus elle est faible, meilleure est la solution ;
3. un capteur nommé `power_production`, qui indique la dernière valeur de production solaire lissée prise en compte (si cette option est activée) ;
4. un capteur nommé `power_production_brut`, qui indique la dernière valeur de production solaire brute prise en compte ;
5. une liste de choix nommée `priority weight`, qui définit le poids de la gestion des priorités par rapport à l'optimisation de la consommation solaire. Voir [la gestion des priorités](#la-gestion-de-la-priorité).

![Configuration entités](images/entities-configuration.png)

La reconfiguration de cet appareil permet de configurer Solar Optimizer.

## Les appareils

1. un switch nommé `switch.enable_solar_optimizer_<name>`. Lorsqu'il est désactivé, l'algorithme ignore cet équipement. Cela permet de l'exclure temporairement sans modifier la configuration. Ce switch comporte des attributs supplémentaires qui exposent l'état interne de l'équipement selon l'algorithme ;
2. un capteur nommé `sensor.on_time_today_solar_optimizer_<name>`, qui indique la durée de fonctionnement depuis la dernière remise à zéro (voir `raz_time`) ;
3. un switch nommé `switch.solar_optimizer_<name>`, qui reflète l'état demandé par Solar Optimizer ;
4. une liste de choix nommée « Priority », qui définit le niveau de priorité de l'équipement. Les valeurs vont de « Very low » à « Very high ». Voir [la gestion des priorités](#la-gestion-de-la-priorité) ;
5. un binary_sensor nommé `binary_sensor.solar_optimizer_override_<name>` (utilisé seulement si **Respecter les changements manuels** est activé, cf. 6) qui est "On" lorsqu'une **reprise en main manuelle** est active : l'équipement a été allumé ou éteint en dehors de Solar Optimizer (à la main ou par une autre automatisation ; depuis le switch de la carte seulement si **Considérer l'action sur le switch Active comme une reprise en main** est coché). Tant qu'elle est active, l'algorithme laisse l'équipement tel quel au lieu d'annuler le changement au cycle suivant. Attributs : `override_since` et `override_baseline_state` (l'état demandé par Solar Optimizer avant la reprise en main). Elle est levée quand l'équipement revient à l'état demandé par Solar Optimizer, à `raz_time`, quand le switch Enable est réactivé, ou avec l'action [clear\_override](#clear_override). Les actions de Solar Optimizer sont attribuées dans le journal : le changement de l'équipement indique Solar Optimizer comme origine, avec l'action et le service configuré (ex : "a allumé Pompe piscine (switch.turn_on)").
6. un switch nommé `switch.respect_manual_changes_solar_optimizer_<name>` (**Respecter les changements manuels**), **désactivé par défaut**. Désactivé : Solar Optimizer remet l'équipement dans l'état qu'il a décidé au cycle suivant, même s'il a été changé à la main (ex : un VE qui démarre sa charge quand on le branche est arrêté tant que les conditions ne sont pas réunies) ; utilisez les boutons START/STOP de la carte pour forcer. Activé : un changement de l'équipement fait n'importe où (son propre switch, un tableau de bord, un assistant vocal, le bouton physique) est respecté comme une reprise en main manuelle (cf. 5). Un changement de `switch.solar_optimizer_<name>` n'est respecté que si **Considérer l'action sur le switch Active comme une reprise en main** est coché dans la configuration de l'équipement ; sinon c'est une simple commande que l'algorithme peut annuler. Le désactiver lève une reprise en main en cours.

![Simple appareil entités](images/entities-simple-device.png)

Le switch `switch.solar_optimizer_<name>` possède également des attributs consultables dans **Outils de développement > États** :

![Configuration entités](images/entities-attributes.png)

1. `is_enabled` : true si l'appareil est autorisé par l'utilisateur dans le calcul,
2. `is_active` : true si l'appareil est actif,
3. `is_usable` : true si l'appareil peut être utilisé par l'algorithme,
4. `can_change_power` : true si la puissance peut être adaptée,
5. `current_power` : la puissance courante de l'appareil,
5. `measured_power_entity_id` : le capteur de puissance mesurée s'il est configuré (utilisé par la carte uniquement),
6. `requested_power` : la puissance demandée par Solar Optimizer,
7. `duration_sec` : la durée d'allumage en secondes,
8. `duration_power_sec` : la durée d'un changement de puissance en secondes,
9. `next_date_available` : à quelle date et heure l'équipement sera de nouveau disponible pour l'algorithme,
10. `next_date_available_power` : à quelle date et heure le changement de puissance de l'équipement sera de nouveau disponible pour un changement,
11. `battery_soc_threshold` : l'état de charge minimal de la batterie solaire pour que l'équipement soit utilisable par l'algorithme,
12. `battery_soc` : l'état de charge courant de la batterie solaire.

# La gestion de la priorité
D'un point de vue de l'utilisateur vous devez fournir 2 valeurs :
1. Le poids de la priorité (`priority weight`) par rapport à l'optimisation de la consommation solaire. Ces objectifs peuvent être contradictoires : privilégier certains équipements peut réduire l'efficacité de l'optimisation. Ce réglage est disponible sous forme d'entité `select` dans l'appareil « Configuration ».
2. La priorité de chaque équipement, choisie parmi cinq niveaux allant de « Very low » à « Very high ». Plus la priorité est élevée, plus l'algorithme est susceptible d'activer l'équipement. Ce réglage est disponible sous forme d'entité `select` dans l'appareil correspondant.

## Le poids de la priorité

![poids de la priorité](images/entity-priority-weight.png)

Plus cette valeur est élevée, plus l'algorithme tient compte des priorités au détriment de l'optimisation. La valeur `None` désactive entièrement la gestion des priorités et maximise l'optimisation de la consommation solaire.

## La priorité d'un équipement

![priorité](images/entities-priority.png)

Plus la priorité d'un équipement est élevée, plus l'algorithme le privilégie par rapport aux équipements moins prioritaires.

> ![Nouveau](images/tips.png) _*Notes*_
> 1. Privilégier certains équipements peut réduire l'efficacité de l'optimisation de la consommation solaire. Il est donc normal qu'une partie du surplus ne soit pas utilisée lorsque les priorités sont activées. Vous pouvez régler l'influence des priorités à l'aide du [poids de la priorité](#le-poids-de-la-priorité).
> 2. La priorité n'est pas absolue : un équipement moins prioritaire peut être activé alors qu'un équipement plus prioritaire ne l'est pas. Cela dépend notamment de la consommation de chaque équipement, de la puissance disponible et des durées minimales de fonctionnement. Si cela se produit trop souvent, ajustez la priorité des équipements ou le poids de la priorité dans l'algorithme.

# Les évènements
Solar Optimizer produit des évènements à chaque allumage ou extinction d'un appareil. Cela vous permet de capter ces évènements dans une automatisation par exemple.

`solar_optimizer_state_change_event` : lorsqu'un équipement change d'état. Le contenu du message est alors le suivant :
```
event_type: solar_optimizer_state_change_event
data:
  action_type: [Activate | Deactivate],
  requested_power: <la nouvelle puissance demandée si disponible>,
  current_power: <la puissance demandée si disponible>,
  entity_id: <l'entity_id de l'appareil commandé>,
```

`solar_optimizer_change_power_event` : lorsqu'un équipement change de puissance. Le contenu du message est alors le suivant :
```
event_type: solar_optimizer_change_power_event
data:
  action_type: [ChangePower],
  requested_power: <la nouvelle puissance demandée si disponible>,
  current_power: <la puissance demandée si disponible>,
  entity_id: <l'entity_id de l'appareil commandé>,
```

`solar_optimizer_enable_state_change_event` : lorsque le switch `enable` d'un équipement change d'état. Le contenu du message est alors le suivant :
```
event_type: solar_optimizer_enable_state_change_event
data:
  device_unique_id: prise_vmc_garage
  is_enabled: false
  is_active: true
  is_usable: false
  is_waiting: true
```

Vous pouvez consulter les événements reçus et leur contenu dans **Outils de développement > Événements**. Indiquez le nom de l'événement à écouter :

![écoute d'évènements](images/event-listening.png)

Un exemple d'automatisation qui écoute les évènements :

```yaml
alias: Gestion des events de Solar Optimizer
description: Signale les changements d'état de Solar Optimizer
mode: parallel
max: 50
triggers:
  - event_type: solar_optimizer_change_power_event
    id: power_event
    trigger: event
  - event_type: solar_optimizer_state_change_event
    id: state_change
    trigger: event
conditions: []
actions:
  - choose:
      - conditions:
          - condition: trigger
            id: power_event
        sequence:
          - data:
              message: >-
                {{ trigger.event.data.action_type }} pour entité {{
                trigger.event.data.entity_id}}     avec requested_power {{
                trigger.event.data.requested_power }}. (current_power is {{
                trigger.event.data.current_power }})
              title: ChangePower Event de Solar Optimizer
            enabled: false
            action: persistent_notification.create
          - if:
              - condition: template
                value_template: >-
                  {{ trigger.event.data.entity_id == switch.cloucloute_charger
                  }}
            then:
              - data:
                  message: On demande a changer la puissance de Cloucloute
                  title: Changement de puissance
                  notification_id: cloucloute-power-change
                action: persistent_notification.create
              - data:
                  value: >-
                    {{ (trigger.event.data.requested_power | float(0) / 660) |
                    round(0) }}
                target:
                  entity_id: number.cloucloute_charging_amps
                action: number.set_value
      - conditions:
          - condition: trigger
            id: state_change
        sequence:
          - data:
              message: >-
                {{ trigger.event.data.action_type }} pour entité {{
                trigger.event.data.entity_id}}     avec requested_power {{
                trigger.event.data.requested_power }}. (current_power is {{
                trigger.event.data.current_power }})
              title: StateChange Event de Solar Optimizer
            action: persistent_notification.create
```
# Les actions

Solar Optimizer propose des actions permettant d'interagir avec l'intégration. Elles sont accessibles dans **Outils de développement > Actions** et peuvent également être utilisées dans des automatisations.

## reset_on_time
Cette action permet de remettre à zéro le temps d'allumage d'un équipement.
Pour l'utiliser, ouvrez **Outils de développement > Actions**, recherchez « Solar Optimizer », puis sélectionnez l'action `reset_on_time`.
Sélectionnez-la, choisissez le ou les appareils concernés, puis cliquez sur **Exécuter l'action**.

Vous devez obtenir quelque-chose comme ça :

![action reset_on_time](images/run-action-reset-on-time.png)

En mode yaml vous devez obtenir ça :

```yaml
action: solar_optimizer.reset_on_time
target:
  device_id: 825afe5fcee088d82d024f5f925cdb3e
data: {}
```

Après avoir lancé l'action, le temps d'allumage est remis à 0 ce qui peut autoriser l'algorithme a reprendre l'appareil en considération.

## start_device

Cette action force l'activation d'un équipement pour une durée déterminée (ou sans limite si aucune durée n'est précisée).

Comportement :
- L'entité `enable` du managed device est mise sur `false` (SO ne contrôle plus l'équipement).
- L'équipement est physiquement allumé.
- Le badge de statut passe à **MANUEL**.
- Un timer est démarré et persisté : si HA redémarre, le timer reprend avec la durée restante.
- À l'expiration du timer, l'équipement est éteint et SO reprend le contrôle (`enable = true`).

| Paramètre   | Obligatoire | Description                                                                                   |
| ----------- | ----------- | --------------------------------------------------------------------------------------------- |
| `device_id` | Oui         | L'identifiant unique du managed device (la partie après `switch.solar_optimizer_`)            |
| `duration`  | Non         | Durée de l'activation en heures (1, 4, 12 ou 24). Si absent : activation sans limite de temps |

En mode YAML :
```yaml
action: solar_optimizer.start_device
data:
  device_id: lave_linge
  duration: 4
```

## stop_device

Cette action stoppe l'activation forcée d'un équipement. Elle annule le timer en cours et éteint l'équipement.

> **Note** : `stop_device` n'est pas symétrique de `start_device` sur le bouton Enable : éteindre le device ne remet pas `enable` à `true`. C'est voulu — l'utilisateur doit réactiver SO manuellement si besoin.

| Paramètre   | Obligatoire | Description                                                                        |
| ----------- | ----------- | ---------------------------------------------------------------------------------- |
| `device_id` | Oui         | L'identifiant unique du managed device (la partie après `switch.solar_optimizer_`) |

En mode YAML :
```yaml
action: solar_optimizer.stop_device
data:
  device_id: lave_linge
```

## clear_override

Cette action lève une reprise en main manuelle en cours (cf. `binary_sensor.solar_optimizer_override_<name>` dans [Les appareils](#les-appareils)) et rend immédiatement la main à Solar Optimizer, sans attendre `raz_time` ni le retour de l'équipement à l'état demandé.

| Paramètre   | Obligatoire | Description                                                                        |
| ----------- | ----------- | ---------------------------------------------------------------------------------- |
| `device_id` | Oui         | L'identifiant unique du managed device (la partie après `switch.solar_optimizer_`) |

En mode YAML :
```yaml
action: solar_optimizer.clear_override
data:
  device_id: lave_linge
```


# Créer des modèles de capteur pour votre installation
Votre installation peut nécessiter de créer des capteurs spécifiques qui doivent être configurer [ici](README-fr.md#configurer-lintégration-pour-la-première-fois). Les règles sur ces capteurs sont importantes et doivent être scrupuleusement respectées pour un bon fonctionnement de Solar Optimizer.
Voici mes templates de capteurs (valable pour une installation Enphase uniquement):

Fichier `configuration.yaml` :
```
template: !include templates.yaml
```

Fichier `templates.yaml` :
```
- sensor:
    - name: "Total puissance produite instantanée (W)"
      icon: mdi:solar-power-variant
      unique_id: total_power_produite_w
      device_class: power
      unit_of_measurement: "W"
      state_class: measurement
      state: >
        {% set power = [states('sensor.envoy_xxxxx_current_power_production') | float(default=0), 0] | max %}
        {{ power | round(2) }}
      availability: "{{ is_number(states('sensor.envoy_xxxxx_current_power_production')) }}"
    - name: "Total puissance consommée net instantanée (W)"
      unique_id: total_power_consommee_net_w
      unit_of_measurement: "W"
      device_class: power
      state_class: measurement
      state: >
        {%- set power_net = states('sensor.envoy_xxxxx_current_net_power_consumption') | float(default=0) -%}
        {{ power_net }}
      availability: "{{ is_number(states('sensor.envoy_xxxxx_current_net_power_consumption')) }}"
```

A adapter à votre cas bien sûr.

# Carte Lovelace officielle
L'intégration distribue une carte officielle native pour piloter et visualiser de façon centralisée tous vos appareils gérés par le planificateur `Solar Optimizer`. La carte se configure automatiquement en scannant toutes les entités `solar_optimizer_*` : aucun paramètre YAML supplémentaire n'est requis.

Cette carte s'adapte automatiquement à votre thème Home Assistant.

![Solar Optiizer Cad](images/solar-optimizer-card.png)

## Informations globales

Un bloc d'en-tête **Solar Optimizer** affiche en temps réel :
- La production solaire lissée,
- La puissance nette consommée,
- Le SOC de la batterie (si configurée),
- Le total de puissance alloué par l'algorithme,
- L'objectif courant de l'algorithme.

## Informations par équipement

Chaque équipement géré est affiché dans un bloc **pliable/dépliable**. Un chevron global permet de tout plier ou déplier d'un seul clic.

Lorsque le bloc est **plié**, seules les informations essentielles sont visibles : nom, statut, puissance courante et les boutons d'action.

Lorsque le bloc est **déplié**, les détails suivants apparaissent :
- Prochaine disponibilité (date/heure ou « Disponible immédiatement »),
- Prochaine disponibilité pour un changement de puissance,
- Indicateur d'utilisabilité par l'algorithme,
- Indicateur d'attente,
- Indicateur de forçage en heures creuses,
- Heure de début des heures creuses (en mode horaire),
- Puissance requise et puissance courante,
- Temps de marche / temps maximum journalier,
- Seuil de SOC batterie (si configuré).

## Statuts des équipements

Chaque bloc équipement affiche un badge de statut et une bordure gauche colorée. Ces deux signaux sont **indépendants** :

| Bordure gauche | Signification                                         |
| -------------- | ----------------------------------------------------- |
| 🟢 Verte        | L'équipement est **physiquement allumé**              |
| 🟠 Orange       | L'équipement est **en attente** d'une prochaine dispo |
| ⬜ Grise        | L'équipement est **physiquement éteint**              |

| Badge         | Couleur | Signification                                                                       |
| ------------- | ------- | ----------------------------------------------------------------------------------- |
| **ACTIF**     | Vert    | Géré par SO et physiquement allumé                                                  |
| **MANUEL**    | Ambre   | Physiquement allumé mais **gestion SO désactivée** — l'utilisateur a repris la main |
| **ATTENTE**   | Orange  | Géré par SO, en attente d'un prochain créneau                                       |
| **INACTIF**   | Gris    | Géré par SO et physiquement éteint                                                  |
| **DÉSACTIVÉ** | Gris    | Gestion SO désactivée et équipement éteint                                          |

Le statut `MANUEL` est le signal clé : l'équipement consomme mais Solar Optimizer n'est pas aux commandes. La bordure verte confirme l'état physique quelle que soit la configuration de contrôle SO.

## Informations secondaires

L'option `secondary_info` permet d'afficher des informations personnalisées par équipement (état d'un programme de lave-linge, statut d'un chargeur VE…). La valeur supporte des templates simples avec `states()` et `state_attr()`.

```yaml
type: custom:solar-optimizer-card
secondary_info:
  lave_linge: "Etat du lave-linge : {{ states('sensor.lave_linge_programme') }}"
  borne_ve: "{{ state_attr('sensor.borne_ve', 'status') }}"
```

La clé est l'identifiant de l'équipement (la partie après `switch.solar_optimizer_`). La valeur rendue s'affiche au-dessus des indicateurs Utilisable / En attente / HC forcées lorsque le bloc est déplié.

## Barre d'historique d'activation

Chaque équipement dispose d'une **barre horizontale d'historique d'activation**, toujours visible même lorsque le bloc est plié. Elle imite les barres natives des `binary_sensor` de Home Assistant :
- Les segments colorés correspondent aux périodes d'activation (état `on`).
- Les segments gris correspondent aux périodes d'inactivité (état `off`).
- La barre couvre les **N dernières heures** (24h par défaut, configurable).

La durée de la fenêtre d'historique est configurable via le paramètre `history_hours` :

| Paramètre       | Type     | Valeur par défaut | Description                                         |
| --------------- | -------- | ----------------- | --------------------------------------------------- |
| `history_hours` | `number` | `24`              | Durée en heures de la fenêtre d'historique affichée |

Exemple :
```yaml
type: custom:solar-optimizer-card
history_hours: 48
```

## Actions disponibles

Le switch **Respecter les changements manuels** de chaque équipement (cf. [Les appareils](#les-appareils)) peut être affiché dans le bloc déplié de chaque équipement avec l'option `show_respect_manual_changes` (masqué par défaut), aussi disponible comme case à cocher dans l'éditeur de la carte :

| Paramètre                     | Type      | Valeur par défaut | Description                                                                    |
| ----------------------------- | --------- | ----------------- | ------------------------------------------------------------------------------ |
| `show_respect_manual_changes` | `boolean` | `false`           | Affiche le switch « Respecter les changements manuels » dans chaque équipement |

Chaque bloc équipement expose les boutons et contrôles suivants :
1. **Enable/Disable** : active ou désactive la gestion de l'équipement par l'algorithme,
2. **Sélecteur de durée** : liste déroulante permettant de choisir une durée d'activation forcée avant d'appuyer sur **START** (1h, 4h, 12h, 24h). Lorsqu'une activation forcée est en cours, le sélecteur est remplacé par un badge affichant le **temps restant** (en heures ou en minutes si < 1h),
3. **Start/Stop** : démarre ou arrête l'équipement manuellement. Si une durée est sélectionnée au moment du START, le service `start_device` est appelé et un timer est lancé. Le STOP annule le timer en cours.

Un sélecteur de **priorité** permet de modifier dynamiquement la priorité de l'équipement depuis le tableau de bord.

## Utilisation de la carte officielle

Il suffit d'ajouter une carte de type `custom:solar-optimizer-card` à votre tableau de bord Lovelace :

```yaml
type: custom:solar-optimizer-card
```

Tous les blocs sont **fermés par défaut** au premier chargement. L'état ouvert/fermé de chaque bloc est automatiquement sauvegardé dans le `localStorage` du navigateur et restauré à la prochaine visite.

La carte est également directement sélectionnable sous le nom **Solar Optimizer Card** dans l'éditeur visuel de cartes de Home Assistant.

Le switch [Respecter les changements manuels](#respecter-les-changements-manuels) de chaque équipement est **masqué par défaut** dans la carte. Pour l'afficher dans le bloc déplié de chaque équipement :
1. Modifiez le tableau de bord (**⋮ > Modifier le tableau de bord**), puis la carte Solar Optimizer.
2. Cochez **Afficher « Respecter les changements manuels » dans chaque équipement** et enregistrez.

Ou en YAML :
```yaml
type: custom:solar-optimizer-card
show_respect_manual_changes: true
```

# Les contributions sont les bienvenues !

Si vous souhaitez contribuer, veuillez lire les [directives de contribution](CONTRIBUTING.md)

***

[solar_optimizer]: https://github.com/jmcollin78/solar_optimizer
[buymecoffee]: https://www.buymeacoffee.com/jmcollin78
[buymecoffeebadge]: https://img.shields.io/badge/Buy%20me%20a%20beer-%245-orange?style=for-the-badge&logo=buy-me-a-beer
[commits-shield]: https://img.shields.io/github/commit-activity/y/jmcollin78/solar_optimizer.svg?style=for-the-badge
[commits]: https://github.com/jmcollin78/solar_optimizer/commits/main
[hacs]: https://github.com/custom-components/hacs
[hacs_badge]: https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=for-the-badge
[forum-shield]: https://img.shields.io/badge/community-forum-brightgreen.svg?style=for-the-badge
[forum]: https://forum.hacf.fr/
[license-shield]: https://img.shields.io/github/license/jmcollin78/solar_optimizer.svg?style=for-the-badge
[maintenance-shield]: https://img.shields.io/badge/maintainer-Joakim%20Sørensen%20%40ludeeus-blue.svg?style=for-the-badge
[releases-shield]: https://img.shields.io/github/release/jmcollin78/solar_optimizer.svg?style=for-the-badge
[releases]: https://github.com/jmcollin78/solar_optimizer/releases
