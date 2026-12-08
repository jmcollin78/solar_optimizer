# Consignes de contribution

Contribuer à ce projet doit être aussi simple et transparent que possible, que ce soit :

- Signaler un bug
- Discuter de l'état actuel du code
- Soumettre un correctif
- Proposer de nouvelles fonctionnalités

## Github est utilisé pour tout

Github est utilisé pour héberger du code, pour suivre les problèmes et les demandes de fonctionnalités, ainsi que pour accepter les demandes d'extraction.

Les demandes d'extraction sont le meilleur moyen de proposer des modifications à la base de code.

1. Fourchez le dépôt et créez votre branche à partir de `master`.
2. Si vous avez modifié quelque chose, mettez à jour la documentation.
3. Assurez-vous que votre code peluche (en utilisant du noir).
4. Testez votre contribution.
5. Émettez cette pull request !

## Toutes les contributions que vous ferez seront sous la licence logicielle MIT

En bref, lorsque vous soumettez des modifications de code, vos soumissions sont considérées comme étant sous la même [licence MIT](http://choosealicense.com/licenses/mit/) qui couvre le projet. N'hésitez pas à contacter les mainteneurs si cela vous préoccupe.

## Signaler les bogues en utilisant les [issues] de Github (../../issues)

Les problèmes GitHub sont utilisés pour suivre les bogues publics.
Signalez un bogue en [ouvrant un nouveau problème](../../issues/new/choose) ; C'est si facile!

## Rédiger des rapports de bogue avec des détails, un arrière-plan et un exemple de code

Les **rapports de bogues géniaux** ont tendance à avoir :

- Un résumé rapide et/ou un historique
- Étapes à reproduire
   - Être spécifique!
   - Donnez un exemple de code si vous le pouvez.
- Ce à quoi vous vous attendiez arriverait
- Que se passe-t-il réellement
- Notes (y compris éventuellement pourquoi vous pensez que cela pourrait se produire, ou des choses que vous avez essayées qui n'ont pas fonctionné)

Les gens *adorent* les rapports de bogues approfondis. Je ne plaisante même pas.

## Utilisez un style de codage cohérent

Utilisez [black](https://github.com/ambv/black) pour vous assurer que le code suit le style.

## Testez votre modification de code

Ce composant personnalisé est basé sur les meilleures pratiques décrites ici [modèle d'intégration_blueprint](https://github.com/custom-components/integration_blueprint).

Il est livré avec un environnement de développement dans un conteneur, facile à lancer
si vous utilisez Visual Studio Code. Avec ce conteneur, vous aurez un stand alone
Instance de Home Assistant en cours d'exécution et déjà configurée avec le inclus
[`.devcontainer/configuration.yaml`](./.devcontainer/configuration.yaml)
déposer.

### Lancer le conteneur de développement sans VS Code

Installez Podman (recommandé sous Rocky Linux) ou Docker. Depuis la racine du dépôt, construisez et démarrez le conteneur de développement avec :

```bash
bash scripts/run_dev_container.sh
```

Le script construit l'image et démarre Home Assistant sur <http://localhost:9123>. Les dépendances du projet et de test sont installées pendant la construction de l'image depuis `requirements_test.txt` (qui inclut `requirements_dev.txt`). Podman/Docker met cette couche en cache et la reconstruit si l'un de ces fichiers change. Appuyez sur `Ctrl+C` pour arrêter Home Assistant et le conteneur. Podman est utilisé par défaut ; pour Docker, lancez `CONTAINER_ENGINE=docker bash scripts/run_dev_container.sh`.

Le script autonome n'utilise pas `.devcontainer/devcontainer.json` : le montage `/Users/jmcollin/.copilot/agents` n'est donc pas appliqué. Pour monter en lecture seule un dossier d'agents existant sur votre machine, définissez `COPILOT_AGENTS_DIR`, par exemple :

```bash
COPILOT_AGENTS_DIR="$HOME/.copilot/agents" bash scripts/run_dev_container.sh
```

### Exécuter les tests Python dans un conteneur

Depuis la racine du dépôt, lancez :

```bash
bash scripts/run_tests_in_container.sh
```

Ce script construit la même image `solar-optimizer-dev` que le conteneur de développement, puis exécute pytest dans un conteneur temporaire séparé, sans démarrer Home Assistant. Podman/Docker réutilise les couches d'image en cache ; la couche des dépendances est reconstruite si l'un des fichiers requirements change. Pour lancer un fichier de test précis, passez-le en argument, par exemple `bash scripts/run_tests_in_container.sh tests/test_battery.py`. Podman est utilisé par défaut ; pour Docker, lancez `CONTAINER_ENGINE=docker bash scripts/run_tests_in_container.sh`.

Le démarrage de Home Assistant crée ou modifie le dossier local `config/`. Le script synchronise également les dashboards de développement : vérifiez `git status` après l'arrêt du conteneur.

## Licence

En contribuant, vous acceptez que vos contributions soient autorisées sous sa licence MIT.
