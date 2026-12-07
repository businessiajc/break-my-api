# break-my-api

You wrote a small JSON API. It works with the request you typed. This script sends the other ones.

Python 3.10+, standard library only. Nothing to install.

## Play

    git clone https://github.com/businessiajc/break-my-api
    cd break-my-api
    python server.py

In a second terminal, in the same folder:

    python attack.py

The starter server scores **2/13**. Five of the seven first bad requests get no answer at all, the other two are saved as if they were fine.
Edit `server.py`, restart it, run the attack again, until 13/13.

## The rules your server must follow

| Request | Expected |
|---|---|
| `GET /items` | 200, a JSON list |
| `POST /items` with `{"name": "Ana"}` | 201, name saved |
| broken JSON, empty body, bad `Content-Length`, not UTF-8 | 400, nothing saved |
| a list, a wrong field, a number or only spaces as name | 400, nothing saved |
| a 5,000 character name | 400 or 422, nothing saved |
| `Content-Length: 50000000` | 413, without waiting for the body |
| any unknown path with GET | 404 |

The limits (what counts as too long, too large) are choices made for this exercise, not a standard.

## Your own server

`attack.py` works with any language or framework, as long as it listens locally and follows the table: `python attack.py 5000`.
It only talks to `127.0.0.1`. Do not point tools like this at servers you do not own.

## Stuck?

`solution.py` is one answer (`python solution.py`). It is a learning server: no authentication, nothing kept after restart.

## Check the repository

    python test_all.py

Tested on Windows with Python 3.12. Other systems may report a dropped connection differently.

Code and text written with an AI assistant. MIT licence.
