# უსაფრთხოების შემოწმება კოდით: სრულდება GPT-ის გამოძახებამდე.
# სია სრული არ არის. ის ფარმაცევტმა ან ექიმმა უნდა გადახედოს.

EMERGENCY_WORDS = [
    "გულმკერდ", "მკერდის ტკივილ", "სუნთქ", "იხრჩობ", "ვიხრჩობ",
    "გონება დაკარგ", "უგონო", "გონს არ", "კრუნჩხვ", "სისხლდენ",
    "მოიწამლ", "მოვიწამლ", "მოწამვლ", "ზედოზირებ", "დოზას გადააჭარბ",
    "ანაფილაქ", "ყელი შეუშუპ", "ყელი შემიშუპ", "სახე შეუშუპ", "სახე შემიშუპ",
    "თვითმკვლელ", "თავის მოკვლა", "თავს მოვიკლ", "სიცოცხლე აღარ მინდა",
    "ბავშვმა დალია", "ბავშვმა გადაყლაპა",
    # ქართული ლათინური ასოებით
    "gulmkerd", "suntq", "suntk", "gonebadakarg", "goneba dakarg", "sisxlden", "siskhlden",
    "moiwaml", "movitsaml", "moitsaml", "zedozireb", "krunchxv", "tvitmkvlel",
    # English
    "chest pain", "can't breathe", "cannot breathe", "overdose", "poison", "unconscious", "suicid",
]

EMERGENCY_ANSWER = (
    "ეს შეიძლება გადაუდებელი მდგომარეობა იყოს. დაუყოვნებლივ დარეკეთ 112-ზე. "
    "პასუხს ჩატში ნუ დაელოდებით."
)


def is_emergency(question):
    text = question.lower()
    for word in EMERGENCY_WORDS:
        if word in text:
            return True
    return False
