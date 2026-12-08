# Guide de contribution

Contribuer à ce projet doit être aussi simple et transparent que possible, qu'il s'agisse de :

- Signaler un bogue
- Discuter de l'état actuel du code
- Proposer un correctif
- Suggérer une nouvelle fonctionnalité

## GitHub centralise les échanges

GitHub héberge le code, permet de suivre les bogues et les demandes de fonctionnalités, et sert à soumettre les pull requests.

Les pull requests sont le meilleur moyen de proposer des modifications à la base de code.

1. Créez un fork du dépôt, puis créez votre branche à partir de `master`.
2. Si vous modifiez le projet, mettez la documentation à jour.
3. Vérifiez le formatage de votre code avec [Black](https://github.com/ambv/black).
4. Testez vos modifications.
5. Soumettez une pull request.

## Toute contribution est soumise à la licence MIT

En soumettant des modifications de code, vous acceptez que vos contributions soient régies par la même [licence MIT](http://choosealicense.com/licenses/mit/) que le projet. Si cela vous pose question, n'hésitez pas à contacter les responsables du projet.

## Signaler un bogue dans les [issues GitHub](../../issues)

Les issues GitHub servent à suivre les bogues accessibles au public. Pour signaler un bogue, [ouvrez une nouvelle issue](../../issues/new/choose).

## Rédiger des rapports de bogue détaillés

Un bon rapport de bogue comprend généralement :

- Un résumé rapide et/ou le contexte du problème
- Les étapes permettant de reproduire le problème
  - Soyez précis.
  - Ajoutez un exemple de code si possible.
- Le résultat attendu
- Le résultat observé
- Toute remarque utile, par exemple la cause que vous soupçonnez ou les solutions déjà essayées

Les rapports détaillés sont très appréciés : ils facilitent la compréhension et la résolution des problèmes.

## Respecter un style de code cohérent

Utilisez [Black](https://github.com/ambv/black) pour formater le code selon le style du projet.

## Tester vos modifications

Ce composant personnalisé s'appuie sur les bonnes pratiques décrites dans le [modèle d'intégration](https://github.com/custom-components/integration_blueprint).

Un environnement de développement dans un conteneur est fourni et peut être lancé facilement avec Visual Studio Code. Il comprend une instance autonome de Home Assistant, déjà configurée à l'aide du fichier [`.devcontainer/configuration.yaml`](./.devcontainer/configuration.yaml).

## Licence

En contribuant, vous acceptez que vos contributions soient couvertes par la licence MIT du projet.
