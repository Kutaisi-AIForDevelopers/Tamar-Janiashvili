# hw-05 — OpenAI API / Structured Outputs

მე-5 კვირის დავალებები (`Materials/week 5/მე5 კვირის დავალებები.pdf`).

| # | დავალება | ფაილი | სირთულე |
|---|---|---|---|
| 1 | AI მოგზაურობის დამგეგმავი | `task1_travel_planner.py` | მარტივი |
| 2 | AI ინგლისური ენის მასწავლებელი | `task2_english_teacher.py` | საშუალო |

## რა გამოიყენება
- `client.responses.parse()` + `text_format=<Pydantic მოდელი>` → პასუხი მოდის `response.output_parsed`-ში, როგორც Python ობიექტი.
- `Field(description=...)`: მოდელს ეუბნება, რა უნდა ჩაწეროს თითოეულ ველში.
- დავალება 2 მუშაობს `while` ციკლში, `exit`-მდე.

## გაშვება
```bash
pip install openai pydantic python-dotenv
# .env ფაილში: OPENAI_API_KEY=sk-...
python task1_travel_planner.py
python task2_english_teacher.py
```

`.env` ფაილი GitHub-ზე არ იტვირთება (`.gitignore`).
