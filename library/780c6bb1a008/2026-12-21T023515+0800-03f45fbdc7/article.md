# FreeLLMAPI : Claude Code branché sur des centaines de modèles gratuits

https://higgsfield.ai/@quentiniai/blogs/freellmapi-claude-code

Un développeur a publié sur GitHub FreeLLMAPI : un outil qui branche Claude Code sur des centaines de modèles d'IA gratuits, derrière une seule adresse. En additionnant toutes les offres gratuites, le projet estime le total à environ 10 milliards de tokens par mois. Et quand un modèle atteint sa limite, il bascule tout seul sur le suivant, sans couper ta session.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NWvRB16fKt7oQQtETOL2zR45Fd%2F1ff70f43-5f26-4582-b9d0-bb8bff0edb44.jpg&w=1280&q=85>)




## Ce que ça fait vraiment

- Il regroupe 87 fournisseurs gratuits (Google AI Studio, Groq, OpenRouter, Mistral…) et plus de 700 familles de modèles : Gemini, Mistral, Qwen, DeepSeek, GLM et d'autres.
- Quand un modèle est à sa limite, il passe au meilleur modèle encore disponible.
- Avant de changer, il laisse une note de passation au nouveau modèle pour qu'il reprenne là où tu en étais.
- Ce n'est pas le modèle Claude qui devient gratuit : c'est l'outil Claude Code qui tourne avec d'autres modèles gratuits.

## Ce qu'il te faut

- Docker installé sur ton ordinateur
- Claude Code
- Un compte gratuit chez les fournisseurs que tu veux utiliser, pour récupérer leurs clés

## Étape 1 : installe FreeLLMAPI

Le dépôt : github.com/tashfeenahmed/freellmapi

<https://github.com/tashfeenahmed/freellmapi>

Dans un terminal :

curl -fsSL https://freellmapi.co/install.sh | bash

<https://freellmapi.co/install.sh>

## Étape 2 : ajoute tes clés gratuites

Ouvre http://localhost:3001 et colle tes clés (Google AI Studio, Groq, OpenRouter, Mistral…) dans l'onglet Keys. Plus tu ajoutes de fournisseurs, plus tu as de tokens gratuits. L'outil te donne ensuite une clé unique qui les regroupe toutes.

## Étape 3 : branche Claude Code dessus

npx freellmapi setup-claude --url http://localhost:3001 --api-key TA_CLÉ_UNIFIÉE

Relance Claude Code : il passe maintenant par tes modèles gratuits.

## À savoir avant de l'utiliser

- C'est fait pour tester et pour un usage perso, pas pour un vrai produit.
- Tes messages partent directement chez les fournisseurs que tu actives. Sur certaines offres gratuites, comme celle de Gemini, ils peuvent servir à améliorer leurs modèles : n'y mets jamais de données sensibles.
- La qualité baisse en fin de journée quand les meilleurs modèles ont atteint leur quota.

## Bonus : les visuels, eux, ne passent pas par là

Les modèles gratuits écrivent du code et du texte, pas tes images ni tes vidéos. Pour ça, branche Higgsfield dans Claude Code : Claude génère les visuels de ton projet dans la même session. Ou crée-les directement sur Higgsfield.

<https://higgsfield.ai/mcp?tab=claude-code&fpr=quentin-iai>

<https://higgsfield.ai/?fpr=quentin-iai>

Plus d'outils comme celui-ci sur Instagram : @quentin.iai

<https://www.instagram.com/quentin.iai/>