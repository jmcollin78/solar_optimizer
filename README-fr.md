[![GitHub Release][releases-shield]][releases]
[![GitHub Activity][commits-shield]][commits]
[![License][license-shield]](LICENSE)
[![hacs][hacs_badge]][hacs]
[![BuyMeCoffee][buymecoffeebadge]][buymecoffee]

![Icon](https://github.com/jmcollin78/solar_optimizer/blob/main/images/icon.png?raw=true)

> ![Tip](https://github.com/jmcollin78/solar_optimizer/blob/main/images/tips.png?raw=true) Cette intégration permet d'optimiser l'utilisation de votre énergie solaire. Elle commande l'allumage et l'extinction de vos équipements dont l'activation est différable dans le temps en fonction de la production et de la consommation électrique courante.

- [Qu'est-ce que Solar Optimizer ?](#quest-ce-que-solar-optimizer-)
- [Comment fonctionne-t-elle ?](#comment-fonctionne-t-elle-)
  - [Anti-bagot](#anti-bagot)
  - [Utilisabilité](#utilisabilité)
  - [Priorisation des équipements](#priorisation-des-équipements)
  - [Respecter les changements manuels](#respecter-les-changements-manuels)
  - [Réglage des coûts d'achat et de revente](#réglage-des-coûts-dachat-et-de-revente)
- [Installation](#installation)
  - [Procédure de migration d'une version 2.x vers la 3.x](#procédure-de-migration-dune-version-2x-vers-la-3x)
  - [HACS installation (recommendé)](#hacs-installation-recommendé)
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
    - [Commande d'un deshumidificateur](#commande-dun-deshumidificateur)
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
Cette intégration va vous permettre de maximiser l'utilisation de votre production solaire. Vous lui déléguez le contrôle de vos équipements dontl'activation peut être différée dans le temps (chauffe-eau, pompe de piscine, charge de véhicle électrique, lave-vaisselle, lave-linge, etc) et elle s'occupe de les lancer lorsque la puissance produite est suffisante.

Elle tente en permanence de minimiser l'import et l'export d'énergie en démarrant, stoppant, modifiant la puissance allouée à un équipement.

2 types d'équipements sont gérés :
1. les équipements commandés par un switch (un service d'une manière générale) qui ont une puissance consommée fixe et pré-déterminée,
2. les équipements dont la puissance de consommation est réglable (Tesla, Robotdyn). En réglant la puissance allouée à ces équipements, Solar Optimizer aligne la consommation sur la production au plus près.

L'idéal est d'avoir au moins un équipement dont la puissance est ajustable dans la liste des équipements gérés par Solar Optimizer.

# Comment fonctionne-t-elle ?
Le fonctionnement est le suivant :
1. à interval régulier (paramétrable), l'algorithme simule des modifications des états des équipements (allumé / éteint / puissance allouée) et calcule un coût de cette configuration. Globalement le coût est le `a * puissance_importée + b * puissance_exportée`. La coefficients a et b sont calculés en fonction du cout de l'électricité au moment du calcul,
2. l'algorithme garde la meilleure configuration (celle qui a un cout minimum) et cherche d'autres solutions, jusqu'à ce qu'un minimum soit atteint.
3. la meilleure configuration est alors appliquée.

L'algorithme utilisé est un algorithme de type recuit simulé dont vous trouverez une description ici : https://fr.wikipedia.org/wiki/Recuit_simul%C3%A9

Avant d'appliquer le résultat, Solar Optimizer examine le plan complet. Si au moins un équipement doit être arrêté, il commande les arrêts prévus mais n'allume aucun autre équipement pendant ce cycle, y compris lorsqu'une activation forcée en heures creuses était prévue. Les allumages sont recalculés au cycle habituel suivant depuis les états observés : ils ne sont ni rejoués automatiquement ni soumis à l'attente d'une nouvelle mesure globale. Le remplacement d'une charge par une autre peut donc demander au moins un cycle supplémentaire. `measured_power_entity_id` reste optionnelle et réservée à l'affichage. Cette règle porte sur les transitions marche/arrêt ; une variation de consigne d'un équipement qui reste actif n'est pas considérée comme un allumage ou un arrêt.

## Anti-bagot
Pour éviter les effets de bagottements d'un cycle à l'autre, un délai minimal d'activation est paramétrable par équipements : `duration_min`. Par exemple : un chauffe-eau doit être activé au moins une heure pour que l'allumage soit utile, la charge d'une voiture électrique doit durer au moins deux heures, ...
De façon similaire, une durée minimale de désactivation peut être spécifiée dans le paramètre `duration_stop_min`.

## Utilisabilité
A chaque équipement configuré est associé une entité de type switch nommé `enable` qui permet d'autoriser l'algorithme à utiliser l'équipement. Si je veux forcer la chauffe du ballon d'eau chauffe, je mets son switch sur off. L'algorithme ne le regardera donc pas, le chauffe-eau repasse en manuel, non géré par Solar Optimizer.

Par ailleurs, il est possible de définir une règle d'utilisabilité des équipements. Par exemple, si la voiture est chargée à plus de 90%, l'algorithme considère que l'équipement qui pilote la charge de la voiture doit être éteint. Cette régle est définit sous la forme d'un template configurable qui vaut True si l'équipement est utilisable.

Si une batterie est spécifiée lors du paramétrage de l'intégration et si le seuil `battery_soc_threshold` est spécifié, l'équipement ne sera utilisable que si le soc (pourcentage de charge de la batterie) est supérieur ou égal au seuil.

Un temps d'utilisation maximal journalier est paramétrable en facultatif. Si il est valorisé et si la durée d'utilisation de l'équipement est dépasée, alors l'équipement ne sera pas utilisable par l'algorithme et laisse donc de la puissance pour les autres équipements.

Un temps d'utilisation minimal journalier est aussi paramétrable en facultatif. Ce paramètre permet d'assurer que l'équipement sera allumé pendant une certaine durée minimale. Vous pouvez utiliser l'heure de début des heures creuses (`offpeak_time`) ou activer le mode capteur externe (`offpeak_use_entity`) et sélectionner une entité booléenne (`offpeak_entity_id`), ainsi que définir la durée minimale en minutes (`min_on_time_per_day_min`). Si cette durée n'a pas été atteinte au début des heures creuses, l'équipement est activé jusqu'au changement de jour (paramétrable dans l'intégration, 05:00 par défaut) ou jusqu'à ce que le maximum d'utilisation soit atteint (`max_on_time_per_day_min`). Vous assurez ainsi que le chauffe-eau ou la voiture sera chargé le lendemain matin même si la production solaire n'a pas permis de recharger l'appareil.

Ces 5 règles permettent à l'algorithme de ne commander que ce qui est réellement utile à un instant t. Ces règles sont ré-évaluées à chaque cycle.

## Priorisation des équipements
La gestion de la priorité est décrite [ici](#la-gestion-de-la-priorité).

## Respecter les changements manuels
Par défaut, Solar Optimizer pilote les équipements qu'il gère : si un équipement est allumé ou éteint en dehors de lui (à la main, depuis un autre tableau de bord, un assistant vocal, une autre automatisation...), Solar Optimizer le remet dans l'état qu'il a décidé au cycle suivant. Par exemple, un VE qui démarre sa charge quand on le branche est arrêté tant que les conditions ne sont pas réunies. Pour forcer un équipement, utilisez les boutons START/STOP de la [carte](#carte-lovelace-officielle).

Chaque équipement a un switch **Respecter les changements manuels** (`switch.respect_manual_changes_solar_optimizer_<name>`) pour changer ce comportement, pour cet équipement uniquement :
- **Désactivé (par défaut)** : rien ne change, Solar Optimizer se comporte exactement comme dans les versions précédentes.
- **Activé** : un changement manuel de l'équipement est respecté. Par exemple, quelqu'un allume la pompe de la piscine depuis son propre interrupteur pour aller se baigner : Solar Optimizer la laisse allumée au lieu de l'éteindre au cycle suivant. L'équipement est mis en pause (une *reprise en main manuelle*, indiquée par `binary_sensor.solar_optimizer_override_<name>`) jusqu'à ce qu'il revienne à l'état voulu par Solar Optimizer, l'heure de remise à zéro (`raz_time`), la réactivation du switch Enable, l'appel de l'action [clear\_override](#clear_override), ou la désactivation de ce switch.
- Allumer ou éteindre `switch.solar_optimizer_<name>` (le switch **Active**) est par défaut une simple commande, que l'algorithme peut annuler à sa prochaine décision. Cochez **Considérer l'action sur le switch Active comme une reprise en main** dans la configuration de l'équipement pour la respecter aussi comme une reprise en main manuelle.

Le switch conserve son état après un redémarrage. Pour l'activer, ouvrez la page de l'équipement (**Paramètres > Appareils et services > Solar Optimizer**, puis l'équipement), ou affichez-le dans la carte (cf. [Utilisation de la carte officielle](#utilisation-de-la-carte-officielle)).

## Réglage des coûts d'achat et de revente
Le comportement de l'algorithme est fortement influencé par les valeurs des capteurs "coût du kWh importé" et "coût du kWh exporté". En effet, l'algorithme va calculer le "coût fictif" d'une combinaison d'allumage / extinction / puissance voulue des équipemenets pilotés.
Si ces 2 valeurs sont égales alors le coût d'un import du réseau de 500 w sera le même que le coût d'un export vers le réseau de 500 w. Donc SO pourra soit rejeter les 500 w (sous-consommation), soit importer 500w (sur-consommation), si la puissance produite le permet.

Les valeurs des sensors de couts de revente et d'achat doivent être réglées comme suit:

1. si elles sont égales, SO acceptera autant d'import que d'export. Ca "coute" la même chose pour lui d'exporter 500 w que d'importer 500 w,
2. si cout d'achat est très supérieur à cout de revente, SO va minimiser l'achat mais va potentiellement exporter plus (énergie perdue),
3. si cout de revente >> cout d'achat, c'est le contraire, SO va minimiser la revente et donc potentiellement importer plus (et donc la facture augmente)

👉 Si vous ne voulez aucun import (ie achat) : dans ce cas vous devez mettre un coût d'achat >> cout de revente,
👉 Pour ceux qui ont des contrats d'auto-consommation sans revente, tout ce qui est rejetté est perdu donc vous pouvez avoir intérêt à minimiser les rejets quitte à acheter un plus plus. Pour cette configuration, le coût de revente >> coût d'achat.

De mon coté j'ai mis les vraies valeurs de cout d'achat (qui varie selon le jour, l'heure : abonnement Tempo) et le vrai cout de revente qui est de 13cts le kWh. Donc si mon cout d'achat devient faible (heure creuse en bleu), je peux importer plus, si le cout d'achat est très fort (heure pleines rouge), je n'aurai pas d'import du tout. C'est bien ce que je veux dans mon cas - mais ce n'est que mon cas et parce-que j'ai un contrat de revente à 13 cts/kWh.

**⚠️ ATTENTION** : les coûts ne doivent pas être nuls !

# Installation

## Procédure de migration d'une version 2.x vers la 3.x
La version 3.0.0 amène une IHM de configuration qui permet d'ajouter facilement des nouveaux équipements à contrôler et de changer facilement leur configuration.

Cette procédure, ne doit être déroulée que si vous avez déjà installée et configurée une version 2.x.

L'installation de la v 3.0.0 impose de recréer tous les équipements via l'IHM et de supprimer la configuration du fichier `configuration.yaml`. La procédure à suivre est la suivante, elle doit être suivie scrupuleusement :
1. allez dans Paramètres / Intégration, sélectionnez "Solar Optimizer" et supprimez l'appareil "Solar Optimizer". L'intégration "Solar Optimizer" ne doit plus être visible,
2. supprimez la configuration qui est dans votre fichier `configuration.yaml`,
3. lancez HACS, recherchez "Solar Optimizer" et faite l'installation de la version 3.0.0,
4. Allez dans Paramètres / Intégration et cliquez sur "Ajouter une intégration" et sélectionnez "Solar optimizer",
5. Vous arrivez sur la page de configuration des paramètres communs décrites [ici](#configurer-lintégration-pour-la-première-fois)


## HACS installation (recommendé)

1. Installez [HACS](https://hacs.xyz/). De cette façon, vous obtenez automatiquement les mises à jour.
2. Ajoutez ce repository Github en tant que repository personnalisé dans les paramètres HACS.
3. recherchez et installez "Solar Optimizer" dans HACS et cliquez sur "installer".
4. Redémarrez Home Assistant.
5. Ensuite, vous pouvez ajouter l'intégration de Solar Optimizer dans la page d'intégration. Vous ne pouvez installer qu'une seule intégration Solar Optimizer.

## Installation manuelle
Une installation manuelle est possible. Elle n'est pas recommandée et donc elle ne sera pas décrite ici.

# La configuration
## Configurer l'intégration pour la première fois
Lors de l'ajout de l'intégration Solar Optimizer, la page de paramétrage des paramètres communs s'ouvre :

![common configuration page](images/config-common-parameters.png)

Vous devez spécifier :
1. **une période de rafraichissement** en secondes. Plus la période est courte et plus le suivi sera précis mais plus la charge du votre serveur sera importante ; les calculs sont en effet gourmands en charge CPU. 5 minutes (donc 300 sec) est une bonne valeur moyenne,
2. le sensor qui donne **la consommation nette instantanée** du logement (elle doit être négative si la production dépasse la consommation). Ce chiffre est indiqué en Watt,
3. le sensor qui donne **la production photovoltaïque instantanée** en Watt aussi (elle est forcément positive ou nulle),
4. un sensor ou input_number qui donne **le cout du kwh importé** (requis: nombre strictement positif),
5. un sensor ou input_number qui donne **le prix du kwh exporté** (requis: nombre strictement positif). On peut utiliser la même valeur/sensor que l'importée si pas de contrat de revente. Ne pas mettre 0 sinon ça fausse trop l'algorithme,
6. un sensor ou input_number qui donne **la valeur de la taxe applicable sur les kwh exportée** en pourcentage (chiffre positif ou 0 si vous ne revendez pas ou ne connaissez pas cette valeur). Cette valeur dépend de votre contrat. Elle n'est pas déterminante dans l'algorithme donc une valeur de 0 est tout à fait adaptée,
7. un sensor facultatif qui donne **l'état de charge d'une éventuelle batterie solaire** en pourcentage. Si vous n'avez pas de batterie dans votre installation solaire, laissez ce champ vide,
8. un sensor qui donne la **puissance nette instantanée de charge de la batterie**. Elle doit être exprimée en watt et doit être négative si la batterie charge et positive si la batterie se décharge. Cette valeur sera ajoutée à la puissance net consommée. Si la puissance consommée nette est de -1000 w (vente de 1000 w) mais que la batterie charge de -500 w, cela veut dire que le surplus utilisable par l'algorithme est de 1500 w.
9. **l'heure de début de journée**. A cette heure les compteurs d'uitlisation des équipements sont remis à zéro. La valeur par défaut est 05:00. Pour bien faire, elle doit être avant la première production et le plus tard possible pour les activations en heures creuses.


A part l'état de charge de la batterie solaire, ces informations sont nécessaires à l'algorithme pour fonctionner, elles sont donc toutes obligatoires. Le fait que ce soit des sensor ou input_number permet d'avoir des valeurs qui sont réévaluées à chaque cycle. En conséquence le passage en heure creuse peut modifier le calcul et donc les états des équipements puisque l'import devient moins cher. Donc tout est dynamique et recalculé à chaque cycle.

## Configurer les équipements
Chaque équipements pilotable doit ensuite être configuré en ajoutant une nouvelle intégration via la bouton "Ajouter un équipement" disponible dans la page de l'intégration :

![common configuration page](images/config-add-device.png)

Le menu suivant s'affiche alors vous permettant de choisir un équipement simple qui va fonctionner en on/off ou un équipement dont la puissance est variable (pour suivre la puissance disponible) :

![device type](images/config-device-type.png)

### Configurer un équipement simple (on/off)
Un équipement simple est un commande uniquement par un allumage / extinction (un switch). Si l'algorithme décide de l'allumer, l'équipement est allumé et sinon il est éteint. Il se configure de la façon suivante :

![simple device configuration](images/config-simple-device.png)

Vous devez spécifier les attributs suivant :

| attribut                      | valable pour                            | signification                                                                                                                                                                                                                                | exemple                                               | commentaire                                                                                                                                                                                                                                         |
| ----------------------------- | --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`                        | tous                                    | Le nom de l'équipement.                                                                                                                                                                                                                      | VMC sous-sol                                          | Le nom est utilisé pour nommé les entités de cet équipement.                                                                                                                                                                                        |
| `entity_id`                   | tous                                    | l'entity id de l'équipement à commander                                                                                                                                                                                                      | switch.vmc_sous_sol                                   | Peut être un `switch`, un `input_boolean`, un `humidifier`, un `climate`, un `fan`, un `select`, un `light` ou un `water_heater`. Si l'entité n'est pas un `switch`, les champs `activation_service` et `deactivation_service` doivent être adaptés |
| `device_power` or `power_max` | tous                                    | la puissance maximale consommée par l'équipement lorsqu'il est allumé en watts                                                                                                                                                               | 250                                                   | -                                                                                                                                                                                                                                                   |
| `check_usable_template`       | tous                                    | Un template qui vaut True si l'équipement pourra être utilisé par Solar Optimizer. Un template commence par {{ et doit se terminer par }}.                                                                                                   | {{ is_state('cover.porte_garage_garage', 'closed') }} | Dans l'exemple, Sonar Optimizer n'essayera pas de commander la "VMC sous-sol" si la porte du garage est ouverte. Laissez {{ True }} si vous ne vous servez pas de ce champ                                                                          |
| `active_template`             | tous                                    | Un template qui vaut True si l'équipement si l'équipement est actif. Un template commence par {{ et doit se terminer par }}. Ce template n'est pas nécessaire si l'état allumé est 'on' (switch, light, humidifier)                          | {{ is_state('climate.clim_salon', 'cool') }}          | Dans l'exemple, l'équipement de type `climate` sera vu par Solar Optimizer comme actif si son état est `cool`. Laissez vide pour les équipements pour lesquels l'état par défaut 'on' / 'off' est valable (les switchs et input_boolean)            |
| `duration_min`                | tous                                    | La durée en minute minimale d'activation                                                                                                                                                                                                     | 60                                                    | La VMC sous-sol s'allumera toujours pour une heure au minimum                                                                                                                                                                                       |
| `duration_stop_min`           | tous                                    | La durée en minute minimale de desactivation. Vaut `duration_min` si elle n'est pas précisée                                                                                                                                                 | 15                                                    | La VMC sous-sol s'éteindra toujours pour 15 min au minimum                                                                                                                                                                                          |
| `action_mode`                 | tous                                    | le mode d'action pour allumer ou éteindre l'équipement. Peut être "action_call" ou "event" (*)                                                                                                                                               | action_call                                           | "action_call" indique que l'équipement s'allume et s'éteint via une action. Cf. ci-dessous. "event" indique qu'un évènement est envoyé lorsque l'état doit changer. Cf. (*)                                                                         |
| `activation_service`          | uniquement si action_mode="action_call" | le service a appeler pour activer l'équipement sous la forme "domain/service[/parameter:value]". Ce template doit être adapté pour tous les équipements qui ne sont pas des switchs                                                          | switch/turn_on                                        | l'activation déclenchera le service "switch/turn_on" sur l'entité "entity_id". La syntaxe acceptée est la suivante : domain/action[/parameter:value]                                                                                                |
| `deactivation_service`        | uniquement si action_mode="action_call" | le service a appeler pour désactiver l'équipement sous la forme "domain/service[/parameter:value]". Ce template doit être adapté pour tous les devices qui ne sont pas des switchs                                                           | switch/turn_off                                       | la désactivation déclenchera le service "switch/turn_off" sur l'entité "entity_id". La syntaxe acceptée est la suivante : domain/action[/parameter:value]                                                                                           |
| `battery_soc_threshold`       | tous                                    | le pourcentage minimal de charge de la batterie pour que l'équipement soit utilisable                                                                                                                                                        | 30                                                    | Dans cet exemple, l'équipement ne sera utilisable par l'algorithme si la batterie solaire n'est pas chargée à au moins 30%. Nécessite le renseignement de l'entité d'état de charge de la batterie dans les paramètres communs. Cf. ci-dessus.      |
| `max_on_time_per_day_min`     | tous                                    | le nombre de minutes maximal en position allumé pour cet équipement. Au delà, l'équipement n'est plus utilisable par l'algorithme                                                                                                            | 10                                                    | L'équipement sera allumé au maximum 10 minutes par jour                                                                                                                                                                                             |
| `min_on_time_per_day_min`     | tous                                    | le nombre de minutes minimale en position allumé pour cet équipement. Si lors du démarrage des heures creuses, ce minimum n'est pas atteint alors l'équipement sera allumé à concurrence du début de journée ou du `max_on_time_per_day_min` | 5                                                     | L'équipement est sera allumé au minimum 5 minutes par jour ; soit pendant la production solaire, soit pendant les heures creuses                                                                                                                    |
| `measured_power_entity_id`    | tous (optionnel)                        | Un capteur qui mesure la puissance réellement consommée par l'équipement, en W ou kW (ex : prise connectée)                                                                                                                                  | sensor.lave_linge_puissance                           | Affichage seulement : la carte montre la puissance mesurée dans la barre et le graphique de puissance, avec la puissance configurée en pointillés. L'algorithme continue d'utiliser `power_max` comme budget.                                       |
| `active_switch_is_override`   | tous (optionnel, décoché par défaut)    | Seulement si le switch **Respecter les changements manuels** est activé : allumer ou éteindre `switch.solar_optimizer_<name>` est respecté comme une reprise en main manuelle.                                                               | coché                                                 | Décoché : le switch Active est une simple commande que l'algorithme peut annuler. Un changement fait sur l'équipement lui-même est toujours respecté.                                                                                               |
| `offpeak_time`                | tous                                    | L'heure de début des heures creuses au format hh:mm. Utilisée lorsque le mode capteur externe est désactivé.                                                                                                                                 | 22:00                                                 | L'équipement pourra être allumé à partir de 22h00 si sa durée minimale n'a pas été atteinte                                                                                                                                                         |
| `offpeak_use_entity`          | tous (optionnel, décoché par défaut)    | Utiliser une entité booléenne externe à la place de l'horaire pour détecter les heures creuses.                                                                                                                                              | coché                                                 | Lorsque l'option est activée, l'état `on` indique les heures creuses. Les états `off`, `unknown` ou `unavailable` ne déclenchent pas le forçage et ne provoquent pas de repli sur l'horaire.                                                         |
| `offpeak_entity_id`           | lorsque `offpeak_use_entity` est activé | Une entité `binary_sensor`, `input_boolean` ou `switch` qui indique l'état des heures creuses.                                                                                                                                               | `binary_sensor.zlinky_offpeak`                       | L'entité doit être à l'état `on` pour déclencher le forçage. Un changement d'état déclenche un nouveau cycle d'optimisation.                                                                                                                       |

Par défaut, Solar Optimizer utilise `offpeak_time`. Pour utiliser les données TIC de Lixee/ZLinky, activez `offpeak_use_entity` et sélectionnez une entité booléenne à l'état `on` pendant les heures creuses. La conversion des données TIC vers cette entité (par exemple avec un capteur binaire template Home Assistant) est indépendante de cette intégration : Solar Optimizer ne décode pas directement les données ZLinky.

### Définir le template d'activation

Le champ `check_active_template` indique à Solar Optimizer si l'équipement est effectivement actif. Laissez-le vide lorsque l'état `on` / `off` de l'entité représente directement son activité. Sinon, renseignez un template qui retourne `True` pour le mode actif configuré.

Dans les formulaires de configuration de Home Assistant, les champs `check_usable_template` et `check_active_template` utilisent l'éditeur de template natif, avec saisie multiligne et autocomplétion.

| Domaine                                                 | Valeur recommandée pour `check_active_template`                                                                                                                     |
| ------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `switch`, `input_boolean`, `light`, `humidifier`, `fan` | Laisser vide si l'état `on` signifie que l'équipement est actif.                                                                                                    |
| `climate` avec un mode HVAC                             | `{{ is_state('climate.mon_appareil', 'heat') }}` ou le mode choisi, par exemple `cool`.                                                                             |
| `climate` avec un preset                                | `{{ is_state_attr('climate.mon_appareil', 'preset_mode', 'boost') }}` ou le preset choisi.                                                                          |
| `water_heater`                                          | `{{ is_state('water_heater.mon_chauffe_eau', 'high_demand') }}` ou le mode d'activation choisi. Les modes disponibles dépendent de l'intégration.                   |
| `select`                                                | `{{ is_state('select.mon_appareil', 'option_active') }}` avec l'option sélectionnée comme état actif.                                                               |
| `button`                                                | Utiliser l'entité qui reflète l'activité réelle, par exemple `{{ is_state('binary_sensor.mon_appareil_actif', 'on') }}`. Un bouton n'a pas d'état actif persistant. |

## Configurer un équipement avec une puissance variable
Ce type d'équipement permet moduler la puissance consommée par l'équipement en fonction de la production solaire et de ce que décide l'algorithme. Vous avez ainsi une sorte de routeur solaire logiciel qui permet, par exemple, de moduler la charge d'une voiture électrique avec uniquement le surplus de production.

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

Tous les paramètres décrits [ici](#configurer-un-équipement-simple-onoff) s'applique et douvent être complétés par ceux-ci :

| attribut                      | valable pour                    | signification                                                 | exemple                                                  | commentaire                                                                                                                                                                                                                                                                                                                                                                                        |
| ----------------------------- | ------------------------------- | ------------------------------------------------------------- | -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `power_entity_id`             | équipement à puissance variable | l'entity_id de l'entité gérant la puissance                   | `number.tesla_charging_amps`                             | Le changement de puissance se fera par un appel du service `change_power_service` sur cette entité. Elle peut être un `number`, un `input_number`, un `fan` ou une `light`. Si l'entité n'est pas un `number`, le champ `change_power_service` doit être adaptés.                                                                                                                                  |
| `power_min`                   | équipement a puissance variable | La puissance minimale en watt de l'équipement                 | 100                                                      | Lorsque la consigne de puissance passe en dessous de cette valeur, l'équipement sera éteint par l'appel du `deactivation_service`. Ce paramètre fonctionne avec `power_max` pour définir l'interval possible de variation de la puissance                                                                                                                                                          |
| `power_step`                  | équipement a puissance variable | Le pas de puissance en watt                                   | 10                                                       | Pour une voiture mettre 230 (230 v x 1 A).<br/>Pour une entité `light` mettre `power_max / 255`<br/>Pour une entité `fan` mettre `power_max / 100`                                                                                                                                                                                                                                                 |
| `change_power_service`        | équipement a puissance variable | Le service à appeler pour changer la puissance                | `number/set_value`<br/>or<br/>`light/turn_on/brightness` | -                                                                                                                                                                                                                                                                                                                                                                                                  |
| `convert_power_divide_factor` | équipement a puissance variable | Le diviseur a appliquer pour convertir la puissance en valeur | 50                                                       | Dans l'exemple, le service "number/set_value" sera appelé avec la `consigne de puissance / 50` sur l'entité `entity_id`. Pour une Tesla sur une installation tri-phasée, la valeur est 660 (230 v x 3) ce qui permet de convertir une puissance en ampère. Pour une installation mono-phasé, mettre 230.<br/>Pour une entité `light` ou `fan` mettre la même valeur que dans le champ `power_step` |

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
  action_mode: "service_call"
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
    action_mode: "service_call"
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
    action_mode: "service_call"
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
    action_mode: "service_call"
    activation_service: "water_heater/set_operation_mode/operation_mode:eco"
    deactivation_service: "water_heater/set_operation_mode/operation_mode:off"
  ```

  Les modes `eco` et `off` sont indicatifs. Les modes disponibles dépendent de l'intégration Home Assistant qui fournit l'entité de chauffe-eau.

### Commande d'un deshumidificateur
Pour allumer un déhumidificateur si l'humidité dépasse un seuil pour au moins une heure par jour avec possibilité d'allumage en heures creuses :

```yaml
  name: "Dehumidification musique"
  entity_id: "humidifier.humidifier_musique"
  device_power: 250
  # 1 h
  duration_min: 60
  duration_stop_min: 30
  check_usable_template: "{{ states('sensor.humidite_musique') | float(50) > 55 }}"
  action_mode: "service_call"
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
  action_mode: "service_call"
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
  action_mode: "service_call"
  activation_service: "light/turn_on/brightness:0"
  deactivation_service: "light/turn_off"
  change_power_service: "nlight/turn_on/brightness"
  # même valeur que power_step
  convert_power_divide_factor: 0.4
  offpeak_time: "02:00"
```

## Configurer l'algorithme en mode avancé
La configuration avancée permet de modifier la configuration de l'algorithme. Il n'est pas conseillé d'y toucher mais cette fonction reste disponible pour des besoins spécifiques. L'algorithme est un algorithme de type recuit simulé qui cherche des configurations (combinaisons de on/off) et procède à une évaluation d'une fonction de coût à chaque itération.
A chaque itération, l'algorithme échange de façon aléatoire l'état de certains équipements et évalue la fonction de cout. Si l'évaluation est meilleure que la prédédente elle est gardée. Si elle est plus forte, elle peut être gardée en fonction d'une "température". Cette température va baisser au fur et à mesure des itérations ce qui va permettre de converger vers une solution quasi optimale.

Pour utiliser la configuration avancée, vous devez :

- ajouter la ligne suivante dans votre `configuration.yaml`:

  ```solar_optimizer: !include solar_optimizer.yaml```

- et créez un fichier au même niveau que le `configuration.yaml` avec les informations suivantes :

```yaml
algorithm:
  initial_temp: 1000
  min_temp: 0.1
  cooling_factor: 0.95
  max_iteration_number: 1000
```

Les paramètres influent de la manière suivante :
- initial_temp : la température initiale. Des valeurs de la fonction de coût jusqu'à 1000 sont acceptées dans les premières itération. Si vous avez des grosses puissances, ce paramètres peut être augmenter. Si vous n'avez que des petites puissances, il peut être baissé,
- min_temp : la temperature minimale. En fin de recherche de solution optimale, seulement des variations de 0.1 seront acceptées. Ce paramètre ne devrait pas être modifié,
- cooling_factor : à chaque itération la temperature est multipliée par 0,95 ce qui assure une descente lente et progressive. Mettre une valeur plus petite, va forcer l'algorithme a converger plus vite au détriment de la qualité de la solution. Une solution moins bonne sera trouvée plus vite. A l'inverse, mettre une valeur plus forte (et strictement inférieure à 1) va engendrer des temps de calcul plus long, mais la solution sera meilleure.
- max_iteration_number : le nombre maximal d'itérations acceptables. Mettre en nombre plus faible peut dégrader la qualité de la solution mais va raccourcir le temps de calcul si aucune solution stable n'est trouvée.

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
L'intégration, une fois correctement configurée, créée un appareil (device) nommé 'configuration' qui contient plusieurs entités :
1. un sensor nommé "total_power" qui est le total de toutes les puissances des équipements commandés par Solar Optimizer,
2. un sensor nommé "best_objective" qui est la valeur de la fonction de coût (cf. fonctionnement de l'algo). Plus la valeur est faible et plus la solution trouvée est bonne,
3. un sensor nommé "power_production" qui est la dernière valeur de la production solaire lissée (si l'option a été choisie) prise en compte,
3. un sensor nommé "power_production_brut" qui est la dernière valeur de la production solaire brute prise en compte.
4. une liste de choix nommé "Priority weight" qui est le poids donné à la gestion de la priorité par rapport à l'optimisation de la consommation solaire. Cf. [la gestion de la priorité](#la-gestion-de-la-priorité)

![Configuration entités](images/entities-configuration.png)

La reconfiguration de cet appareil permet de configurer Solar Optimizer.

## Les appareils

1. un switch nommé `switch.enable_solar_optimizer_<name>`. Si le switch est "Off", l'algorithme ne considérera pas cet équipement pour le calcul. Ca permet de manuellement sortir un équipement de la liste sans avoir à modifier la liste. Ce switch contient des attributs additionnels qui permettent de suivre l'état interne de l'équipement vu de l'algorithme,
2. un sensor nommé `sensor.on_time_today_solar_optimizer_<name>` qui donne la durée d'activation depuis la remise à zéro (cf. raz_time)
3. un switch nommé `switch.solar_optimizer_<name>` qui reflète l'état d'activation demandé par Solar Optimizer
4. une liste de choix nommé "Priority" qui est la priorité de cet appareil. Les valeurs possibles vont de 'Very low' à 'Very high'. Cf. [la gestion de la priorité](#la-gestion-de-la-priorité)
5. un binary_sensor nommé `binary_sensor.solar_optimizer_override_<name>` (utilisé seulement si **Respecter les changements manuels** est activé, cf. 6) qui est "On" lorsqu'une **reprise en main manuelle** est active : l'équipement a été allumé ou éteint en dehors de Solar Optimizer (à la main ou par une autre automatisation ; depuis le switch de la carte seulement si **Considérer l'action sur le switch Active comme une reprise en main** est coché). Tant qu'elle est active, l'algorithme laisse l'équipement tel quel au lieu d'annuler le changement au cycle suivant. Attributs : `override_since` et `override_baseline_state` (l'état demandé par Solar Optimizer avant la reprise en main). Elle est levée quand l'équipement revient à l'état demandé par Solar Optimizer, à `raz_time`, quand le switch Enable est réactivé, ou avec l'action [clear\_override](#clear_override). Les actions de Solar Optimizer sont attribuées dans le journal : le changement de l'équipement indique Solar Optimizer comme origine, avec l'action et le service configuré (ex : "a allumé Pompe piscine (switch.turn_on)").
6. un switch nommé `switch.respect_manual_changes_solar_optimizer_<name>` (**Respecter les changements manuels**), **désactivé par défaut**. Désactivé : Solar Optimizer remet l'équipement dans l'état qu'il a décidé au cycle suivant, même s'il a été changé à la main (ex : un VE qui démarre sa charge quand on le branche est arrêté tant que les conditions ne sont pas réunies) ; utilisez les boutons START/STOP de la carte pour forcer. Activé : un changement de l'équipement fait n'importe où (son propre switch, un tableau de bord, un assistant vocal, le bouton physique) est respecté comme une reprise en main manuelle (cf. 5). Un changement de `switch.solar_optimizer_<name>` n'est respecté que si **Considérer l'action sur le switch Active comme une reprise en main** est coché dans la configuration de l'équipement ; sinon c'est une simple commande que l'algorithme peut annuler. Le désactiver lève une reprise en main en cours.

![Simple appareil entités](images/entities-simple-device.png)

Ce dernier switch possède des attributs consultables via Outils de developpement / Etats :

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
1. le poids de la priorité (`priority weight`) par rapport à l'optimisation de la consommation solaire. En effet, ces 2 notions sont contradictoires : optimiser la consommation de la production est contraire à prioriser certains équipements par rapport à d'autres. Si un équipement est privilégié alors il sera allumé plus souvent ce qui peut avoir pour effet de dégrader l'optimisation de la consommation. Cet attribut est disponible dans l'appareil nommé 'Configuration' sous la forme d'une entité de type `select`.
2. la priorité de chaque équipement. Cette priorité est une liste de choix entre 5 valeurs de 'Very low' à 'Very high'. Plus la priorité va vers 'Very high' et plus l'équipement sera démarré par l'algorithme. Cet attribut est disponible dans l'appareil de l'équipement sous la forme d'une entité de type `select`.

## Le poids de la priorité

![poids de la priorité](images/entity-priority-weight.png)

Plus la valeur est élevé et plus la priorité sera prise en compte par l'algorithme au détriment de l'optimisation. La valeur `None` permet de désactiver totalement la gestion de la priorité. L'optimisation de la consommation de la production solaire est alors maximale.

## La priorité d'un équipement

![priorité](images/entities-priority.png)

Plus la priorité est élevée et plus l'équipement sera sollicité par l'algorithme au détriment des autres de priorité plus faible.

> ![Nouveau](images/tips.png) _*Notes*_
> 1. la priorisation d'équipements par rapport à d'autres peut dégrader l'optimisation de la consommation de la production solaire. Il est donc normal d'avoir du surplus non consommé si vous utilisez les priorités. Vous pouvez régler le dégré de prise en charge de $la priorité en réglant le [poids de la priorité](#le-poids-de-la-priorité)
> 2. la priorité n'est pas absolue : il est tout à fait possible d'avoir un équipement de moindre priorité d'activé alors qu'un plus prioritaire n'est pas activé. Ca dépend de la consommation de chaque équipement, de la puissance disponible, des durées d'allumage de chaque équipement, ... Bref, rien n'interdit ce cas de figure. Si il se produit trop souvent, vous pouvez régler plus finement la priorité de l'équipement ou de la poids de la priorité dans l'algorithme, comme expliqué ci-dessus.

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
event_type: solar_optimizer_state_change_event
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

Vous pouvez contrôler la réception et le contenu des évènements dans Outils de développement / Evènements. Donnez le nom de l'évènement à écouter :

![écoute d'évènements](images/event-listening.png)

Un exemple d'automatisation qui écoute les évènements :

```yaml
alias: Gestion des events de Solar Optimizer
description: Notifie les modifiations de status de Solar Optimizer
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

Solar Opitmizer propose des actions qui permettent d'interagir avec SO. Les actions sont utilisables à travers les Outils de dev / Actions et aussi à travers des automatisations.

## reset_on_time
Cette action permet de remettre à zéro le temps d'allumage d'un équipement.
Pour l'utiliser, allez dans Outils de dev / Actions, tapez Solar optimizer et vous verrez l'action reset_on_time.
Sélectionnez là, choisissez le ou les appareils concernés sur lesquels appliquer l'action et appuyez sur 'Exécutez l'action'.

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
[commits]: https://github.com/jmcollin78/solar_optimizer/commits/master
[hacs]: https://github.com/custom-components/hacs
[hacs_badge]: https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=for-the-badge
[forum-shield]: https://img.shields.io/badge/community-forum-brightgreen.svg?style=for-the-badge
[forum]: https://forum.hacf.fr/
[license-shield]: https://img.shields.io/github/license/jmcollin78/solar_optimizer.svg?style=for-the-badge
[maintenance-shield]: https://img.shields.io/badge/maintainer-Joakim%20Sørensen%20%40ludeeus-blue.svg?style=for-the-badge
[releases-shield]: https://img.shields.io/github/release/jmcollin78/solar_optimizer.svg?style=for-the-badge
[releases]: https://github.com/jmcollin78/solar_optimizer/releases
