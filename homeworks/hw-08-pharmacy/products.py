"""Sample pharmacy catalog (classroom project).

Prices are sample whole-GEL values, not real pharmacy prices.
rx = True means a prescription (რეცეპტი) is required.
"""

PRODUCTS = [
    # Pain / fever (ტკივილი, სიცხე)
    {"id": "D001", "name": "Paracetamol 500 mg, 20 tablets", "category": "pain", "rx": False, "price": 3},
    {"id": "D002", "name": "Ibuprofen 400 mg, 20 tablets", "category": "pain", "rx": False, "price": 5},
    {"id": "D003", "name": "Ibuprofen 100 mg/5 ml oral suspension 100 ml (children)", "category": "pain", "rx": False, "price": 9},
    {"id": "D004", "name": "Paracetamol 120 mg/5 ml syrup 100 ml (children)", "category": "pain", "rx": False, "price": 6},
    {"id": "D005", "name": "Naproxen 250 mg, 10 tablets", "category": "pain", "rx": False, "price": 7},
    {"id": "D006", "name": "Diclofenac 1% gel 50 g", "category": "pain", "rx": False, "price": 8},
    # Cold / allergy (გაციება, ალერგია)
    {"id": "D007", "name": "Cetirizine 10 mg, 10 tablets", "category": "allergy", "rx": False, "price": 4},
    {"id": "D008", "name": "Loratadine 10 mg, 10 tablets", "category": "allergy", "rx": False, "price": 4},
    {"id": "D009", "name": "Xylometazoline 0.1% nasal spray 10 ml", "category": "cold", "rx": False, "price": 6},
    {"id": "D010", "name": "Sodium chloride 0.9% nasal spray 30 ml", "category": "cold", "rx": False, "price": 7},
    {"id": "D011", "name": "Ambroxol 30 mg, 20 tablets", "category": "cold", "rx": False, "price": 5},
    {"id": "D012", "name": "Throat lozenges (amylmetacresol/dichlorobenzyl alcohol), 24 pcs", "category": "cold", "rx": False, "price": 9},
    # Digestive (საჭმლის მომნელებელი)
    {"id": "D013", "name": "Omeprazole 20 mg, 14 capsules", "category": "digestive", "rx": False, "price": 6},
    {"id": "D014", "name": "Loperamide 2 mg, 10 capsules", "category": "digestive", "rx": False, "price": 4},
    {"id": "D015", "name": "Oral rehydration salts, 10 sachets", "category": "digestive", "rx": False, "price": 8},
    {"id": "D016", "name": "Simethicone 40 mg, 25 capsules", "category": "digestive", "rx": False, "price": 7},
    {"id": "D017", "name": "Antacid (aluminium/magnesium hydroxide) suspension 200 ml", "category": "digestive", "rx": False, "price": 10},
    # Vitamins (ვიტამინები)
    {"id": "D018", "name": "Vitamin D3 1000 IU, 60 tablets", "category": "vitamins", "rx": False, "price": 12},
    {"id": "D019", "name": "Vitamin C 500 mg, 30 tablets", "category": "vitamins", "rx": False, "price": 6},
    {"id": "D020", "name": "Magnesium + Vitamin B6, 50 tablets", "category": "vitamins", "rx": False, "price": 14},
    {"id": "D021", "name": "Folic acid 400 mcg, 30 tablets", "category": "vitamins", "rx": False, "price": 5},
    {"id": "D022", "name": "Iron (ferrous sulfate) 325 mg, 30 tablets", "category": "vitamins", "rx": False, "price": 9},
    # Skin / first aid (კანი, პირველადი დახმარება)
    {"id": "D023", "name": "Hydrocortisone 1% cream 15 g", "category": "skin", "rx": False, "price": 8},
    {"id": "D024", "name": "Clotrimazole 1% cream 20 g", "category": "skin", "rx": False, "price": 6},
    {"id": "D025", "name": "Chlorhexidine 0.05% solution 100 ml", "category": "first aid", "rx": False, "price": 3},
    {"id": "D026", "name": "Elastic bandage 8 cm x 1.5 m", "category": "first aid", "rx": False, "price": 4},
    {"id": "D027", "name": "Adhesive plasters, 20 pcs", "category": "first aid", "rx": False, "price": 3},
    {"id": "D028", "name": "Sunscreen SPF 50, 50 ml", "category": "skin", "rx": False, "price": 25},
    # Devices (სამედიცინო მოწყობილობები)
    {"id": "D029", "name": "Digital thermometer", "category": "devices", "rx": False, "price": 15},
    {"id": "D030", "name": "Automatic upper-arm blood pressure monitor", "category": "devices", "rx": False, "price": 95},
    {"id": "D031", "name": "Pulse oximeter", "category": "devices", "rx": False, "price": 45},
    {"id": "D032", "name": "Blood glucose test strips, 50 pcs", "category": "devices", "rx": False, "price": 35},
    # Prescription only (რეცეპტით)
    {"id": "D033", "name": "Amoxicillin 500 mg, 16 capsules", "category": "antibiotics", "rx": True, "price": 8},
    {"id": "D034", "name": "Amoxicillin/Clavulanic acid 875/125 mg, 14 tablets", "category": "antibiotics", "rx": True, "price": 18},
    {"id": "D035", "name": "Azithromycin 500 mg, 3 tablets", "category": "antibiotics", "rx": True, "price": 12},
    {"id": "D036", "name": "Metformin 850 mg, 60 tablets", "category": "diabetes", "rx": True, "price": 9},
    {"id": "D037", "name": "Amlodipine 5 mg, 30 tablets", "category": "cardio", "rx": True, "price": 7},
    {"id": "D038", "name": "Atorvastatin 20 mg, 30 tablets", "category": "cardio", "rx": True, "price": 15},
    {"id": "D039", "name": "Lisinopril 10 mg, 30 tablets", "category": "cardio", "rx": True, "price": 8},
    {"id": "D040", "name": "Salbutamol 100 mcg inhaler, 200 doses", "category": "respiratory", "rx": True, "price": 14},
]
