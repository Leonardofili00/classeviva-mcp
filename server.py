from mcp.server import MCPServer
import classeviva
import os
import asyncio
from datetime import datetime

mcp = MCPServer("classeviva")

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

utente = classeviva.Utente(os.environ.get('CV_USER'), os.environ.get('CV_PASS'))
utente()


def clean(events: list[dict]) -> list[dict]:
    """Keep only the useful fields and add the day of the week."""
    result = []
    for e in events:
        start = datetime.fromisoformat(e["evtDatetimeBegin"])
        end = datetime.fromisoformat(e["evtDatetimeEnd"])

        if e.get("isFullDay"):
            time = "all day"
        else:
            time = f"{start:%H:%M}-{end:%H:%M}"

        result.append({
            "weekday": WEEKDAYS[start.weekday()],
            "date": start.strftime("%Y-%m-%d"),
            "time": time,
            "type": e.get("evtCode"),
            "notes": e.get("notes"),
            "author": e.get("authorName"),
        })
    return result


@mcp.tool()
async def getAgendaFromTo(from_date: str, to_date: str):
    """Get agenda between two dates (expected format: YYYY-MM-DD)."""
    events = await utente.agenda_da_a(from_date, to_date)
    return clean(events)


@mcp.tool()
async def getLessonsFromTo(from_date: str, to_date: str):
    """Get lessons between two dates (expected format: YYYY-MM-DD)."""
    lessons = await utente.lezioni_da_a(from_date, to_date)
    return clean(lessons)