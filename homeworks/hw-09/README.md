# hw-09 — სემანტიკური ძიება

პროგრამა პოულობს მაღაზიის პროდუქტს ინგლისური აღწერით და არა ID-ით (`text-embedding-3-small`).

## ფაილები

- `embeddings.py` — ამოცანები 1 და 2: `get_embeddings`, `cosine_similarity`
- `search.py` — ამოცანა 3: `build_index`, `semantic_search`
- `main.py` — სამივე ამოცანის გამოცდა
- `task2_table.md` — მე-2 ამოცანის ქულების ცხრილი
- `products.py` — 15 პროდუქტი (ლექტორის ფაილი)
- `.env.example` — API გასაღების ნიმუში

## გაშვება

```bash
pip install -r requirements.txt
cp .env.example .env
python3 main.py
```

გაშვებამდე `.env`-ში ჩაწერეთ თქვენი `OPENAI_API_KEY`. პროგრამის დასასრულებლად აკრიფეთ `exit`.
