# Architecture de référence

Cette page décrit **comment implémenter** le concept. Le dépôt ne fournit que le mandat, des exemples et le calcul de caisse. Les briques service, interface, intégrations, notifications et stockage persistant restent à adapter.

```mermaid
flowchart LR
  A[Propriétaire] --> B[Fil privé]
  B --> C[File de demandes]
  C --> D[Agent de décision]
  W[Veille publique ou lecture seule autorisée] --> D
  I[Inventaire et caisse fictive] --> D
  D --> E[Contrôles de caisse et de permissions]
  E --> B
  E --> V[Proposition soumise à l'humain]
```

## Contrats minimaux
- **Message** : identifiant unique, date, rôle, texte, identifiant de la demande à laquelle il répond, statut d’attente. Une seule réponse enregistrée par demande et par tentative validée.
- **Opportunité** : problème, audience, sources datées, concurrence, coût direct, temps estimé, incertitudes, seuil d’abandon, prochaine action.
- **Scénario** : inventaire versionné, sorties simulées ordonnées, solde minimal, ventes espérées séparées. L’agent suggère ; le contrôle de caisse tranche.
- **Tâche de fond** : traite les demandes non répondues, reprend après interruption, évite les doublons, ne notifie que sur nouveau signal utile. Afficher la cadence effective et permettre l’arrêt.

## Trois niveaux d’intégration
1. **Manuel** : fil privé existant + fichiers locaux. Suffisant pour valider la mécanique.
2. **Pilote** : file persistante, contrôle d’accès unique, relèves périodiques et journal. Ne connecter ni machine, ni paiement.
3. **Extension** : exports ou accès en lecture seule séparés et révocables. Un canal externe, une dépense ou une action physique demande un contrôle humain explicite. Garder la simulation utilisable même sans ces extensions.

Invariants d’implémentation : authentifier séparément le propriétaire et la tâche de fond ; limiter la portée des accès ; vérifier chaque action côté serveur ; conserver et montrer les erreurs ; séparer les sorties numériques des commandes physiques.
