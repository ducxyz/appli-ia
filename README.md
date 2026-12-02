# appli-ia

Assistant IA local : une interface de chat (Streamlit) qui interroge un modèle de langage servi par Ollama.
Les deux tournent dans des conteneurs lancés par Docker Compose, sans clé API ni compte externe.

## Lancer le projet

```bash
docker compose up -d --build
docker compose exec ollama ollama pull llama3.2:1b
```

Le `pull` n'est à faire qu'une seule fois : le modèle (environ 1,3 Go) est gardé dans le volume `ollama-data`.

L'interface est ensuite disponible sur http://localhost:8501

## Réglages

Dans `docker-compose.yml`, service `web` :

- `MODEL` : le modèle utilisé par le chat
- `SYSTEM_PROMPT` : le rôle donné à l'assistant

## Arrêter

```bash
docker compose down
```

Attention, `docker compose down -v` supprime aussi le volume, donc le modèle.
