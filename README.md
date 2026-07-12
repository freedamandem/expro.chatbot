# Chatbot IA Expro — Double Implémentation

Un chatbot de support client basé sur l'IA pour Expro, construit de deux 
façons différentes afin d'explorer une approche no-code et une approche 
codée pour un même problème.

## 🎯 Objectif du projet

Ce projet explore comment construire un chatbot IA capable de répondre à 
des questions sur une entreprise (Expro, un groupe international de 
services énergétiques) en s'appuyant sur une base de connaissances 
définie — implémenté une fois avec une plateforme no-code (Botpress) et 
une fois entièrement codé (Python/Flask), afin de comparer la rapidité 
de développement, le niveau de contrôle, et l'architecture technique.

## 🧩 Implémentations

### 1. Botpress (no-code)
- Construit avec le studio visuel de Botpress et son module natif de 
  Knowledge Base
- Source de connaissances : contenu du site expro.com
- Prompt système personnalisé pour le ton, le formatage, et la gestion 
  des cas particuliers (erreur, timeout, fin de conversation)
- Déployé sous forme de widget de chat intégré
- 👉 [Démo live]([[À COMPLÉTER](https://cdn.botpress.cloud/webchat/v3.6/shareable.html?configUrl=https://files.bpcontent.cloud/2026/07/08/10/20260708103758-7E16C8L9.json)])
- 📁 [Code](./botpress-version)

**Pourquoi Botpress :** prototypage rapide, RAG intégré (pas besoin de 
configurer un vector store manuellement), pratique pour itérer 
rapidement sur le prompt et le comportement du bot.

### 2. Flask (codé)
- Backend Python personnalisé appelant l'API Groq (modèle Llama 3.3, 
  gratuit)
- Base de connaissances structurée manuellement et injectée dans le 
  prompt système
- Frontend HTML/JS simple qui appelle l'API Flask
- Déployé sur Render
- 👉 [Démo live](https://expro-chatbot.onrender.com)
- 📁 [Code](./flask-version)

**Pourquoi aussi le coder :** contrôle total sur la logique, meilleure 
compréhension de ce qui se passe "sous le capot" (appels API, structure 
du prompt, gestion des erreurs) — sans dépendre d'une plateforme tierce.

> ⚠️ Remarque : la version Flask est hébergée sur le tier gratuit de 
> Render, qui met le service en veille après ~15 minutes d'inactivité. 
> La première requête après une période d'inactivité peut prendre 
> 30 à 50 secondes avant de répondre.

## 🛠️ Stack technique
- **Botpress** — constructeur de bot visuel, Knowledge Base / RAG natif
- **Python / Flask** — backend API REST
- **Groq API** — inférence LLM gratuite (Llama 3.3)
- **HTML / CSS / JS** — frontend
- **Render** — déploiement du backend

## 🧠 Choix de conception clés
- **Réponses ancrées uniquement** : les deux versions sont instruites à 
  répondre strictement à partir de la base de connaissances et à dire 
  explicitement quand une information n'est pas disponible, afin 
  d'éviter les hallucinations.
- **Règles de formatage** : les réponses sont volontairement courtes et 
  structurées (listes à puces, paragraphes courts) plutôt qu'en blocs 
  de texte denses.
- **Gestion des erreurs / timeout / fallback** : les deux versions 
  gèrent proprement les échecs d'appel API, l'inactivité utilisateur, 
  et les questions hors-sujet.

## 🚀 Améliorations futures
- Ajouter un vrai vector store (RAG) à la version Flask pour gérer des 
  bases de connaissances plus volumineuses
- Ajouter une mémoire de conversation sur plusieurs messages
- Ajouter des statistiques basiques sur les questions les plus posées

## 👤 Auteur
Omar Elghali — Étudiant ingénieur à Polytech Lyon, à la recherche d'un 
contrat d'alternance de 3 ans (Ingénieur IA & Automatisation), à partir 
de septembre 2026.
[LinkedIn](https://www.linkedin.com/in/omar-elghali-406246355/)
