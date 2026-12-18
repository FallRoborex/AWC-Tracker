# AWC Tracker
 
A website for tracking [AniList](https://anilist.co) anime watching challenges. Pick an anime for each slot in a challenge, follow your progress, and get suggestions for the slots you're stuck on.
 
> **Status:** early development. The features below are planned, not finished. "AWC Tracker" is a working name.
 
## Planned features
 
- **Track challenges:** see every slot, the anime you picked for it, and what's left.
- **Automatic progress:** slot statuses and dates come from your AniList.
- **Rule checking:** find out whether an anime fits a slot, and why.
- **Suggest:** get a list of anime that fit a slot, starting with your planning list.
 
The app never changes your AniList.
 
## Built with
 
- Python 3.13 and Django 6.1
- PostgreSQL 17
- Docker
 
HTMX and Tailwind CSS are planned for the interface.
 
## Run it locally
 
You need [Docker](https://docs.docker.com/get-started/get-docker/) with Docker Compose.
 
From the project folder:
 
```bash
docker compose up --build
```
 
In a second terminal, set up the database:
 
```bash
docker compose exec web python manage.py migrate
```
 
Then open <http://localhost:8000>.
 
## Deployment
 
The Docker setup here is for local development only. It uses Django's development server and a placeholder password, so don't put it on a public server.
 
---
 
This is an unofficial project and is not affiliated with AniList or the Anime Watching Club.
 