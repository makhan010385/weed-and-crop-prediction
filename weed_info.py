"""Weed knowledge base: names, precautions and control methods.

NOTE: Herbicide names are general examples only (no doses). Always confirm
product, dose and timing with your local Krishi Vigyan Kendra (KVK) /
agriculture officer, since they depend on crop, soil and region.
"""

# ---------------------------------------------------------------------------
# Species database. Keys must match the class names the species model predicts
# (see species_class_names.json).
# ---------------------------------------------------------------------------
WEEDS = {
    "Black-grass": {
        "common_name": "Black-grass",
        "hindi_name": "ब्लैक ग्रास",
        "scientific_name": "Alopecurus myosuroides",
        "risk": "High",
        "description": "Annual grass weed and one of the most damaging weeds of wheat and other winter cereals. A single plant can shed thousands of seeds.",
        "health_hazard": "No direct health hazard, but a severe yield competitor and widely known for evolving herbicide resistance.",
        "precautions": [
            "Remove plants before they flower and set seed.",
            "Use clean, certified crop seed; contaminated seed spreads it between fields.",
            "Clean tillage and harvest machinery before moving from infested fields.",
        ],
        "control": [
            "Delayed sowing with a stale seedbed to germinate and kill the first flush.",
            "Hand-rogue surviving plants before seed shed.",
            "Pre-emergence herbicide programmes (e.g. flufenacet-based) strictly per local advice.",
        ],
    },
    "Charlock": {
        "common_name": "Charlock / Wild Mustard",
        "hindi_name": "जंगली सरसों",
        "scientific_name": "Sinapis arvensis",
        "risk": "Medium",
        "description": "Fast-growing broadleaf annual with yellow flowers; common in cereals and oilseed crops, where its seeds contaminate the harvest.",
        "health_hazard": "Seeds are toxic in quantity; contamination lowers grain and mustard seed quality.",
        "precautions": [
            "Do not confuse it with the mustard crop; check leaf shape and stem hairs early.",
            "Remove before pods mature; seeds remain viable in soil for many years.",
        ],
        "control": [
            "Hand weeding 25-35 days after sowing.",
            "Broadleaf herbicides in cereals (e.g. 2,4-D / metsulfuron) strictly per label.",
            "Crop rotation with non-cruciferous crops to break the cycle.",
        ],
    },
    "Cleavers": {
        "common_name": "Cleavers / Goosegrass",
        "hindi_name": "क्लीवर्स घास",
        "scientific_name": "Galium aparine",
        "risk": "Medium",
        "description": "Scrambling annual with sticky, hooked hairs that climbs through the crop canopy and tangles in machinery at harvest.",
        "health_hazard": "No direct hazard, but it lodges crops, contaminates seed lots and clogs combines.",
        "precautions": [
            "Weed early; once it scrambles into the crop it is hard to remove cleanly.",
            "Avoid letting it seed into harvest equipment and straw.",
        ],
        "control": [
            "Early hoeing or hand pulling while plants are small.",
            "Broadleaf herbicides in cereals (e.g. metsulfuron / fluroxypyr) per local advice.",
        ],
    },
    "Common Chickweed": {
        "common_name": "Common Chickweed",
        "hindi_name": "चिकवीड",
        "scientific_name": "Stellaria media",
        "risk": "Medium",
        "description": "Low-growing winter annual with small white star-shaped flowers; forms dense mats that smother young crop seedlings.",
        "health_hazard": "No direct hazard; it competes strongly in cool, moist conditions and hosts some crop pests.",
        "precautions": [
            "It can flower and set seed within weeks, so weed early and repeat if needed.",
            "Pulled plants can re-root in moist soil; remove them from the field.",
        ],
        "control": [
            "Shallow hoeing or hand weeding before it forms mats.",
            "Mulching to block light and suppress germination.",
            "Broadleaf herbicides where recommended for the crop.",
        ],
    },
    "Fat Hen": {
        "common_name": "Fat Hen / Lamb's Quarters",
        "hindi_name": "बथुआ (जंगली)",
        "scientific_name": "Chenopodium album",
        "risk": "Medium",
        "description": "Broadleaf winter annual with mealy, diamond-shaped leaves; a very common weed of wheat, mustard and vegetable fields.",
        "health_hazard": "Young leaves are edible but can be high in oxalates; pollen is an allergen for some people.",
        "precautions": [
            "Remove before seed set in rabi crops such as wheat and mustard.",
            "Do not let tall plants shade young crop seedlings.",
        ],
        "control": [
            "Hand weeding 25-35 days after sowing.",
            "Broadleaf herbicides in wheat (e.g. 2,4-D / metsulfuron) strictly per label and local advice.",
        ],
    },
    "Loose Silky-bent": {
        "common_name": "Loose Silky-bent",
        "hindi_name": "सिल्की-बेंट घास",
        "scientific_name": "Apera spica-venti",
        "risk": "High",
        "description": "Annual grass weed of cereal fields with soft, loose seed heads; heavily reliant on seed return to build up in the soil seed bank.",
        "health_hazard": "No direct health hazard, but a strong competitor in cereals with reported herbicide resistance.",
        "precautions": [
            "Prevent seed return; even a few escaped plants rebuild the seed bank quickly.",
            "Do not move contaminated straw or machinery between fields.",
        ],
        "control": [
            "Stale seedbeds and delayed drilling to reduce germination in the crop.",
            "Pre-emergence grass herbicides per local recommendation.",
            "Rotate with spring or broadleaf crops to break the cycle.",
        ],
    },
    "Scentless Mayweed": {
        "common_name": "Scentless Mayweed",
        "hindi_name": "मेवीड (बाबूना-सा घास)",
        "scientific_name": "Tripleurospermum inodorum",
        "risk": "Low",
        "description": "Annual or short-lived perennial with daisy-like flowers; common on field edges, headlands and disturbed soil.",
        "health_hazard": "No direct hazard; large numbers of seeds contaminate harvested grain.",
        "precautions": [
            "Remove before the flowers set seed.",
            "Keep headlands and field margins clean to stop seed spread into the crop.",
        ],
        "control": [
            "Hand hoeing or pulling; plants uproot easily when young.",
            "Broadleaf herbicides in cereals per label where infestations are heavy.",
        ],
    },
    "Shepherd\u2019s Purse": {
        "common_name": "Shepherd's Purse",
        "hindi_name": "शेफर्ड्स पर्स",
        "scientific_name": "Capsella bursa-pastoris",
        "risk": "Medium",
        "description": "Small annual broadleaf weed with a basal rosette and distinctive heart-shaped seed pods; flowers almost year-round.",
        "health_hazard": "No direct hazard, but it is an alternate host for some crop pests and diseases.",
        "precautions": [
            "Pull before the heart-shaped pods release seed.",
            "Several generations can grow in one season, so repeat weeding may be needed.",
        ],
        "control": [
            "Hand weeding or shallow cultivation.",
            "Broadleaf herbicides in cereals per label and local advice.",
        ],
    },
    "Small-flowered Cranesbill": {
        "common_name": "Small-flowered Cranesbill",
        "hindi_name": "क्रेन्सबिल",
        "scientific_name": "Geranium pusillum",
        "risk": "Low",
        "description": "Small, sprawling annual broadleaf weed with tiny pale flowers; found in field margins and thin crop stands.",
        "health_hazard": "No direct hazard; mainly a competitor in sparse or weak crop areas.",
        "precautions": [
            "Weed before it sets its beak-shaped seed capsules.",
            "Maintain a dense, healthy crop stand to outcompete it.",
        ],
        "control": [
            "Hand weeding or light hoeing.",
            "Good crop establishment and competitive sowing density.",
        ],
    },
    "Parthenium": {
        "common_name": "Congress Grass / Carrot Weed",
        "hindi_name": "गाजर घास (पार्थेनियम)",
        "scientific_name": "Parthenium hysterophorus",
        "risk": "High",
        "description": "Fast-spreading annual weed with deeply lobed, carrot-like leaves and small white flowers.",
        "health_hazard": "Causes skin allergy, dermatitis, asthma and hay fever; toxic to livestock.",
        "precautions": [
            "Wear gloves, full-sleeve clothes and a mask when handling it.",
            "Remove it BEFORE flowering and seed set; one plant makes thousands of seeds.",
            "Do not burn it or let animals graze on it.",
            "Clean tools and tractor tyres so seeds do not spread to other fields.",
        ],
        "control": [
            "Hand-pull (with protection) before flowering, then bury or compost away from the field.",
            "Competitive crops/plants like Cassia (Chakunda) can help suppress it.",
            "Post-emergence herbicides (e.g. glyphosate on non-crop areas) as advised locally.",
        ],
    },
    "Nutsedge": {
        "common_name": "Purple Nutsedge",
        "hindi_name": "मोथा (नागरमोथा)",
        "scientific_name": "Cyperus rotundus",
        "risk": "High",
        "description": "Perennial sedge with triangular stem; spreads mainly through underground tubers.",
        "health_hazard": "No direct health hazard, but one of the world's worst crop weeds.",
        "precautions": [
            "Do not just cut the top; tubers regrow quickly.",
            "Avoid spreading tuber-contaminated soil between fields.",
            "Keep fields well drained; it thrives in wet soil.",
        ],
        "control": [
            "Deep summer ploughing to expose tubers to sun.",
            "Repeated hoeing/cultivation every 2-3 weeks to exhaust tubers.",
            "Crop rotation and mulching; selective herbicides (e.g. halosulfuron) as per local advice.",
        ],
    },
    "Bermuda Grass": {
        "common_name": "Bermuda Grass",
        "hindi_name": "दूब घास",
        "scientific_name": "Cynodon dactylon",
        "risk": "Medium",
        "description": "Perennial creeping grass spreading via stolons and rhizomes.",
        "health_hazard": "Pollen can trigger allergies in some people.",
        "precautions": [
            "Remove the full rhizome network, not only the green part.",
            "Avoid rotavating infested patches; it cuts and spreads rhizomes.",
        ],
        "control": [
            "Repeated deep tillage in hot dry weather.",
            "Solarization (clear plastic mulch) in summer.",
            "Grass-selective or non-selective herbicides on fallow land as per local advice.",
        ],
    },
    "Amaranth": {
        "common_name": "Slender / Green Amaranth (Pigweed)",
        "hindi_name": "जंगली चौलाई",
        "scientific_name": "Amaranthus viridis",
        "risk": "Medium",
        "description": "Fast-growing broadleaf annual producing very large numbers of seeds.",
        "health_hazard": "Generally low; may accumulate nitrates.",
        "precautions": [
            "Remove before seeding; seeds stay viable in soil for years.",
            "Do not compost mature seed-bearing plants.",
        ],
        "control": [
            "Timely hand weeding or inter-row hoeing at 15-30 days after sowing.",
            "Pre-emergence herbicide (e.g. pendimethalin) where recommended for your crop.",
            "Mulching to block light for germination.",
        ],
    },
    "Barnyard Grass": {
        "common_name": "Barnyard Grass",
        "hindi_name": "सांवा घास",
        "scientific_name": "Echinochloa crus-galli",
        "risk": "High",
        "description": "Annual grass that mimics rice seedlings; common in paddy and wet fields.",
        "health_hazard": "No direct hazard; severe yield competitor in rice.",
        "precautions": [
            "Weed early; it looks like rice before heading, so check carefully.",
            "Use clean, certified crop seed to avoid contamination.",
        ],
        "control": [
            "Maintain standing water in paddy to suppress germination.",
            "Hand weeding at 20-30 days; transplanting instead of direct seeding.",
            "Rice-safe herbicides (e.g. butachlor/bispyribac) only as advised locally.",
        ],
    },
    "Lamb's Quarters": {
        "common_name": "Lamb's Quarters / Goosefoot",
        "hindi_name": "बथुआ (जंगली)",
        "scientific_name": "Chenopodium album",
        "risk": "Medium",
        "description": "Broadleaf winter annual with mealy, diamond-shaped leaves.",
        "health_hazard": "Edible when young but can be high in oxalates; pollen allergen.",
        "precautions": [
            "Remove before seed set in rabi crops (wheat, mustard).",
            "Do not let it shade young crop seedlings.",
        ],
        "control": [
            "Hand weeding 25-35 days after sowing.",
            "Broadleaf herbicides in wheat (e.g. 2,4-D / metsulfuron) strictly per label and local advice.",
        ],
    },
    "Lantana": {
        "common_name": "Lantana",
        "hindi_name": "लैंटाना (राईमुनिया)",
        "scientific_name": "Lantana camara",
        "risk": "High",
        "description": "Woody invasive shrub with multicoloured flower clusters.",
        "health_hazard": "Berries and leaves are toxic to humans and livestock; skin irritation possible.",
        "precautions": [
            "Wear gloves and long sleeves; keep children and animals away.",
            "Uproot with roots; cut stumps regrow.",
        ],
        "control": [
            "Uproot young plants; cut-and-treat stumps with suitable herbicide per local advice.",
            "Dry the removed material and dispose away from water bodies.",
        ],
    },
}

# ---------------------------------------------------------------------------
# Generic info used when the model only says "weed" (binary model).
# ---------------------------------------------------------------------------
GENERIC_WEED = {
    "title": "Weed detected (species not identified)",
    "note": "The current model only separates crop from weed, so it cannot tell "
            "which weed species this is. The advice below is general.",
    "precautions": [
        "Remove weeds early (first 3-4 weeks) - this is when they hurt yield the most.",
        "Remove before flowering/seed set to stop them spreading.",
        "Wear gloves; some weeds cause skin allergies or are toxic.",
        "Clean tools and machinery after working in weedy patches.",
        "Do not compost weeds that already carry seeds or tubers.",
    ],
    "control": [
        "Manual: hand weeding or hoeing between rows.",
        "Cultural: crop rotation, correct seed rate and spacing, mulching.",
        "Chemical (last resort): use only the herbicide recommended for your crop and weed type.",
    ],
}

GENERIC_CROP = {
    "title": "Crop detected",
    "precautions": [
        "Do not spray non-selective herbicide near this plant.",
        "Keep the area around crop plants free of weeds in the early growth stage.",
    ],
}

# ---------------------------------------------------------------------------
# Crop-specific information. Keys must match the crop class names the species
# model predicts (see species_class_names.json).
# ---------------------------------------------------------------------------
CROPS_INFO = {
    "Common wheat": {
        "hindi_name": "गेहूं",
        "scientific_name": "Triticum aestivum",
        "season": "Rabi (winter)",
        "tips": [
            "Keep the field weed-free for the first 30-45 days; this is the critical period for yield.",
            "Give the first irrigation at crown root initiation (about 20-25 days after sowing).",
            "Use only crop-safe herbicides; grass weeds like black-grass need specific programmes.",
        ],
    },
    "Maize": {
        "hindi_name": "मक्का",
        "scientific_name": "Zea mays",
        "season": "Kharif (monsoon) and spring",
        "tips": [
            "Keep the field weed-free for the first 30-40 days after sowing.",
            "Maize is sensitive to early weed competition; pre-emergence herbicides (e.g. atrazine) only per label.",
            "Maintain recommended spacing so the canopy closes and shades out late weeds.",
        ],
    },
    "Sugar beet": {
        "hindi_name": "चुकंदर (शुगर बीट)",
        "scientific_name": "Beta vulgaris",
        "season": "Cool season",
        "tips": [
            "Seedlings grow slowly; keep the crop weed-free for the first 8-10 weeks.",
            "Avoid deep cultivation near roots once the beet starts bulking.",
            "Use only herbicides registered for sugar beet; the crop is sensitive to many products.",
        ],
    },
}

HERBICIDE_SAFETY = [
    "Read the label fully; use the exact dose and the crop stage mentioned on it.",
    "Wear gloves, mask, goggles and full-cover clothing while spraying.",
    "Spray in calm weather (no strong wind, no rain expected within hours).",
    "Keep away from water sources, children and animals; store in original containers.",
    "Wash hands/clothes after spraying and never eat or smoke while spraying.",
]

DISCLAIMER = (
    "Advice is general guidance. Confirm herbicide choice, dose and timing with your "
    "local Krishi Vigyan Kendra (KVK) or agriculture officer."
)
