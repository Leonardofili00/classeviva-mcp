# Classeviva MCP Server

Questo server MCP fornisce accesso al registro scolastico Classeviva, consentendo di recuperare l'agenda e le lezioni.

## Prerequisiti

- Python 3.12+
- uv (gestore di pacchetti Python)

## Installazione Dipendenze

### Con uv (consigliata)

```bash
uv sync
```

Il file `requirements.txt` contiene:
- `mcp[cli]>=1.2.0`: Server MCP con supporto CLI
- `Classeviva`: Libreria Python per interfacciarsi con Classeviva

## Configurazione Credenziali

Imposta le variabili d'ambiente con le tue credenziali Classeviva:

**Opzione 1: Aggiungi al ~/.bashrc**

```bash
echo 'export CV_USER="tuo_username"' >> ~/.bashrc
echo 'export CV_PASS="tua_password"' >> ~/.bashrc
source ~/.bashrc
```

**Opzione 2: File .env**

Crea un file `.env` nella cartella del progetto:

```
CV_USER=tuo_username
CV_PASS=tua_password
```

## Aggiungere il Server MCP

Nel tuo file di configurazione MCP:

```json
{
  "mcpServers": {
    "classeviva": {
      "command": "uv",
      "args": [
        "run",
        "--directory",
        "percorso/alla/cartella/del/progetto",
        "mcp",
        "run",
        "server.py"
      ],
      "exposure": "direct",
      "description": "Provides access to the Classeviva school registry."
    }
  }
}
```

## Strumenti Disponibili

### `getAgendaFromTo`
Recupera l'agenda tra due date.

**Parametri:**
- `from_date`: Data di inizio (formato YYYY-MM-DD)
- `to_date`: Data di fine (formato YYYY-MM-DD)

**Ritorna:** Lista di eventi con giorno della settimana, data, orario, tipo, note e autore.

### `getLessonsFromTo`
Recupera le lezioni tra due date.

**Parametri:**
- `from_date`: Data di inizio (formato YYYY-MM-DD)
- `to_date`: Data di fine (formato YYYY-MM-DD)

**Ritorna:** Lista di lezioni con giorno della settimana, data, orario, tipo, note e autore.

## ToDo list
- [x] Agenda
- [x] Lezioni
- [ ] Materiali
- [ ] Bacheca
- [ ] Voti
