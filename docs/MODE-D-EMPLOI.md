# Mode d’emploi

## 1. Décrire l’atelier
Copiez `atelier.exemple.json` vers `atelier.local.json`. Indiquez une caisse fictive en centimes (20 000 = 200 €), le temps disponible, les outils réellement installés, le stock et les frontières à ne pas franchir. Pour une imprimante, ajoutez si possible le modèle exact, le volume, les matériaux et leurs références. « Inconnu » vaut mieux qu’une supposition. Les fichiers `*.local.json` sont ignorés par Git.

## 2. Donner une mission, pas un produit
Dans une conversation privée, fournissez le [mandat](../MANDAT.md) et votre inventaire non sensible. Exemple : « Avec le stock actuel et six heures cette semaine, propose deux débouchés hors de mes ventes habituelles. Pour chacun, trouve un signal public daté et un test gratuit. Si aucun ne tient, ne recommande rien. » Un assistant sans recherche web doit recevoir des sources ou marquer le signal comme non vérifié.

## 3. Transformer la piste en scénario
Copiez `scenario.exemple.json` vers `scenario.local.json`. Pour chaque ligne, utilisez `cout` ou `vente_esperee`, un libellé et des centimes entiers. Saisissez les sorties de caisse dans l’ordre où elles se produiraient. Le calculateur refuse un solde négatif, même si une vente espérée figure avant le coût.

```sh
python simuler.py atelier.local.json scenario.local.json
```

Le calculateur ne fait ni comptabilité ni transaction. Ajoutez une estimation du temps, des ratés, des commissions et de la livraison dans le dossier. Les sorties qui consomment du stock existant ne sont pas un nouvel achat ; notez quand même la quantité consommée et le coût de remplacement dans l’analyse de marge.

## 4. Décider
Demandez : « Quel fait te ferait abandonner ? » Relisez la source et le prix plancher. Tant qu’un acheteur n’a pas donné de signal concret, ne confondez pas la faisabilité et la volonté de payer. Faites une petite expérience, consignez le résultat, puis actualisez les hypothèses.

### Dépannage
- **Caisse dépassée** : retirer ou fractionner une étape ; ne pas inscrire un revenu hypothétique comme encaissé.
- **Résine inconnue** : suspendre l’estimation d’achat ; vérifier la formulation exacte, le profil logiciel et la disponibilité.
- **Pas de réseau privé connecté** : ce n’est pas bloquant ; commencez avec des demandes publiques et vos observations anonymisées.
- **Attente en messagerie** : le kit ne fournit pas de service de réponse. Dans une intégration périodique, afficher l’heure de dernière relève et les messages en attente.
