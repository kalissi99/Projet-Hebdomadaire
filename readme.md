# XOR_MUTATOR

## Description

`XOR_MUTATOR` est un projet conçu pour effectuer des mutations de données basées sur l'opération XOR. Il est généralement utilisé pour encoder, décoder ou obfusquer des données en appliquant l'opération XOR avec une clé spécifiée. Cet outil peut être utile dans divers contextes, tels que la recherche en sécurité, la transformation de données ou les tests.

## Fonctionnalités

- Effectuer des opérations XOR sur des données d'entrée.
- Support des clés XOR personnalisées.
- Intégration flexible dans d'autres projets.

## Utilisation

1. **Données d'entrée** : Fournissez les données que vous souhaitez muter.
2. **Spécifiez une clé XOR** : Choisissez une clé pour appliquer l'opération XOR.
3. **Exécutez la mutation** : Lancez l'outil pour générer le résultat muté.

### Exemple

```plaintext
Données d'entrée :  Hello, World!
Clé XOR :           0x42
Données de sortie : Résultat muté
```

## Explication du Code

Le fichier `xor_modifier.py` contient le script principal pour effectuer la mutation XOR. Voici une explication des principales parties du code :

1. **Fonction `xor_mutation`** :
   - Lit un fichier binaire d'entrée.
   - Applique l'opération XOR sur une plage d'octets spécifiée (ou sur tout le fichier si aucune plage n'est définie).
   - Écrit le résultat muté dans un fichier de sortie.

2. **Arguments de la ligne de commande** :
   - `--input` : Chemin du fichier d'entrée.
   - `--output` : Chemin du fichier de sortie.
   - `--mask` : Masque XOR à appliquer (exemple : `0x42`).
   - `--start` et `--end` : Plage d'octets à muter (facultatif).

3. **Exemple d'exécution** :
   ```bash
   python xor_modifier.py --input fichier.bin --output fichier_muté.bin --mask 0x42 --start 10 --end 50
   ```
   Cet exemple applique un XOR avec le masque `0x42` sur les octets 10 à 50 du fichier `fichier.bin` et enregistre le résultat dans `fichier_muté.bin`.

## Installation

Clonez le dépôt sur votre machine locale :

```bash
git clone <repository-url>
```

Accédez au répertoire du projet :

```bash
cd XOR_MUTATOR
```

# XOR Mutator Project

## Introduction
Ce projet implémente un outil de manipulation de fichiers basé sur l'opération XOR. Il permet de modifier des fichiers d'entrée (images ou textes) pour produire des fichiers de sortie modifiés, en utilisant une clé XOR.

## Structure du projet

- **xor_project/** : Contient les fichiers et le script principal.
  - `input_payload.jpg` : Exemple de fichier image d'entrée.
  - `input_payload.txt` : Exemple de fichier texte d'entrée.
  - `output_payload.jpg` : Fichier image de sortie généré après modification.
  - `output_payload.txt` : Fichier texte de sortie généré après modification.
  - `xor_modifier.py` : Script Python principal qui effectue les opérations XOR sur les fichiers.
- **test.ipynb** : Notebook Jupyter pour tester et démontrer les fonctionnalités du projet.
- **readme.md** : Ce fichier, qui documente le projet.

## Utilisation

1. Assurez-vous d'avoir Python installé sur votre machine.
2. Exécutez le script `xor_modifier.py` en ligne de commande pour modifier un fichier d'entrée.
   ```bash
   python xor_project/xor_modifier.py <input_file> <output_file> <xor_key>
   ```
   - `<input_file>` : Chemin vers le fichier d'entrée.
   - `<output_file>` : Chemin vers le fichier de sortie.
   - `<xor_key>` : Clé XOR utilisée pour la modification.

## Exemple

### Entrée
- Fichier : `input_payload.txt`
- Contenu : `Hello, World!`
- Clé XOR : `123`

### Commande
```bash
python xor_project/xor_modifier.py xor_project/input_payload.txt xor_project/output_payload.txt 123
```

### Sortie
- Fichier : `output_payload.txt`
- Contenu : Texte modifié basé sur l'opération XOR.

## Remarques
- Ce projet est conçu pour des fins éducatives et de démonstration.
- Assurez-vous de sauvegarder vos fichiers originaux avant de les modifier.

## Contribution

Les contributions sont les bienvenues ! N'hésitez pas à soumettre des problèmes ou des pull requests pour améliorer le projet.

## Licence

Ce projet est sous licence MIT. Consultez le fichier `LICENSE` pour plus de détails.
