# CareerLens-AI

**What can you prove on your résumé?** Compare a job brief with your experience and plan a practical next step.

Python 3.12 · Flask · Local interactive demo · JSON export

## Try it

The example detects Python and PostgreSQL as evidence of two of four requested skills. Add a line describing a Power BI dashboard and check that coverage rises to 75%.

```sh
python -m venv .venv
# Windows PowerShell activation is .venv\Scripts\Activate.ps1
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Open [the dashboard](http://127.0.0.1:8102/). Use Reset example to return to the demonstration data. No API key is required.

## How it works

```mermaid
flowchart TD
    A["Job and résumé"] --> B["Flask input checks"]
    B --> C["Skill evidence"]
    C --> D["Practice plan"]
    D --> E["Dashboard and JSON export"]
```

Paste a job and résumé excerpt into the separate inputs. A small alias list recognizes selected English and Bengali skill terms. Coverage counts unique matched job skills. A separate character TF-IDF cosine score measures wording overlap.

## API

With the app running, send the supplied sample from a second terminal in the project folder.

```sh
curl -H "Content-Type: application/json" --data-binary @example.json http://127.0.0.1:8102/api/analyze
```

The response includes metrics, columns, rows and a note. Invalid fields return HTTP 400. The request limit is 5 MB. Use trusted examples locally. The service has no authentication.

## Container

```sh
docker build -t careerlens-ai .
docker run --rm -p 127.0.0.1:8102:8102 careerlens-ai
```

The GitHub Actions workflow runs unit tests and builds the container on push and pull requests. It does not publish an image.

## Scope and credits

Why two scores? Mentioning SQL can satisfy the dictionary even when a résumé uses very different wording. Negation detection is incomplete and requirements have equal weights. Never use the score to shortlist people.

[Interview notes](INTERVIEW.md) · [Example input](example.json) · [Related work](https://github.com/huggingface/sentence-transformers)

Original educational implementation developed with AI assistance. The linked project is background reading. The runtime dependencies are listed in requirements.txt. Example data is fictional.
