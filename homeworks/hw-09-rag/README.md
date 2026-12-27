# hw-09-rag — ბოტი, რომელიც წესებს კითხულობს (RAG)

ბოტი მაღაზიის დოკუმენტებში საჭირო ადგილს პოულობს და მის მიხედვით ქართულად პასუხობს, წყაროს მითითებით.

## ფაილები

- `rag.py` — ამოცანები 1–3: `split_text`, `build_chunks`, `make_prompt`, `answer`
- `main.py` — ჩატი
- `task3_table.md` — მე-3 ამოცანის შევსებული ცხრილი
- `documents.py`, `search.py` — დოკუმენტები და მზა ძიება (ლექტორის ფაილები)
- `.env.example` — API გასაღების ნიმუში

## გაშვება

```bash
pip install -r requirements.txt
cp .env.example .env
python3 main.py
```

გაშვებამდე `.env`-ში ჩაწერეთ თქვენი `OPENAI_API_KEY`. კითხვები ინგლისურად დაწერეთ. პროგრამის დასასრულებლად აკრიფეთ `exit`.
