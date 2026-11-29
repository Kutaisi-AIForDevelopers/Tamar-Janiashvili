# კვირა 05 — თეორია (29.11.2026)
წყარო: `Kutaisi-AIForDevelopers/Materials/week 5` — 2 პრეზენტაცია + ლექტორის კოდი.

---

## 1. Backend, APIs & Generative AI

### Backend-ის როლი
- **Frontend** აჩვენებს მონაცემებს, **Backend** ამოწმებს წვდომას და ასრულებს ლოგიკას.
- მათ შორის კავშირი: **HTTP request → HTTP response**.
- **HTTP API** განსაზღვრავს, რისი თხოვნა შეუძლია frontend-ს backend-ისთვის.

### HTTP request / response
| კლიენტი აგზავნის | Backend აბრუნებს |
|---|---|
| Method + path, headers, (body) | Status, headers, (body) |
| `GET /notes/42`, `Accept: application/json` | `200 OK`, `{"title":"Volcano notes"}` |

თუ ჩანაწერი არ არსებობს: `404 Not Found`.

### HTTP მეთოდები (notes API)
| Method | Path | მოქმედება |
|---|---|---|
| GET | `/notes/42` | წაკითხვა |
| POST | `/notes` | შექმნა |
| PUT | `/notes/42` | მთლიანად ჩანაცვლება |
| PATCH | `/notes/42` | ნაწილობრივ განახლება |
| DELETE | `/notes/42` | წაშლა |

### OpenAI API გამოძახება შიგნიდან
```http
POST https://api.openai.com/v1/responses
Authorization: Bearer <server key>
Content-Type: application/json

{
  "model": "gpt-5-mini",
  "instructions": "Summarize in one sentence.",
  "input": "Volcanoes can release both gas and ash."
}
```
- გასაღები (API key) მხოლოდ **სერვერზე** ინახება და არასდროს frontend-ში.
- Python SDK (`client.responses.create/parse`) იმავე HTTP მოთხოვნას აგზავნის.

### Generative AI და LLM
- Generative AI ქმნის კონტენტს: ტექსტს, სურათს, აუდიოს.
- **LLM**: Prompt → მოდელი → გენერირებული ტექსტი. მოდელი **ყოველ ჯერზე შემდეგ token-ს წინასწარმეტყველებს**.
- **Token**: სიტყვა, სიტყვის ნაწილი ან პუნქტუაცია (`Hello` `,` ` world` `!`; ჰარიც ითვლება).
- **სწავლება**: კონტექსტი → შემდეგი token-ის პროგნოზი → შედარება სწორ პასუხთან → წონების კორექცია → გამეორება.
- **გენერაცია**: კანდიდატების შეფასება → token-ის არჩევა → დამატება → გამეორება.

---

## 2. Prompt-ის არსი და მკაფიო ინსტრუქცია

- **Prompt**: შეკითხვა, ინსტრუქცია ან კონტექსტი კონკრეტული შედეგისთვის.
- **Prompt engineering**: შექმნა → გამოცდა → შეფასება → გაუმჯობესება.

### Context Window
ერთ მოთხოვნაში მოდელი ხედავს: სისტემურ ინსტრუქციას, საუბრის ისტორიას, დოკუმენტებს და მიმდინარე მოთხოვნას. **ფანჯრის გარეთ დარჩენილს ვერ დაეყრდნობა.**

### მკაფიო Prompt-ის 4 საყრდენი
1. **მოქმედება**: რა გააკეთოს? (შეაჯამე, შეადარე, დაწერე)
2. **აუდიტორია**: ვისთვის? (დამწყები, მშობელი, მომხმარებელი)
3. **მოცულობა**: რამდენი? (5 პუნქტი, 150 სიტყვამდე)
4. **ფორმატი/შეზღუდვა**: როგორ? (ცხრილი, მარტივი ენა, ქართულად)

> ბუნდოვანი: „მომიყევი საქართველოს შესახებ.“
> მკაფიო: „მეშვიდე კლასელისთვის, ~100 სიტყვით, ახსენი საქართველოს 3 გეოგრაფიული თავისებურება, მარტივი ენით, ჩამონათვალად.“

### ეფექტური Prompt-ის პრინციპები
- დაიწყე მოქმედების ზმნით; მიეცი მხოლოდ საჭირო კონტექსტი.
- მიუთითე აუდიტორია, ენა, ტონი, ფორმატი და მოცულობა.
- დიდი ამოცანა დაყავი ნაბიჯებად; საჭიროებისას დაამატე მაგალითი.
- შეაფასე პასუხი და **ერთი ცვლილებით** გააუმჯობესე.
- გადაამოწმე ფაქტები; **კონფიდენციალური მონაცემები არ ჩასვა**.

### გავრცელებული შეცდომები
| შეცდომა | მაგალითი |
|---|---|
| გადატვირთული მოთხოვნა | ბევრი დაუკავშირებელი ამოცანა ერთ prompt-ში |
| წინააღმდეგობრივი წესები | „დეტალურად, მაგრამ 10 სიტყვით“ |
| ბუნდოვანი შედეგი | „გამიკეთე ანალიზი“, ფორმატის გარეშე |

**გამოსავალი:** გაამარტივე, შეათანხმე წესები, წინასწარ მიუთითე ფორმატი.

---

## 3. Structured Outputs (ლექტორის კოდიდან)

```python
from openai import OpenAI
from pydantic import BaseModel, Field

class CalendarEvent(BaseModel):
    name: str
    date: str
    participants: list[str] = Field(description="მონაწილეების სახელები")

response = client.responses.parse(
    model="gpt-6-luna",
    instructions="Extract the event information.",
    input=[{"role": "user", "content": "Alice and Bob are going to a science fair on Friday."}],
    text_format=CalendarEvent,
)
event = response.output_parsed   # CalendarEvent ობიექტი
print(event.name, event.participants)
```

| ცნება | მნიშვნელობა |
|---|---|
| `responses.parse()` | `create()`-ის ნაცვლად: პასუხს Pydantic სქემით აბრუნებს |
| `text_format=` | რომელი Pydantic კლასის მიხედვით დაბრუნდეს |
| `output_parsed` | მზა Python ობიექტი (JSON-ის ხელით parse არ გჭირდება) |
| `Field(description=)` | მოდელისთვის მინიშნება, რა ჩაწეროს ველში |
| `Literal["easy","medium","hard"]` | მხოლოდ ჩამოთვლილი მნიშვნელობებიდან ერთ-ერთი |
| `int \| None` | ველი შეიძლება ცარიელი იყოს (მაგ. ქულა ბოლომდე) |
| Chain of thought | სქემაში `steps: list[str]` ველი `final_answer`-მდე, ჯერ მსჯელობა, მერე პასუხი |
| ისტორია | `messages` სია; ყოველ ციკლზე `user` და `assistant` ემატება |

### ლექტორის საკლასო კოდის ფაილები
- `api_calls/simple_call.py`, `cli_chatbot_with_history.py`
- `structured_outputs/structureed_outputs_simple.py`, `structured_output_defaults_descs.py`, `chain _of_thought.py`, `quiz_application.py`, `theatre movies.py`
- `agent_app_with_out_api/`: agent.py, app.py, messages.py
