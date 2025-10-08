up:
	cd deploy && docker compose up -d --build

down:
	cd deploy && docker compose down -v

logs:
	cd deploy && docker compose logs -f --tail=150
