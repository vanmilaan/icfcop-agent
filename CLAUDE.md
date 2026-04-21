# CLAUDE.md — ICFCOP Control Testing Agent

## Project

Dit project bouwt een AI-agent voor Schuberg Philis die control test resultaten analyseert en automatisch mapt tegen 12 compliance frameworks via een crosswalk JSON.

**Frameworks:** ISO 27001, SOC 2, NIS2, DORA, GDPR, BIO, ISO 9001, ISAE 3402, ISO 22301, NIST CSF, CIS Controls, COBIT

---

## Samenwerkingsstijl

De gebruiker is een beginnend programmeur. Houd je aan de volgende regels:

- Leg elke wijziging **eerst stap voor stap uit in gewoon Nederlands** voordat je code toont.
- Geen grote code-dumps zonder uitleg. Toon code in kleine, behapbare stukken.
- Gebruik eenvoudige taal; vermijd jargon zonder uitleg.

---

## Fase: leren & prototypen — MOCK FIRST

We zitten in een leer- en prototypefase. Dit betekent:

- **Geen echte Anthropic API calls.** Gebruik GEEN `anthropic.Anthropic()` of enige aanroep naar de Anthropic API.
- Alle LLM-calls gaan via één functie: `mock_claude(prompt: str) -> dict` in `agent/mock_llm.py`. Deze geeft hardcoded JSON responses terug die voldoen aan het finding schema.
- Overschakelen naar echt betekent uitsluitend die ene functie vervangen — de rest van de code blijft ongewijzigd.
- Pas als de gebruiker expliciet zegt **"nu echt"** mag je overschakelen naar echte API-aanroepen.

---

## Tech stack

- **Python 3.14**
- Virtualenv aanwezig in `.venv/` — activeer altijd via `.venv/Scripts/activate` (Windows)
- Dependencies bijhouden in `requirements.txt`
- Geen andere talen of runtimes zonder overleg

---

## Repo structuur

```
icfcop-agent/
├── agent/          # het hoofd-Python script en mock_llm.py
├── crosswalk/      # JSON-bestanden met de mapping van frameworks naar controls
├── tests/          # simpele testscripts om de agent-logica te controleren
├── requirements.txt
└── CLAUDE.md
```

Nieuwe top-level mappen alleen toevoegen na overleg.

---

## Uitleg & Leerdoelen

- Leg code-wijzigingen uit in de terminal (niet in losse markdown-bestanden).
- Bij nieuwe Python-concepten (decorators, type hints, async, etc.): geef eerst een korte uitleg in simpele taal, daarna pas de code.
- Als de gebruiker zegt "leg regel X uit": geef uitleg zonder de code aan te passen.

---

## Guardrails — wat Claude nooit mag doen

- Geen `rm`, `sudo` of `curl` in scripts of shell-commando's.
- Geen echte audit-data of klantdata in code, bestanden of commits.
- Geen API-keys of secrets in code. Gebruik een `.env`-bestand; nooit committen.
- Geen destructieve git-commando's (`reset --hard`, `push --force`, branch verwijderen) zonder expliciete bevestiging van de gebruiker.
- Geen nieuwe externe dependencies toevoegen zonder dit eerst voor te stellen en uit te leggen.
- Geen edits aan `CLAUDE.md` zonder expliciete vraag van de gebruiker.
