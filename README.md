# Nocturne backend

The API behind Nocturne, a mobile app that turns a mood, a few genres and a short prompt into an original instrumental track.

## Features

- Generates a melody with GPT-4o from the listener's mood, genres and description, plus a one-word title for the song
- Renders the melody to a MIDI file, then to audio with FluidSynth
- Uploads each track to IPFS through Pinata and stores the link with the request
- REST endpoints for users, songs, genres and generation requests, backed by SQLite
- Ships as a Docker image

This repo is the backend only; it has no UI of its own, so there is no screenshot.

## Tech stack

- Python 3.9, Flask, Flask-SQLAlchemy, SQLite
- OpenAI API (GPT-4o) for melody generation
- MIDIUtil and midi2audio (FluidSynth) for rendering audio
- Pinata (IPFS) for file hosting
- Docker

## API

| Method | Path | What it does |
| --- | --- | --- |
| `GET`, `POST` | `/api/users/` | List or create users |
| `GET`, `DELETE` | `/api/users/<id>/` | Get or delete a user |
| `GET`, `POST` | `/api/songs/` | List or create songs |
| `GET`, `DELETE` | `/api/songs/<id>/` | Get or delete a song |
| `GET`, `POST` | `/api/genres/` | List or create genres |
| `GET`, `DELETE` | `/api/genres/<id>/` | Get or delete a genre |
| `GET`, `POST` | `/api/queries/` | List requests, or generate a new track (`mood`, `genres`, `query`, `user_id`) |
| `GET`, `DELETE` | `/api/queries/<id>/` | Get or delete a request |

## Run locally

You need Python 3.9+, [FluidSynth](https://www.fluidsynth.org/) with a SoundFont, an OpenAI API key and a Pinata JWT.

```bash
git clone https://github.com/JoshD94/nocturne-backend.git
cd nocturne-backend/src
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=...
export PINATA_JWT=...
python3 app.py
```

The API listens on http://localhost:8000.

With Docker:

```bash
cd src
docker build -t nocturne-backend .
docker run -p 8000:8000 -e OPENAI_API_KEY -e PINATA_JWT nocturne-backend
```

## License

[MIT](LICENSE)
