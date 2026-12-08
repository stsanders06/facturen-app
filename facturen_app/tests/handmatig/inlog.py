"""Logt een Playwright-context in bij een draaiende app.

Vroeger sloegen deze scripts de inlog over met de kop van Home Assistant
(X-Ingress-Path). Die zijbalk is weg (2.12.0), dus nu loggen ze gewoon in.
Een lege datamap krijgt eerst het account; daarna inloggen met datzelfde.
"""
import re

NAAM = "demo"
WACHTWOORD = "demo-wachtwoord"


def log_in(context, basis):
    antwoord = context.request.get(basis + "/inloggen")
    kenmerk = re.search(r'name="csrf_token" value="([^"]+)"', antwoord.text()).group(1)
    gegevens = {"csrf_token": kenmerk, "naam": NAAM, "wachtwoord": WACHTWOORD,
                "nogmaals": WACHTWOORD, "onthoud": "ja"}
    # Zonder account stuurt /inloggen door naar /instellen; daar komt het account.
    doel = basis + ("/instellen" if "/instellen" in antwoord.url else "/inloggen")
    context.request.post(doel, form=gegevens)
    if "/inloggen" in context.request.get(basis + "/vandaag").url:
        raise SystemExit(f"Inloggen lukt niet. Bestaat er al een ander account dan {NAAM!r}?")
