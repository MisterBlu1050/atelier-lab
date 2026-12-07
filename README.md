# Atelier Lab · un jumeau d’atelier à budget fictif

**Un assistant qui cherche de nouveaux débouchés pour un petit atelier et simule ses décisions avant qu’un humain engage du temps, des machines ou de l’argent.**

*English: a vendor-neutral starter kit for a workshop assistant that looks for viable products under a hard simulated budget. It includes a reusable agent brief, a sample workshop and an offline cash-flow demo. No AI service, account or hardware is required for the demo.*

## Pourquoi ?
Une liste de produits à fabriquer ne dit pas qui les achètera. Atelier Lab part de l’inverse : **un acheteur plausible, un problème observé, un test peu coûteux**. L’assistant connaît l’inventaire, les contraintes et la caisse fictive. Il peut comparer des solutions, acquérir une compétence sur un cas test et abandonner une piste sans attendre un nouveau brief.

## Essayez en dix minutes
1. Dupliquez `atelier.exemple.json` en `atelier.local.json`. Décrivez votre atelier, vos heures disponibles et votre enveloppe fictive. Commencez avec des informations non sensibles.
2. Copiez le contenu de `MANDAT.md` et de votre configuration dans l’assistant de votre choix. Demandez-lui : « Fais un premier tour de veille. Compare deux débouchés et propose le test le moins coûteux pour en départager un. » Sans accès web, donnez-lui des sources publiques et demandez-lui de signaler les inconnues.
3. Enregistrez son scénario au format de `scenario.exemple.json`. Vérifiez la caisse avec Python 3 (aucune dépendance externe) :
   ```sh
   python simuler.py atelier.exemple.json scenario.exemple.json
   python -m unittest -v
   ```
   Sous Windows, utilisez `py -3` si la commande `python` n’est pas disponible.
4. Si le test client ne tient pas, consignez pourquoi et passez à une autre piste. Pour une dépense réelle ou une prise de contact, décidez vous-même.

## Exemple fictif : un gabarit pour un bras robotisé
Plutôt que d’acheter un bras, le clone évalue un **plateau avec inserts sur mesure** pour un atelier qui en possède déjà un. Le premier test coûte 0 € : vérifier que les utilisateurs repositionnent souvent les mêmes objets et que l’un d’eux accepte de fournir des cotes et de discuter d’un prix. Le scénario fourni prévoit **200 € de caisse**, **20 € maximum pour un prototype** et **59 € de vente espérée**. Le calcul laisse **180 €** : la vente espérée ne compte pas comme un encaissement. Aucun client ni prix n’est présenté comme validé.

## Une interface, trois briques
- **Conversation privée** : un fil de type messagerie, avec les décisions et les dossiers. L’assistant peut lancer un échange lorsqu’un signal change une décision, pas pour annoncer qu’il travaille.
- **Veille et expérimentation** : sources publiques d’abord, réseaux sociaux uniquement sur autorisation explicite et en lecture seule. Pas de messages privés, de publications ni de démarchage automatique. Tester sur une copie ou en simulation.
- **Caisse et inventaire** : suivre le cash séparément des devis, et chiffrer le temps même quand on possède déjà les matériaux. Avant un réassort, vérifier la référence, la version, la compatibilité avec la machine et la disponibilité.

**Ce dépôt contient le kit reproductible et le calculateur hors ligne, pas une messagerie hébergée ni un agent connecté.** Pour passer en continu : ajouter un stockage privé, une file de messages et une tâche de fond qui reprend les messages non traités. Afficher le délai réel de relève ; ne pas présenter une relève périodique comme une réponse instantanée. Ne jamais donner à la tâche l’accès aux moyens de paiement ni la commande de l’imprimante.

## Comment juger le projet ?
Sur une semaine : combien de pistes abandonnées avant de dépenser ? Un client potentiel a-t-il accepté un prix ou fourni ses cotes ? La piste retenue tient-elle encore sans vente ? Une bonne semaine peut se terminer sans prototype si elle a évité une dépense inutile.

**Pour contribuer :** ouvrez une issue avec un secteur, une contrainte matérielle, un besoin documenté et le premier test que vous feriez. Ne publiez ni identifiants, ni données client, ni exports de réseaux sociaux.

## Documentation
| Vous voulez… | Commencez ici |
|---|---|
| Suivre un premier test pas à pas | [Mode d’emploi](docs/MODE-D-EMPLOI.md) |
| Voir des applications hors bijouterie | [Cas d’usage](docs/CAS-D-USAGE.md) |
| Adapter ce concept à une messagerie privée | [Architecture de référence](docs/ARCHITECTURE.md) |
| Vérifier les accès, la confidentialité et les limites | [Garde-fous](SECURITY.md) |
| Mesurer si le pilote fait gagner du temps | [Protocole de validation](docs/VALIDATION.md) |
| Savoir ce qui existe et ce qui reste à construire | [Feuille de route](docs/FEUILLE-DE-ROUTE.md) |
| Télécharger des exemples ou proposer une amélioration | [Contribuer](CONTRIBUTING.md) |

Il n’y a pas de licence de réutilisation déclarée dans cette version de relecture. Le propriétaire du dépôt doit en choisir une avant une diffusion qui invite à copier, modifier ou redistribuer le kit.
