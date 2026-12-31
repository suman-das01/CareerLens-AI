# Explain CareerLens-AI

## Walkthrough

1. Start with the question “What can you prove on your résumé?”
2. Open example.json. Explain which data the user supplies.
3. Trace the request from app.py into engine.py. Paste a job and résumé excerpt into the separate inputs. A small alias list recognizes selected English and Bengali skill terms. Coverage counts unique matched job skills. A separate character TF-IDF cosine score measures wording overlap.
4. Demonstrate one change. The example detects Python and PostgreSQL as evidence of two of four requested skills. Add a line describing a Power BI dashboard and check that coverage rises to 75%.
5. Run python -m unittest -v and explain one boundary case from test_app.py.

## Design trade-off

Why two scores? Mentioning SQL can satisfy the dictionary even when a résumé uses very different wording. Negation detection is incomplete and requirements have equal weights. Never use the score to shortlist people.

## Next experiment

Label pairs of job requirements and evidence spans. Compare dictionary recall with a multilingual embedding baseline and review false matches.

## Practice in Bengali

প্রথমে নিজের ভাষায় সমস্যাটা বলো। তারপর একটি input বদলে output কীভাবে বদলাবে অনুমান করো। ফলাফল দেখে ব্যাখ্যা করো। কোন অংশ নিজে যাচাই করেছ আর কোন অংশে AI-এর সাহায্য নিয়েছ সেটাও বলো।
