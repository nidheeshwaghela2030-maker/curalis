"""
build_curalis_dataset.py
Builds diseases.json (200+ diseases) and synonyms.json for the CURA system.
Tries Wikipedia REST API for descriptions, falls back to built-in data.
"""

import json
import os
import time
import requests

# ─────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

DISEASES_PATH  = os.path.join(DATA_DIR, "diseases.json")
SYNONYMS_PATH  = os.path.join(DATA_DIR, "synonyms.json")

WIKI_API = "https://en.wikipedia.org/api/rest_v1/page/summary/{}"

# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────
def fetch_wiki_summary(name: str) -> str | None:
    """Return the Wikipedia extract for a disease name, or None on failure."""
    try:
        slug = name.replace(" ", "_")
        r = requests.get(WIKI_API.format(slug), timeout=6,
                         headers={"User-Agent": "CuraDatasetBuilder/1.0"})
        if r.status_code == 200:
            data = r.json()
            extract = data.get("extract", "")
            if extract:
                # Keep first two sentences max
                sentences = extract.split(". ")
                return ". ".join(sentences[:2]).strip() + "."
    except Exception:
        pass
    return None


# ─────────────────────────────────────────────
# HARDCODED DATASET  (200+ diseases)
# ─────────────────────────────────────────────
HARDCODED_DISEASES = [

    # ══════════════════════════════════════════
    # RESPIRATORY (12)
    # ══════════════════════════════════════════
    {
        "disease": "Asthma",
        "symptoms": ["wheezing", "shortness of breath", "chest tightness", "coughing at night", "difficulty breathing"],
        "description": "A chronic inflammatory disease of the airways causing recurrent episodes of wheezing, breathlessness, and coughing.",
        "decision": {"urgency": "urgent", "action": "Use rescue inhaler; seek emergency care if unresponsive", "specialist": "Pulmonologist"},
        "medical": {"tests": ["Spirometry", "Peak flow test", "Allergy testing"], "medications": ["Salbutamol", "Budesonide", "Montelukast"], "precautions": ["Avoid triggers", "Keep rescue inhaler handy", "Monitor peak flow daily"]}
    },
    {
        "disease": "Pneumonia",
        "symptoms": ["high fever", "productive cough", "chest pain", "shortness of breath", "fatigue"],
        "description": "An infection that inflames the air sacs in one or both lungs, which may fill with fluid or pus.",
        "decision": {"urgency": "urgent", "action": "Seek medical care promptly; may require hospitalization", "specialist": "Pulmonologist"},
        "medical": {"tests": ["Chest X-ray", "Blood culture", "Sputum culture", "CBC"], "medications": ["Amoxicillin", "Azithromycin", "Ceftriaxone"], "precautions": ["Rest", "Stay hydrated", "Complete antibiotic course", "Pneumococcal vaccine"]}
    },
    {
        "disease": "Bronchitis",
        "symptoms": ["persistent cough", "mucus production", "fatigue", "slight fever", "chest discomfort"],
        "description": "Inflammation of the bronchial tubes lining, causing coughing and mucus production; can be acute or chronic.",
        "decision": {"urgency": "routine", "action": "Rest, fluids, and OTC cough suppressants; see doctor if symptoms persist >3 weeks", "specialist": "General Practitioner"},
        "medical": {"tests": ["Chest X-ray", "Sputum test", "Pulmonary function test"], "medications": ["Bronchodilators", "Cough suppressants", "Antibiotics if bacterial"], "precautions": ["Quit smoking", "Avoid irritants", "Use humidifier"]}
    },
    {
        "disease": "COPD",
        "symptoms": ["chronic cough", "shortness of breath", "wheezing", "chest tightness", "frequent respiratory infections"],
        "description": "Chronic Obstructive Pulmonary Disease is a chronic inflammatory lung disease causing obstructed airflow from the lungs.",
        "decision": {"urgency": "urgent", "action": "Pulmonologist referral; avoid smoking; use prescribed inhalers", "specialist": "Pulmonologist"},
        "medical": {"tests": ["Spirometry", "Chest X-ray", "CT scan", "Arterial blood gas"], "medications": ["Tiotropium", "Salmeterol", "Fluticasone", "Roflumilast"], "precautions": ["Stop smoking", "Pulmonary rehabilitation", "Annual flu vaccine", "Avoid air pollution"]}
    },
    {
        "disease": "Tuberculosis",
        "symptoms": ["persistent cough >3 weeks", "blood in sputum", "night sweats", "unexplained weight loss", "low-grade fever"],
        "description": "A serious infectious disease caused by Mycobacterium tuberculosis, primarily affecting the lungs.",
        "decision": {"urgency": "urgent", "action": "Immediate medical evaluation; isolation may be required; DOTS therapy", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["Mantoux test", "Sputum AFB smear", "Chest X-ray", "GeneXpert"], "medications": ["Isoniazid", "Rifampicin", "Pyrazinamide", "Ethambutol"], "precautions": ["Complete 6-month treatment", "Wear mask", "Ventilate living spaces", "BCG vaccine"]}
    },
    {
        "disease": "Pleurisy",
        "symptoms": ["sharp chest pain worsened by breathing", "shortness of breath", "cough", "fever", "shoulder pain"],
        "description": "Inflammation of the pleura (the two-layered membrane surrounding the lungs), causing sharp chest pain.",
        "decision": {"urgency": "urgent", "action": "Seek medical evaluation to identify underlying cause", "specialist": "Pulmonologist"},
        "medical": {"tests": ["Chest X-ray", "CT scan", "Ultrasound", "Pleural fluid analysis"], "medications": ["NSAIDs", "Colchicine", "Antibiotics if infectious"], "precautions": ["Rest", "Treat underlying cause", "Avoid strenuous activity"]}
    },
    {
        "disease": "Pulmonary Embolism",
        "symptoms": ["sudden shortness of breath", "chest pain", "rapid heart rate", "coughing up blood", "leg swelling"],
        "description": "A blockage in one of the pulmonary arteries in the lungs, usually caused by blood clots traveling from the legs.",
        "decision": {"urgency": "emergency", "action": "Call emergency services immediately; life-threatening condition", "specialist": "Emergency Medicine / Pulmonologist"},
        "medical": {"tests": ["CT pulmonary angiography", "D-dimer", "V/Q scan", "Echocardiogram"], "medications": ["Heparin", "Warfarin", "Rivaroxaban", "Alteplase"], "precautions": ["Anticoagulation therapy", "Compression stockings", "Early mobilization post-surgery"]}
    },
    {
        "disease": "Lung Cancer",
        "symptoms": ["persistent cough", "coughing up blood", "chest pain", "unexplained weight loss", "hoarseness"],
        "description": "A type of cancer that begins in the lungs, most commonly in people who smoke.",
        "decision": {"urgency": "urgent", "action": "Immediate oncology referral; imaging and biopsy required", "specialist": "Oncologist / Pulmonologist"},
        "medical": {"tests": ["CT scan", "PET scan", "Bronchoscopy", "Biopsy", "Sputum cytology"], "medications": ["Chemotherapy agents", "Erlotinib", "Pembrolizumab", "Radiation therapy"], "precautions": ["Stop smoking", "Avoid radon exposure", "Regular screening for high-risk individuals"]}
    },
    {
        "disease": "Croup",
        "symptoms": ["barking cough", "stridor", "hoarse voice", "low-grade fever", "difficulty breathing"],
        "description": "A respiratory condition in young children causing a distinctive barking cough due to swelling around the vocal cords.",
        "decision": {"urgency": "urgent", "action": "Cool mist humidifier; seek ER if stridor at rest or severe breathing difficulty", "specialist": "Pediatrician"},
        "medical": {"tests": ["Clinical diagnosis", "Neck X-ray (steeple sign)", "Pulse oximetry"], "medications": ["Dexamethasone", "Nebulized epinephrine", "Budesonide"], "precautions": ["Keep child calm", "Cool mist", "Upright positioning"]}
    },
    {
        "disease": "Whooping Cough",
        "symptoms": ["severe coughing fits", "whooping sound on inhale", "vomiting after coughing", "runny nose", "low-grade fever"],
        "description": "A highly contagious respiratory disease caused by Bordetella pertussis, known for a severe hacking cough.",
        "decision": {"urgency": "urgent", "action": "Antibiotic treatment; isolate patient; notify public health", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["Nasopharyngeal swab culture", "PCR test", "CBC"], "medications": ["Azithromycin", "Clarithromycin", "Trimethoprim-sulfamethoxazole"], "precautions": ["DTaP/Tdap vaccination", "Isolate infected individuals", "Prophylaxis for close contacts"]}
    },
    {
        "disease": "Bronchiectasis",
        "symptoms": ["chronic productive cough", "large amounts of mucus", "recurrent chest infections", "shortness of breath", "wheezing"],
        "description": "A condition where the bronchial tubes of the lungs are permanently damaged, widened, and scarred.",
        "decision": {"urgency": "urgent", "action": "Pulmonologist referral; airway clearance therapy", "specialist": "Pulmonologist"},
        "medical": {"tests": ["High-resolution CT scan", "Sputum culture", "Spirometry", "Bronchoscopy"], "medications": ["Antibiotics", "Bronchodilators", "Mucolytics", "Inhaled corticosteroids"], "precautions": ["Chest physiotherapy", "Stay hydrated", "Annual flu vaccine", "Avoid smoking"]}
    },
    {
        "disease": "Sarcoidosis",
        "symptoms": ["persistent dry cough", "shortness of breath", "fatigue", "skin lesions", "swollen lymph nodes"],
        "description": "An inflammatory disease in which abnormal collections of inflammatory cells (granulomas) form in multiple organs.",
        "decision": {"urgency": "routine", "action": "Specialist evaluation; many cases resolve spontaneously", "specialist": "Pulmonologist / Rheumatologist"},
        "medical": {"tests": ["Chest X-ray", "CT scan", "Biopsy", "ACE level", "PFTs"], "medications": ["Prednisone", "Methotrexate", "Hydroxychloroquine"], "precautions": ["Regular monitoring", "Avoid sun exposure if skin involved", "Eye exams"]}
    },


    # ══════════════════════════════════════════
    # CARDIOVASCULAR (12)
    # ══════════════════════════════════════════
    {
        "disease": "Heart Attack",
        "symptoms": ["crushing chest pain", "pain radiating to left arm", "shortness of breath", "sweating", "nausea"],
        "description": "A myocardial infarction occurs when blood flow to part of the heart is blocked, causing heart muscle damage.",
        "decision": {"urgency": "emergency", "action": "Call emergency services immediately; chew aspirin 325mg if not allergic", "specialist": "Cardiologist"},
        "medical": {"tests": ["ECG", "Troponin levels", "Echocardiogram", "Coronary angiography"], "medications": ["Aspirin", "Nitroglycerin", "Thrombolytics", "Beta-blockers"], "precautions": ["CPR if unresponsive", "Do not drive yourself", "Avoid exertion"]}
    },
    {
        "disease": "Heart Failure",
        "symptoms": ["shortness of breath", "leg swelling", "fatigue", "rapid heartbeat", "persistent cough with pink mucus"],
        "description": "A chronic condition where the heart doesn't pump blood as well as it should, leading to fluid buildup.",
        "decision": {"urgency": "urgent", "action": "Cardiology referral; restrict fluid and sodium intake", "specialist": "Cardiologist"},
        "medical": {"tests": ["Echocardiogram", "BNP levels", "Chest X-ray", "ECG"], "medications": ["ACE inhibitors", "Beta-blockers", "Diuretics", "Digoxin"], "precautions": ["Daily weight monitoring", "Low-sodium diet", "Fluid restriction", "Avoid NSAIDs"]}
    },
    {
        "disease": "Angina",
        "symptoms": ["chest pain or pressure", "pain spreading to shoulders", "shortness of breath", "nausea", "fatigue"],
        "description": "Chest pain caused by reduced blood flow to the heart muscle, typically triggered by physical exertion or stress.",
        "decision": {"urgency": "urgent", "action": "Rest; use nitroglycerin if prescribed; seek ER if pain lasts >15 min", "specialist": "Cardiologist"},
        "medical": {"tests": ["ECG", "Stress test", "Coronary angiography", "Echocardiogram"], "medications": ["Nitroglycerin", "Beta-blockers", "Calcium channel blockers", "Aspirin"], "precautions": ["Avoid strenuous activity", "Manage stress", "Heart-healthy diet", "Quit smoking"]}
    },
    {
        "disease": "Arrhythmia",
        "symptoms": ["palpitations", "racing heartbeat", "slow heartbeat", "dizziness", "fainting"],
        "description": "An irregular heartbeat where the heart beats too fast, too slow, or with an irregular rhythm.",
        "decision": {"urgency": "urgent", "action": "Cardiology evaluation; seek ER if fainting or chest pain occurs", "specialist": "Cardiologist / Electrophysiologist"},
        "medical": {"tests": ["ECG", "Holter monitor", "Echocardiogram", "Electrophysiology study"], "medications": ["Amiodarone", "Beta-blockers", "Flecainide", "Anticoagulants"], "precautions": ["Avoid caffeine and alcohol", "Manage stress", "Regular monitoring"]}
    },
    {
        "disease": "Hypertension",
        "symptoms": ["headache", "dizziness", "blurred vision", "nosebleeds", "shortness of breath"],
        "description": "High blood pressure is a common condition where the long-term force of blood against artery walls is high enough to cause health problems.",
        "decision": {"urgency": "routine", "action": "Lifestyle changes and medication; seek ER if BP >180/120 with symptoms", "specialist": "Cardiologist / General Practitioner"},
        "medical": {"tests": ["Blood pressure monitoring", "Urinalysis", "ECG", "Blood tests"], "medications": ["Amlodipine", "Lisinopril", "Losartan", "Hydrochlorothiazide"], "precautions": ["Low-sodium diet", "Regular exercise", "Limit alcohol", "Quit smoking"]}
    },
    {
        "disease": "Stroke",
        "symptoms": ["sudden face drooping", "arm weakness", "speech difficulty", "sudden severe headache", "vision loss"],
        "description": "A stroke occurs when blood supply to part of the brain is cut off, causing brain cells to die.",
        "decision": {"urgency": "emergency", "action": "Call emergency services immediately; note time of symptom onset (FAST test)", "specialist": "Neurologist"},
        "medical": {"tests": ["CT scan", "MRI brain", "Carotid ultrasound", "ECG"], "medications": ["tPA (clot-busting)", "Aspirin", "Anticoagulants", "Antihypertensives"], "precautions": ["Act FAST", "Do not give food or water", "Rehabilitation therapy post-stroke"]}
    },
    {
        "disease": "Deep Vein Thrombosis",
        "symptoms": ["leg pain or tenderness", "leg swelling", "red or discolored skin", "warmth in affected leg", "leg cramps"],
        "description": "A blood clot that forms in a deep vein, usually in the legs, which can travel to the lungs causing pulmonary embolism.",
        "decision": {"urgency": "urgent", "action": "Seek immediate medical care; anticoagulation therapy required", "specialist": "Vascular Surgeon / Hematologist"},
        "medical": {"tests": ["Doppler ultrasound", "D-dimer", "Venography", "CT scan"], "medications": ["Heparin", "Warfarin", "Rivaroxaban", "Apixaban"], "precautions": ["Compression stockings", "Avoid prolonged immobility", "Stay hydrated during travel"]}
    },
    {
        "disease": "Pericarditis",
        "symptoms": ["sharp chest pain relieved by leaning forward", "fever", "palpitations", "shortness of breath", "fatigue"],
        "description": "Inflammation of the pericardium, the thin sac-like membrane surrounding the heart.",
        "decision": {"urgency": "urgent", "action": "Medical evaluation; rest and anti-inflammatory treatment", "specialist": "Cardiologist"},
        "medical": {"tests": ["ECG", "Echocardiogram", "CRP/ESR", "Chest X-ray"], "medications": ["Aspirin", "Ibuprofen", "Colchicine", "Corticosteroids"], "precautions": ["Restrict physical activity", "Avoid strenuous exercise for 3 months"]}
    },
    {
        "disease": "Endocarditis",
        "symptoms": ["fever", "chills", "heart murmur", "fatigue", "joint pain"],
        "description": "An infection of the inner lining of the heart chambers and valves (endocardium), usually caused by bacteria.",
        "decision": {"urgency": "emergency", "action": "Hospitalization required; IV antibiotics", "specialist": "Cardiologist / Infectious Disease Specialist"},
        "medical": {"tests": ["Blood cultures", "Echocardiogram", "CBC", "ESR/CRP"], "medications": ["IV Penicillin", "Gentamicin", "Vancomycin", "Ceftriaxone"], "precautions": ["Antibiotic prophylaxis before dental procedures", "Good oral hygiene"]}
    },
    {
        "disease": "Aortic Aneurysm",
        "symptoms": ["pulsating abdominal mass", "back pain", "abdominal pain", "dizziness", "sudden severe pain if ruptured"],
        "description": "An abnormal bulge in the wall of the aorta, the body's main artery, which can rupture and be life-threatening.",
        "decision": {"urgency": "emergency", "action": "Emergency surgery if ruptured; regular monitoring for small aneurysms", "specialist": "Vascular Surgeon"},
        "medical": {"tests": ["Ultrasound", "CT scan", "MRI", "Angiography"], "medications": ["Beta-blockers", "Statins", "Blood pressure medications"], "precautions": ["Control blood pressure", "Quit smoking", "Regular imaging surveillance"]}
    },
    {
        "disease": "Peripheral Artery Disease",
        "symptoms": ["leg pain when walking (claudication)", "leg numbness", "cold legs or feet", "sores on toes", "weak pulse in legs"],
        "description": "A circulatory condition where narrowed arteries reduce blood flow to the limbs, usually the legs.",
        "decision": {"urgency": "urgent", "action": "Vascular specialist referral; lifestyle changes and medication", "specialist": "Vascular Surgeon"},
        "medical": {"tests": ["Ankle-brachial index", "Doppler ultrasound", "Angiography", "MRA"], "medications": ["Aspirin", "Clopidogrel", "Cilostazol", "Statins"], "precautions": ["Quit smoking", "Exercise program", "Foot care", "Control diabetes and BP"]}
    },
    {
        "disease": "Atrial Fibrillation",
        "symptoms": ["irregular heartbeat", "palpitations", "fatigue", "shortness of breath", "dizziness"],
        "description": "An irregular and often rapid heart rate that can increase the risk of stroke, heart failure, and other complications.",
        "decision": {"urgency": "urgent", "action": "Cardiology evaluation; anticoagulation to prevent stroke", "specialist": "Cardiologist / Electrophysiologist"},
        "medical": {"tests": ["ECG", "Holter monitor", "Echocardiogram", "Thyroid function tests"], "medications": ["Warfarin", "Apixaban", "Metoprolol", "Amiodarone"], "precautions": ["Anticoagulation therapy", "Rate control", "Avoid alcohol and caffeine"]}
    },


    # ══════════════════════════════════════════
    # GASTROINTESTINAL (15)
    # ══════════════════════════════════════════
    {
        "disease": "GERD",
        "symptoms": ["heartburn", "acid regurgitation", "chest pain", "difficulty swallowing", "chronic cough"],
        "description": "Gastroesophageal Reflux Disease occurs when stomach acid frequently flows back into the esophagus, irritating its lining.",
        "decision": {"urgency": "routine", "action": "Lifestyle changes; antacids; see doctor if symptoms persist", "specialist": "Gastroenterologist"},
        "medical": {"tests": ["Endoscopy", "pH monitoring", "Esophageal manometry", "Barium swallow"], "medications": ["Omeprazole", "Pantoprazole", "Ranitidine", "Antacids"], "precautions": ["Avoid spicy/fatty foods", "Elevate head of bed", "Eat smaller meals", "Avoid lying down after eating"]}
    },
    {
        "disease": "Peptic Ulcer",
        "symptoms": ["burning stomach pain", "nausea", "bloating", "dark stools", "vomiting blood"],
        "description": "Open sores that develop on the inner lining of the stomach and the upper portion of the small intestine.",
        "decision": {"urgency": "urgent", "action": "Medical evaluation; seek ER if vomiting blood or black stools", "specialist": "Gastroenterologist"},
        "medical": {"tests": ["Endoscopy", "H. pylori test", "Stool antigen test", "Barium X-ray"], "medications": ["Omeprazole", "Amoxicillin", "Clarithromycin", "Bismuth subsalicylate"], "precautions": ["Avoid NSAIDs", "Avoid alcohol", "Quit smoking", "Manage stress"]}
    },
    {
        "disease": "Appendicitis",
        "symptoms": ["sudden pain around navel moving to lower right abdomen", "nausea", "vomiting", "fever", "loss of appetite"],
        "description": "Inflammation of the appendix, a finger-shaped pouch projecting from the colon on the lower right side of the abdomen.",
        "decision": {"urgency": "emergency", "action": "Emergency surgery (appendectomy) required; do not eat or drink", "specialist": "General Surgeon"},
        "medical": {"tests": ["Physical exam (rebound tenderness)", "CBC", "Ultrasound", "CT scan abdomen"], "medications": ["IV Antibiotics pre-op", "Pain management"], "precautions": ["Do not apply heat to abdomen", "Do not take laxatives", "Seek immediate care"]}
    },
    {
        "disease": "Crohn's Disease",
        "symptoms": ["abdominal pain", "severe diarrhea", "fatigue", "weight loss", "malnutrition"],
        "description": "A type of inflammatory bowel disease that causes inflammation of the digestive tract, leading to abdominal pain and diarrhea.",
        "decision": {"urgency": "urgent", "action": "Gastroenterologist referral; long-term management required", "specialist": "Gastroenterologist"},
        "medical": {"tests": ["Colonoscopy", "MRI enterography", "Stool calprotectin", "CRP/ESR"], "medications": ["Mesalazine", "Azathioprine", "Infliximab", "Prednisone"], "precautions": ["Identify food triggers", "Stress management", "Regular monitoring", "Nutritional support"]}
    },
    {
        "disease": "Ulcerative Colitis",
        "symptoms": ["bloody diarrhea", "abdominal cramping", "urgency to defecate", "fatigue", "weight loss"],
        "description": "An inflammatory bowel disease that causes long-lasting inflammation and ulcers in the digestive tract, affecting the colon.",
        "decision": {"urgency": "urgent", "action": "Gastroenterologist referral; medication to induce and maintain remission", "specialist": "Gastroenterologist"},
        "medical": {"tests": ["Colonoscopy with biopsy", "Stool culture", "CBC", "CRP"], "medications": ["Mesalazine", "Sulfasalazine", "Prednisone", "Vedolizumab"], "precautions": ["Avoid trigger foods", "Regular colonoscopy screening", "Stress management"]}
    },
    {
        "disease": "Irritable Bowel Syndrome",
        "symptoms": ["abdominal pain", "bloating", "alternating diarrhea and constipation", "mucus in stool", "gas"],
        "description": "A common disorder affecting the large intestine, causing cramping, abdominal pain, bloating, gas, and diarrhea or constipation.",
        "decision": {"urgency": "routine", "action": "Dietary changes; stress management; GP or gastroenterologist consultation", "specialist": "Gastroenterologist"},
        "medical": {"tests": ["Clinical diagnosis", "Colonoscopy to rule out IBD", "Stool tests", "Breath test"], "medications": ["Antispasmodics", "Loperamide", "Linaclotide", "Low-dose antidepressants"], "precautions": ["Low-FODMAP diet", "Regular exercise", "Stress reduction", "Adequate fiber intake"]}
    },
    {
        "disease": "Celiac Disease",
        "symptoms": ["diarrhea", "bloating", "abdominal pain", "fatigue", "weight loss"],
        "description": "An autoimmune disorder where ingestion of gluten leads to damage in the small intestine.",
        "decision": {"urgency": "routine", "action": "Strict gluten-free diet; gastroenterologist referral", "specialist": "Gastroenterologist"},
        "medical": {"tests": ["Anti-tTG antibodies", "Endoscopy with biopsy", "HLA-DQ2/DQ8 genetic test"], "medications": ["Strict gluten-free diet (primary treatment)", "Vitamin supplements"], "precautions": ["Avoid all gluten", "Read food labels carefully", "Prevent cross-contamination"]}
    },
    {
        "disease": "Pancreatitis",
        "symptoms": ["severe upper abdominal pain radiating to back", "nausea", "vomiting", "fever", "rapid pulse"],
        "description": "Inflammation of the pancreas that can occur as acute flares or as a chronic condition.",
        "decision": {"urgency": "emergency", "action": "Hospitalization required; IV fluids and pain management", "specialist": "Gastroenterologist"},
        "medical": {"tests": ["Serum amylase/lipase", "CT scan abdomen", "Ultrasound", "ERCP"], "medications": ["IV fluids", "Pain medications", "Antibiotics if infected"], "precautions": ["Avoid alcohol", "Low-fat diet", "Treat gallstones", "Avoid smoking"]}
    },
    {
        "disease": "Liver Cirrhosis",
        "symptoms": ["fatigue", "jaundice", "abdominal swelling", "easy bruising", "confusion"],
        "description": "Late-stage scarring (fibrosis) of the liver caused by many forms of liver diseases and conditions.",
        "decision": {"urgency": "urgent", "action": "Hepatologist referral; treat underlying cause; liver transplant evaluation", "specialist": "Hepatologist"},
        "medical": {"tests": ["Liver function tests", "Liver biopsy", "Ultrasound", "FibroScan"], "medications": ["Diuretics", "Beta-blockers", "Lactulose", "Rifaximin"], "precautions": ["Avoid alcohol completely", "Low-sodium diet", "Hepatitis vaccination", "Regular monitoring"]}
    },
    {
        "disease": "Hepatitis B",
        "symptoms": ["jaundice", "fatigue", "abdominal pain", "dark urine", "nausea"],
        "description": "A serious liver infection caused by the hepatitis B virus that can become chronic and lead to liver failure or cancer.",
        "decision": {"urgency": "urgent", "action": "Hepatologist referral; antiviral therapy; vaccination for contacts", "specialist": "Hepatologist / Infectious Disease Specialist"},
        "medical": {"tests": ["HBsAg", "HBV DNA", "Liver function tests", "Liver biopsy"], "medications": ["Tenofovir", "Entecavir", "Interferon alfa"], "precautions": ["Hepatitis B vaccination", "Safe sex practices", "Avoid sharing needles"]}
    },
    {
        "disease": "Hepatitis C",
        "symptoms": ["fatigue", "jaundice", "abdominal pain", "dark urine", "joint pain"],
        "description": "A viral infection that causes liver inflammation, sometimes leading to serious liver damage.",
        "decision": {"urgency": "urgent", "action": "Hepatologist referral; direct-acting antiviral therapy", "specialist": "Hepatologist"},
        "medical": {"tests": ["Anti-HCV antibody", "HCV RNA PCR", "Liver function tests", "Liver biopsy"], "medications": ["Sofosbuvir", "Ledipasvir", "Daclatasvir", "Ribavirin"], "precautions": ["Avoid sharing needles", "Safe sex", "No alcohol", "Regular monitoring"]}
    },
    {
        "disease": "Gallstones",
        "symptoms": ["sudden severe right upper abdominal pain", "back pain between shoulder blades", "nausea", "vomiting", "jaundice"],
        "description": "Hardened deposits of digestive fluid that can form in the gallbladder, ranging from sand-grain to golf-ball size.",
        "decision": {"urgency": "urgent", "action": "Surgical consultation; cholecystectomy if symptomatic", "specialist": "General Surgeon / Gastroenterologist"},
        "medical": {"tests": ["Ultrasound abdomen", "HIDA scan", "CT scan", "ERCP"], "medications": ["Ursodeoxycholic acid", "Pain management"], "precautions": ["Low-fat diet", "Maintain healthy weight", "Avoid rapid weight loss"]}
    },
    {
        "disease": "Diverticulitis",
        "symptoms": ["left lower abdominal pain", "fever", "nausea", "constipation or diarrhea", "bloating"],
        "description": "Inflammation or infection of small pouches (diverticula) that can form in the walls of the digestive system.",
        "decision": {"urgency": "urgent", "action": "Medical evaluation; antibiotics; hospitalization if severe", "specialist": "Gastroenterologist / General Surgeon"},
        "medical": {"tests": ["CT scan abdomen", "CBC", "Colonoscopy (after recovery)"], "medications": ["Metronidazole", "Ciprofloxacin", "Amoxicillin-clavulanate"], "precautions": ["High-fiber diet", "Stay hydrated", "Regular exercise", "Avoid seeds and nuts (controversial)"]}
    },
    {
        "disease": "Colorectal Cancer",
        "symptoms": ["change in bowel habits", "blood in stool", "abdominal pain", "unexplained weight loss", "fatigue"],
        "description": "Cancer that begins in the colon or rectum, often starting as small, noncancerous polyps.",
        "decision": {"urgency": "urgent", "action": "Oncology referral; colonoscopy and biopsy required", "specialist": "Oncologist / Gastroenterologist"},
        "medical": {"tests": ["Colonoscopy", "CT colonography", "CEA tumor marker", "Biopsy"], "medications": ["Chemotherapy (FOLFOX)", "Bevacizumab", "Cetuximab", "Radiation therapy"], "precautions": ["Regular colonoscopy screening after 45", "High-fiber diet", "Limit red meat", "Quit smoking"]}
    },
    {
        "disease": "Food Poisoning",
        "symptoms": ["nausea", "vomiting", "diarrhea", "abdominal cramps", "fever"],
        "description": "Illness caused by eating contaminated food, typically caused by bacteria, viruses, or parasites.",
        "decision": {"urgency": "routine", "action": "Rest and rehydration; seek care if symptoms severe or last >3 days", "specialist": "General Practitioner"},
        "medical": {"tests": ["Stool culture", "Blood tests if severe", "Electrolytes"], "medications": ["Oral rehydration salts", "Antiemetics", "Antibiotics if bacterial"], "precautions": ["Proper food handling", "Cook food thoroughly", "Wash hands", "Refrigerate leftovers promptly"]}
    },


    # ══════════════════════════════════════════
    # NEUROLOGICAL (12)
    # ══════════════════════════════════════════
    {
        "disease": "Migraine",
        "symptoms": ["severe throbbing headache", "nausea", "vomiting", "sensitivity to light", "visual aura"],
        "description": "A neurological condition characterized by intense, debilitating headaches often accompanied by nausea and sensitivity to light.",
        "decision": {"urgency": "routine", "action": "Rest in dark quiet room; use prescribed abortive medications", "specialist": "Neurologist"},
        "medical": {"tests": ["Clinical diagnosis", "MRI brain (to rule out other causes)", "CT scan"], "medications": ["Sumatriptan", "Rizatriptan", "Topiramate", "Propranolol"], "precautions": ["Identify and avoid triggers", "Maintain sleep schedule", "Stay hydrated", "Stress management"]}
    },
    {
        "disease": "Epilepsy",
        "symptoms": ["recurrent seizures", "temporary confusion", "staring spells", "uncontrollable jerking movements", "loss of consciousness"],
        "description": "A neurological disorder marked by recurrent, unprovoked seizures caused by abnormal electrical activity in the brain.",
        "decision": {"urgency": "urgent", "action": "Neurologist referral; do not restrain during seizure; call 911 if seizure >5 min", "specialist": "Neurologist"},
        "medical": {"tests": ["EEG", "MRI brain", "CT scan", "Blood tests"], "medications": ["Levetiracetam", "Valproate", "Carbamazepine", "Lamotrigine"], "precautions": ["Never leave alone near water", "Wear medical ID", "Avoid sleep deprivation", "Do not stop medication abruptly"]}
    },
    {
        "disease": "Parkinson's Disease",
        "symptoms": ["tremor at rest", "muscle rigidity", "slow movement (bradykinesia)", "balance problems", "small handwriting"],
        "description": "A progressive nervous system disorder that affects movement, causing tremors, stiffness, and slowing of movement.",
        "decision": {"urgency": "routine", "action": "Neurologist referral; medication and physical therapy", "specialist": "Neurologist"},
        "medical": {"tests": ["Clinical diagnosis", "DaTscan", "MRI brain", "Neuropsychological testing"], "medications": ["Levodopa/Carbidopa", "Pramipexole", "Ropinirole", "Selegiline"], "precautions": ["Fall prevention", "Physical therapy", "Occupational therapy", "Speech therapy"]}
    },
    {
        "disease": "Alzheimer's Disease",
        "symptoms": ["memory loss disrupting daily life", "confusion with time or place", "difficulty with familiar tasks", "personality changes", "language problems"],
        "description": "A progressive neurological disorder that causes brain cells to degenerate and die, leading to memory loss and cognitive decline.",
        "decision": {"urgency": "routine", "action": "Neurologist/geriatrician referral; caregiver support essential", "specialist": "Neurologist / Geriatrician"},
        "medical": {"tests": ["Cognitive tests (MMSE)", "MRI brain", "PET scan", "CSF biomarkers"], "medications": ["Donepezil", "Rivastigmine", "Memantine", "Galantamine"], "precautions": ["Safe home environment", "Caregiver support", "Mental stimulation", "Regular exercise"]}
    },
    {
        "disease": "Multiple Sclerosis",
        "symptoms": ["numbness or weakness in limbs", "vision problems", "fatigue", "dizziness", "bladder problems"],
        "description": "A disease in which the immune system attacks the protective sheath (myelin) covering nerve fibers, disrupting communication between brain and body.",
        "decision": {"urgency": "urgent", "action": "Neurologist referral; disease-modifying therapy", "specialist": "Neurologist"},
        "medical": {"tests": ["MRI brain and spine", "Lumbar puncture", "Evoked potentials", "OCT"], "medications": ["Interferon beta", "Glatiramer acetate", "Natalizumab", "Ocrelizumab"], "precautions": ["Avoid heat", "Regular exercise", "Vitamin D supplementation", "Stress management"]}
    },
    {
        "disease": "Meningitis",
        "symptoms": ["severe headache", "stiff neck", "high fever", "sensitivity to light", "nausea and vomiting"],
        "description": "Inflammation of the membranes (meninges) surrounding the brain and spinal cord, usually caused by infection.",
        "decision": {"urgency": "emergency", "action": "Emergency hospitalization; IV antibiotics immediately for bacterial meningitis", "specialist": "Infectious Disease Specialist / Neurologist"},
        "medical": {"tests": ["Lumbar puncture (CSF analysis)", "Blood cultures", "CT scan", "CBC"], "medications": ["Ceftriaxone", "Dexamethasone", "Acyclovir (viral)", "Vancomycin"], "precautions": ["Meningococcal vaccination", "Isolate patient", "Prophylaxis for close contacts"]}
    },
    {
        "disease": "Encephalitis",
        "symptoms": ["fever", "headache", "confusion", "seizures", "sensitivity to light"],
        "description": "Inflammation of the brain, usually caused by a viral infection, which can be life-threatening.",
        "decision": {"urgency": "emergency", "action": "Emergency hospitalization; antiviral treatment", "specialist": "Neurologist / Infectious Disease Specialist"},
        "medical": {"tests": ["MRI brain", "CSF analysis", "EEG", "PCR for viruses"], "medications": ["Acyclovir (HSV)", "IV corticosteroids", "Anticonvulsants"], "precautions": ["Mosquito protection (arboviral)", "Vaccination (Japanese encephalitis)", "Prompt treatment"]}
    },
    {
        "disease": "Bell's Palsy",
        "symptoms": ["sudden facial weakness or paralysis on one side", "drooping mouth", "difficulty closing eye", "drooling", "loss of taste"],
        "description": "A condition that causes sudden weakness in the muscles on one side of the face, thought to be caused by viral inflammation of the facial nerve.",
        "decision": {"urgency": "urgent", "action": "Seek medical care within 72 hours for best outcomes; steroids effective early", "specialist": "Neurologist"},
        "medical": {"tests": ["Clinical diagnosis", "MRI brain", "EMG", "Blood tests to rule out Lyme disease"], "medications": ["Prednisone", "Acyclovir", "Eye drops for dry eye"], "precautions": ["Eye protection", "Facial exercises", "Most cases resolve in 3-6 months"]}
    },
    {
        "disease": "Trigeminal Neuralgia",
        "symptoms": ["sudden severe facial pain", "electric shock-like pain", "pain triggered by touch or chewing", "pain lasting seconds to minutes", "facial spasm"],
        "description": "A chronic pain condition affecting the trigeminal nerve, causing extreme facial pain triggered by everyday activities.",
        "decision": {"urgency": "urgent", "action": "Neurologist referral; medication management", "specialist": "Neurologist / Neurosurgeon"},
        "medical": {"tests": ["MRI brain", "Clinical diagnosis", "Neurological examination"], "medications": ["Carbamazepine", "Oxcarbazepine", "Gabapentin", "Baclofen"], "precautions": ["Identify and avoid triggers", "Soft diet", "Surgical options if medication fails"]}
    },
    {
        "disease": "Guillain-Barre Syndrome",
        "symptoms": ["progressive muscle weakness starting in legs", "tingling in hands and feet", "difficulty walking", "facial weakness", "breathing difficulty"],
        "description": "A rare neurological disorder where the immune system mistakenly attacks the peripheral nervous system.",
        "decision": {"urgency": "emergency", "action": "Emergency hospitalization; monitor breathing; IVIG or plasmapheresis", "specialist": "Neurologist"},
        "medical": {"tests": ["Lumbar puncture", "Nerve conduction studies", "EMG", "Blood tests"], "medications": ["IVIG", "Plasmapheresis", "Pain management"], "precautions": ["ICU monitoring if breathing affected", "Physical rehabilitation", "DVT prophylaxis"]}
    },
    {
        "disease": "Transient Ischemic Attack",
        "symptoms": ["sudden numbness on one side", "confusion", "trouble speaking", "vision problems", "dizziness"],
        "description": "A brief episode of neurological dysfunction caused by temporary loss of blood flow to the brain, often called a mini-stroke.",
        "decision": {"urgency": "emergency", "action": "Seek emergency care immediately; high risk of full stroke within 48 hours", "specialist": "Neurologist"},
        "medical": {"tests": ["CT scan", "MRI brain", "Carotid ultrasound", "ECG", "Blood tests"], "medications": ["Aspirin", "Clopidogrel", "Anticoagulants", "Statins"], "precautions": ["Treat as stroke emergency", "Control BP and cholesterol", "Antiplatelet therapy"]}
    },
    {
        "disease": "Vertigo",
        "symptoms": ["spinning sensation", "dizziness", "nausea", "vomiting", "balance problems"],
        "description": "A symptom where a person feels as if they or the objects around them are moving when they are not, often caused by inner ear problems.",
        "decision": {"urgency": "routine", "action": "Epley maneuver for BPPV; see doctor if severe or persistent", "specialist": "ENT / Neurologist"},
        "medical": {"tests": ["Dix-Hallpike test", "MRI brain", "Audiometry", "Electronystagmography"], "medications": ["Meclizine", "Dimenhydrinate", "Betahistine", "Prochlorperazine"], "precautions": ["Avoid sudden head movements", "Fall prevention", "Vestibular rehabilitation"]}
    },


    # ══════════════════════════════════════════
    # ENDOCRINE / METABOLIC (10)
    # ══════════════════════════════════════════
    {
        "disease": "Type 1 Diabetes",
        "symptoms": ["excessive thirst", "frequent urination", "unexplained weight loss", "extreme hunger", "blurred vision"],
        "description": "An autoimmune condition where the pancreas produces little or no insulin, requiring lifelong insulin therapy.",
        "decision": {"urgency": "urgent", "action": "Endocrinologist referral; insulin therapy essential; monitor blood glucose", "specialist": "Endocrinologist"},
        "medical": {"tests": ["Fasting blood glucose", "HbA1c", "C-peptide", "Autoantibodies (GAD, IA-2)"], "medications": ["Insulin (basal-bolus regimen)", "Insulin pump therapy"], "precautions": ["Regular blood glucose monitoring", "Carbohydrate counting", "Carry fast-acting glucose", "Regular HbA1c checks"]}
    },
    {
        "disease": "Type 2 Diabetes",
        "symptoms": ["increased thirst", "frequent urination", "fatigue", "blurred vision", "slow-healing sores"],
        "description": "A chronic condition affecting the way the body processes blood sugar (glucose), often related to lifestyle factors.",
        "decision": {"urgency": "routine", "action": "Lifestyle changes; medication; regular monitoring", "specialist": "Endocrinologist / General Practitioner"},
        "medical": {"tests": ["Fasting blood glucose", "HbA1c", "OGTT", "Lipid profile"], "medications": ["Metformin", "Sitagliptin", "Empagliflozin", "Insulin"], "precautions": ["Healthy diet", "Regular exercise", "Weight management", "Foot care"]}
    },
    {
        "disease": "Hypothyroidism",
        "symptoms": ["fatigue", "weight gain", "cold intolerance", "constipation", "dry skin"],
        "description": "A condition where the thyroid gland doesn't produce enough thyroid hormone, slowing down many body functions.",
        "decision": {"urgency": "routine", "action": "Endocrinologist referral; thyroid hormone replacement therapy", "specialist": "Endocrinologist"},
        "medical": {"tests": ["TSH", "Free T4", "Free T3", "Thyroid antibodies"], "medications": ["Levothyroxine"], "precautions": ["Take medication on empty stomach", "Regular TSH monitoring", "Avoid excessive iodine"]}
    },
    {
        "disease": "Hyperthyroidism",
        "symptoms": ["weight loss", "rapid heartbeat", "anxiety", "tremors", "heat intolerance"],
        "description": "A condition where the thyroid gland produces too much thyroid hormone, accelerating the body's metabolism.",
        "decision": {"urgency": "urgent", "action": "Endocrinologist referral; antithyroid medication or radioiodine therapy", "specialist": "Endocrinologist"},
        "medical": {"tests": ["TSH (low)", "Free T4 (high)", "Thyroid scan", "Radioiodine uptake"], "medications": ["Methimazole", "Propylthiouracil", "Propranolol", "Radioiodine"], "precautions": ["Avoid iodine-rich foods", "Regular monitoring", "Eye care if Graves' disease"]}
    },
    {
        "disease": "Cushing's Syndrome",
        "symptoms": ["weight gain especially in face and abdomen", "purple stretch marks", "easy bruising", "muscle weakness", "high blood pressure"],
        "description": "A condition caused by prolonged exposure to high levels of cortisol, either from the body or from corticosteroid medications.",
        "decision": {"urgency": "urgent", "action": "Endocrinologist referral; identify and treat underlying cause", "specialist": "Endocrinologist"},
        "medical": {"tests": ["24-hour urinary cortisol", "Dexamethasone suppression test", "MRI pituitary", "ACTH levels"], "medications": ["Metyrapone", "Ketoconazole", "Mifepristone", "Surgery if tumor"], "precautions": ["Do not stop steroids abruptly", "Monitor blood pressure and glucose", "Bone density monitoring"]}
    },
    {
        "disease": "Addison's Disease",
        "symptoms": ["fatigue", "weight loss", "low blood pressure", "darkening of skin", "salt craving"],
        "description": "A disorder where the adrenal glands don't produce enough cortisol and aldosterone.",
        "decision": {"urgency": "urgent", "action": "Endocrinologist referral; hormone replacement; carry emergency injection", "specialist": "Endocrinologist"},
        "medical": {"tests": ["ACTH stimulation test", "Cortisol levels", "ACTH levels", "Electrolytes"], "medications": ["Hydrocortisone", "Fludrocortisone"], "precautions": ["Carry medical alert ID", "Stress dosing during illness", "Never miss medication"]}
    },
    {
        "disease": "Polycystic Ovary Syndrome",
        "symptoms": ["irregular periods", "excess androgen (acne, facial hair)", "polycystic ovaries", "weight gain", "difficulty getting pregnant"],
        "description": "A hormonal disorder common among women of reproductive age, causing enlarged ovaries with small cysts.",
        "decision": {"urgency": "routine", "action": "Gynecologist/endocrinologist referral; lifestyle changes and medication", "specialist": "Gynecologist / Endocrinologist"},
        "medical": {"tests": ["Pelvic ultrasound", "Hormone levels (LH, FSH, testosterone)", "Fasting glucose", "Lipid profile"], "medications": ["Metformin", "Clomiphene", "Oral contraceptives", "Spironolactone"], "precautions": ["Weight management", "Regular exercise", "Low-glycemic diet", "Regular monitoring"]}
    },
    {
        "disease": "Gout",
        "symptoms": ["sudden severe joint pain (usually big toe)", "swelling", "redness", "warmth in joint", "limited range of motion"],
        "description": "A form of inflammatory arthritis characterized by sudden, severe attacks of pain caused by urate crystal deposits in joints.",
        "decision": {"urgency": "urgent", "action": "Rest affected joint; anti-inflammatory medication; see doctor for uric acid management", "specialist": "Rheumatologist"},
        "medical": {"tests": ["Serum uric acid", "Joint fluid analysis", "X-ray", "Ultrasound"], "medications": ["Colchicine", "Indomethacin", "Allopurinol", "Febuxostat"], "precautions": ["Avoid purine-rich foods", "Limit alcohol", "Stay hydrated", "Maintain healthy weight"]}
    },
    {
        "disease": "Obesity",
        "symptoms": ["excess body weight (BMI >30)", "fatigue", "shortness of breath on exertion", "joint pain", "sleep apnea"],
        "description": "A complex disease involving an excessive amount of body fat that increases the risk of other diseases and health problems.",
        "decision": {"urgency": "routine", "action": "Lifestyle modification program; dietitian and exercise specialist referral", "specialist": "Endocrinologist / Bariatric Specialist"},
        "medical": {"tests": ["BMI calculation", "Waist circumference", "Blood glucose", "Lipid profile", "Thyroid function"], "medications": ["Orlistat", "Phentermine-topiramate", "Semaglutide", "Bariatric surgery"], "precautions": ["Caloric deficit diet", "Regular physical activity", "Behavioral therapy", "Sleep management"]}
    },
    {
        "disease": "Metabolic Syndrome",
        "symptoms": ["large waist circumference", "high blood pressure", "high blood sugar", "high triglycerides", "low HDL cholesterol"],
        "description": "A cluster of conditions that occur together, increasing the risk of heart disease, stroke, and type 2 diabetes.",
        "decision": {"urgency": "routine", "action": "Lifestyle changes; treat individual components; regular monitoring", "specialist": "Endocrinologist / Cardiologist"},
        "medical": {"tests": ["Fasting glucose", "Lipid profile", "Blood pressure", "Waist measurement"], "medications": ["Statins", "Metformin", "Antihypertensives", "Fibrates"], "precautions": ["Weight loss", "Regular exercise", "Heart-healthy diet", "Quit smoking"]}
    },


    # ══════════════════════════════════════════
    # MUSCULOSKELETAL (12)
    # ══════════════════════════════════════════
    {
        "disease": "Rheumatoid Arthritis",
        "symptoms": ["joint pain and swelling", "morning stiffness >1 hour", "fatigue", "symmetrical joint involvement", "joint deformity"],
        "description": "An autoimmune disease causing chronic inflammation of the joints, leading to pain, swelling, and eventual joint damage.",
        "decision": {"urgency": "urgent", "action": "Rheumatologist referral; early treatment prevents joint damage", "specialist": "Rheumatologist"},
        "medical": {"tests": ["RF", "Anti-CCP antibodies", "CRP/ESR", "X-ray joints"], "medications": ["Methotrexate", "Hydroxychloroquine", "Adalimumab", "Prednisone"], "precautions": ["Joint protection techniques", "Regular exercise", "Avoid smoking", "Regular monitoring"]}
    },
    {
        "disease": "Osteoarthritis",
        "symptoms": ["joint pain worsening with activity", "stiffness after rest", "joint swelling", "reduced range of motion", "bone spurs"],
        "description": "The most common form of arthritis, involving the wearing down of the protective cartilage that cushions the ends of bones.",
        "decision": {"urgency": "routine", "action": "Pain management; physiotherapy; weight management", "specialist": "Orthopedic Surgeon / Rheumatologist"},
        "medical": {"tests": ["X-ray joints", "MRI", "Joint fluid analysis"], "medications": ["Paracetamol", "NSAIDs", "Topical diclofenac", "Intra-articular corticosteroids"], "precautions": ["Weight management", "Low-impact exercise", "Joint protection", "Assistive devices"]}
    },
    {
        "disease": "Osteoporosis",
        "symptoms": ["back pain", "loss of height", "stooped posture", "bone fracture from minor fall", "fragile bones"],
        "description": "A condition where bones become weak and brittle, making them more susceptible to fractures.",
        "decision": {"urgency": "routine", "action": "Bone density scan; calcium and vitamin D supplementation; fall prevention", "specialist": "Endocrinologist / Rheumatologist"},
        "medical": {"tests": ["DEXA scan", "Calcium levels", "Vitamin D levels", "Bone turnover markers"], "medications": ["Alendronate", "Risedronate", "Denosumab", "Teriparatide"], "precautions": ["Calcium and vitamin D intake", "Weight-bearing exercise", "Fall prevention", "Avoid smoking and alcohol"]}
    },
    {
        "disease": "Fibromyalgia",
        "symptoms": ["widespread muscle pain", "fatigue", "sleep problems", "cognitive difficulties (fibro fog)", "headaches"],
        "description": "A disorder characterized by widespread musculoskeletal pain accompanied by fatigue, sleep, memory, and mood issues.",
        "decision": {"urgency": "routine", "action": "Rheumatologist referral; multidisciplinary management", "specialist": "Rheumatologist"},
        "medical": {"tests": ["Clinical diagnosis (tender points)", "Rule out other conditions", "CBC", "Thyroid function"], "medications": ["Duloxetine", "Milnacipran", "Pregabalin", "Amitriptyline"], "precautions": ["Regular low-impact exercise", "Sleep hygiene", "Stress management", "Cognitive behavioral therapy"]}
    },
    {
        "disease": "Lupus",
        "symptoms": ["butterfly-shaped facial rash", "joint pain", "fatigue", "photosensitivity", "hair loss"],
        "description": "A systemic autoimmune disease where the immune system attacks its own tissues, causing widespread inflammation.",
        "decision": {"urgency": "urgent", "action": "Rheumatologist referral; immunosuppressive therapy", "specialist": "Rheumatologist"},
        "medical": {"tests": ["ANA", "Anti-dsDNA", "Anti-Smith antibodies", "CBC", "Urinalysis"], "medications": ["Hydroxychloroquine", "Prednisone", "Azathioprine", "Belimumab"], "precautions": ["Sun protection", "Avoid UV exposure", "Regular monitoring of organs", "Vaccinations"]}
    },
    {
        "disease": "Ankylosing Spondylitis",
        "symptoms": ["chronic lower back pain", "morning stiffness improving with exercise", "reduced spinal flexibility", "fatigue", "eye inflammation"],
        "description": "An inflammatory arthritis primarily affecting the spine and sacroiliac joints, causing pain and stiffness.",
        "decision": {"urgency": "routine", "action": "Rheumatologist referral; physiotherapy and NSAIDs", "specialist": "Rheumatologist"},
        "medical": {"tests": ["HLA-B27", "MRI sacroiliac joints", "X-ray spine", "CRP/ESR"], "medications": ["NSAIDs", "Sulfasalazine", "Adalimumab", "Secukinumab"], "precautions": ["Daily stretching exercises", "Good posture", "Avoid smoking", "Swimming recommended"]}
    },
    {
        "disease": "Carpal Tunnel Syndrome",
        "symptoms": ["numbness and tingling in hand", "pain in wrist and hand", "weakness in grip", "symptoms worse at night", "dropping objects"],
        "description": "A condition caused by compression of the median nerve as it travels through the carpal tunnel in the wrist.",
        "decision": {"urgency": "routine", "action": "Wrist splinting; ergonomic changes; see doctor if severe", "specialist": "Orthopedic Surgeon / Neurologist"},
        "medical": {"tests": ["Nerve conduction study", "EMG", "Tinel's sign", "Phalen's test"], "medications": ["NSAIDs", "Corticosteroid injection", "Surgical decompression"], "precautions": ["Wrist splint at night", "Ergonomic keyboard", "Take breaks from repetitive tasks"]}
    },
    {
        "disease": "Tendinitis",
        "symptoms": ["pain near a joint", "tenderness", "mild swelling", "pain worsening with movement", "stiffness"],
        "description": "Inflammation or irritation of a tendon, most commonly occurring in the shoulder, elbow, wrist, knee, or heel.",
        "decision": {"urgency": "routine", "action": "RICE (Rest, Ice, Compression, Elevation); physiotherapy", "specialist": "Orthopedic Surgeon / Physiotherapist"},
        "medical": {"tests": ["Clinical examination", "Ultrasound", "MRI"], "medications": ["NSAIDs", "Corticosteroid injection", "Topical anti-inflammatories"], "precautions": ["Rest affected area", "Gradual return to activity", "Proper warm-up before exercise"]}
    },
    {
        "disease": "Bursitis",
        "symptoms": ["joint pain", "swelling", "tenderness", "warmth over joint", "limited range of motion"],
        "description": "Inflammation of the bursae, small fluid-filled sacs that cushion bones, tendons, and muscles near joints.",
        "decision": {"urgency": "routine", "action": "Rest and ice; anti-inflammatory medication; physiotherapy", "specialist": "Orthopedic Surgeon / Rheumatologist"},
        "medical": {"tests": ["Clinical examination", "Ultrasound", "MRI", "Bursal fluid aspiration"], "medications": ["NSAIDs", "Corticosteroid injection", "Antibiotics if septic"], "precautions": ["Avoid repetitive movements", "Protective padding", "Proper technique during activities"]}
    },
    {
        "disease": "Scoliosis",
        "symptoms": ["uneven shoulders", "one shoulder blade more prominent", "uneven waist", "one hip higher", "back pain"],
        "description": "An abnormal lateral curvature of the spine, most often diagnosed in adolescents.",
        "decision": {"urgency": "routine", "action": "Orthopedic evaluation; bracing or surgery depending on severity", "specialist": "Orthopedic Surgeon"},
        "medical": {"tests": ["X-ray spine (Cobb angle)", "MRI", "Physical examination"], "medications": ["Pain management", "Bracing", "Surgical correction if severe"], "precautions": ["Regular monitoring during growth", "Physical therapy", "Avoid heavy backpacks"]}
    },
    {
        "disease": "Herniated Disc",
        "symptoms": ["back or neck pain", "pain radiating to arm or leg", "numbness or tingling", "muscle weakness", "pain worsening with movement"],
        "description": "A condition where the soft center of a spinal disc pushes through a crack in the tougher exterior casing.",
        "decision": {"urgency": "urgent", "action": "Conservative treatment first; seek emergency care if bowel/bladder dysfunction", "specialist": "Orthopedic Surgeon / Neurosurgeon"},
        "medical": {"tests": ["MRI spine", "CT scan", "X-ray", "Nerve conduction study"], "medications": ["NSAIDs", "Muscle relaxants", "Corticosteroid injection", "Gabapentin"], "precautions": ["Proper lifting technique", "Core strengthening exercises", "Avoid prolonged sitting"]}
    },


    # ══════════════════════════════════════════
    # INFECTIOUS DISEASES (16)
    # ══════════════════════════════════════════
    {
        "disease": "COVID-19",
        "symptoms": ["fever", "dry cough", "fatigue", "loss of taste or smell", "shortness of breath"],
        "description": "A respiratory illness caused by the SARS-CoV-2 coronavirus, ranging from mild to severe disease.",
        "decision": {"urgency": "urgent", "action": "Isolate; seek emergency care if breathing difficulty or oxygen saturation <94%", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["RT-PCR test", "Rapid antigen test", "Chest CT", "Pulse oximetry"], "medications": ["Paxlovid", "Remdesivir", "Dexamethasone", "Anticoagulants"], "precautions": ["Isolation", "Vaccination", "Mask wearing", "Hand hygiene"]}
    },
    {
        "disease": "Influenza",
        "symptoms": ["sudden high fever", "body aches", "headache", "fatigue", "dry cough"],
        "description": "A contagious respiratory illness caused by influenza viruses, causing mild to severe illness.",
        "decision": {"urgency": "routine", "action": "Rest and fluids; antiviral within 48 hours of symptoms; seek care if high-risk", "specialist": "General Practitioner"},
        "medical": {"tests": ["Rapid influenza test", "PCR", "Throat swab"], "medications": ["Oseltamivir (Tamiflu)", "Zanamivir", "Baloxavir"], "precautions": ["Annual flu vaccine", "Hand hygiene", "Avoid close contact with sick people"]}
    },
    {
        "disease": "Common Cold",
        "symptoms": ["runny nose", "sneezing", "sore throat", "mild cough", "mild fever"],
        "description": "A viral infection of the upper respiratory tract, most commonly caused by rhinoviruses.",
        "decision": {"urgency": "routine", "action": "Rest, fluids, and OTC symptom relief; no antibiotics needed", "specialist": "General Practitioner"},
        "medical": {"tests": ["Clinical diagnosis"], "medications": ["Decongestants", "Antihistamines", "Paracetamol", "Throat lozenges"], "precautions": ["Hand washing", "Avoid touching face", "Cover coughs and sneezes"]}
    },
    {
        "disease": "Dengue Fever",
        "symptoms": ["high fever", "severe headache", "pain behind eyes", "joint and muscle pain", "skin rash"],
        "description": "A mosquito-borne viral infection causing a severe flu-like illness, sometimes progressing to dengue hemorrhagic fever.",
        "decision": {"urgency": "urgent", "action": "Hospitalization if severe; monitor platelet count; avoid NSAIDs", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["NS1 antigen", "Dengue IgM/IgG", "CBC (platelet count)", "Liver function tests"], "medications": ["Paracetamol (NOT aspirin/ibuprofen)", "IV fluids", "Platelet transfusion if severe"], "precautions": ["Mosquito repellent", "Eliminate standing water", "Wear protective clothing"]}
    },
    {
        "disease": "Malaria",
        "symptoms": ["cyclical fever and chills", "headache", "nausea", "muscle aches", "sweating"],
        "description": "A life-threatening disease caused by Plasmodium parasites transmitted through the bites of infected female Anopheles mosquitoes.",
        "decision": {"urgency": "urgent", "action": "Immediate antimalarial treatment; hospitalization for severe cases", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["Blood smear microscopy", "Rapid diagnostic test (RDT)", "PCR"], "medications": ["Artemether-lumefantrine", "Chloroquine", "Quinine", "Primaquine"], "precautions": ["Antimalarial prophylaxis when traveling", "Mosquito nets", "Insect repellent"]}
    },
    {
        "disease": "Typhoid",
        "symptoms": ["sustained high fever", "headache", "abdominal pain", "constipation or diarrhea", "rose-colored spots on trunk"],
        "description": "A bacterial infection caused by Salmonella typhi, spread through contaminated food and water.",
        "decision": {"urgency": "urgent", "action": "Antibiotic treatment; hospitalization if severe; strict hygiene", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["Widal test", "Blood culture", "Stool culture", "CBC"], "medications": ["Ciprofloxacin", "Azithromycin", "Ceftriaxone"], "precautions": ["Typhoid vaccination", "Safe water and food", "Hand hygiene"]}
    },
    {
        "disease": "Cholera",
        "symptoms": ["profuse watery diarrhea (rice-water stools)", "vomiting", "rapid dehydration", "muscle cramps", "sunken eyes"],
        "description": "An acute diarrheal illness caused by infection of the intestine with Vibrio cholerae bacteria.",
        "decision": {"urgency": "emergency", "action": "Immediate oral or IV rehydration; hospitalization for severe cases", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["Stool culture", "Rapid cholera test", "Electrolytes"], "medications": ["Oral rehydration salts", "IV fluids", "Doxycycline", "Azithromycin"], "precautions": ["Safe water and sanitation", "Cholera vaccine", "Hand hygiene", "Cook food thoroughly"]}
    },
    {
        "disease": "HIV/AIDS",
        "symptoms": ["flu-like illness (acute HIV)", "fatigue", "swollen lymph nodes", "weight loss", "recurrent infections"],
        "description": "HIV is a virus that attacks the immune system; AIDS is the late stage of HIV infection when the immune system is severely damaged.",
        "decision": {"urgency": "urgent", "action": "HIV testing; antiretroviral therapy (ART); regular monitoring", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["HIV antibody test", "CD4 count", "Viral load", "STI screening"], "medications": ["Tenofovir/Emtricitabine", "Dolutegravir", "Efavirenz", "PrEP for prevention"], "precautions": ["Safe sex practices", "Avoid sharing needles", "Regular monitoring", "Adherence to ART"]}
    },
    {
        "disease": "Lyme Disease",
        "symptoms": ["bull's-eye rash (erythema migrans)", "fever", "headache", "fatigue", "joint pain"],
        "description": "A bacterial infection caused by Borrelia burgdorferi, transmitted through the bite of infected black-legged ticks.",
        "decision": {"urgency": "urgent", "action": "Antibiotic treatment; early treatment prevents complications", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["ELISA", "Western blot", "Clinical diagnosis with rash"], "medications": ["Doxycycline", "Amoxicillin", "Cefuroxime"], "precautions": ["Tick repellent", "Check for ticks after outdoor activities", "Remove ticks promptly"]}
    },
    {
        "disease": "Chickenpox",
        "symptoms": ["itchy blister-like rash", "fever", "fatigue", "loss of appetite", "headache"],
        "description": "A highly contagious viral infection caused by the varicella-zoster virus, causing an itchy blister rash.",
        "decision": {"urgency": "routine", "action": "Symptomatic treatment; isolate; seek care if immunocompromised or complications", "specialist": "General Practitioner"},
        "medical": {"tests": ["Clinical diagnosis", "PCR if uncertain", "Tzanck smear"], "medications": ["Calamine lotion", "Antihistamines", "Acyclovir (high-risk patients)", "Paracetamol"], "precautions": ["Varicella vaccination", "Isolate until all lesions crusted", "Avoid scratching"]}
    },
    {
        "disease": "Measles",
        "symptoms": ["high fever", "cough", "runny nose", "red eyes", "Koplik's spots then rash"],
        "description": "A highly contagious viral disease that remains an important cause of death globally despite a safe vaccine.",
        "decision": {"urgency": "urgent", "action": "Isolate; supportive care; vitamin A supplementation; notify public health", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["Measles IgM antibody", "PCR", "Clinical diagnosis"], "medications": ["Vitamin A", "Supportive care", "Antibiotics for secondary infections"], "precautions": ["MMR vaccination", "Isolation for 4 days after rash onset", "Post-exposure prophylaxis"]}
    },
    {
        "disease": "Rabies",
        "symptoms": ["fever", "headache", "anxiety", "confusion", "hydrophobia (fear of water)"],
        "description": "A deadly viral disease transmitted through the saliva of infected animals, almost always fatal once symptoms appear.",
        "decision": {"urgency": "emergency", "action": "Immediate wound cleaning and post-exposure prophylaxis (PEP) after animal bite", "specialist": "Emergency Medicine / Infectious Disease Specialist"},
        "medical": {"tests": ["Clinical diagnosis", "DFA test on brain tissue", "Skin biopsy"], "medications": ["Rabies immunoglobulin", "Rabies vaccine (PEP)", "Wound care"], "precautions": ["Pre-exposure vaccination for high-risk", "Avoid contact with wild animals", "Immediate PEP after bite"]}
    },
    {
        "disease": "Tetanus",
        "symptoms": ["jaw cramping (lockjaw)", "muscle stiffness", "muscle spasms", "difficulty swallowing", "fever"],
        "description": "A serious bacterial infection caused by Clostridium tetani, affecting the nervous system and causing muscle stiffness.",
        "decision": {"urgency": "emergency", "action": "Emergency hospitalization; tetanus immunoglobulin; ICU care", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["Clinical diagnosis", "Wound culture"], "medications": ["Tetanus immunoglobulin", "Metronidazole", "Diazepam", "Tetanus toxoid"], "precautions": ["DTaP/Td vaccination", "Wound care", "Booster every 10 years"]}
    },
    {
        "disease": "Mumps",
        "symptoms": ["swollen salivary glands", "facial pain", "fever", "headache", "muscle aches"],
        "description": "A contagious viral infection that primarily affects the salivary glands, causing swelling of the cheeks and jaw.",
        "decision": {"urgency": "routine", "action": "Supportive care; isolate; notify public health", "specialist": "General Practitioner"},
        "medical": {"tests": ["Mumps IgM antibody", "PCR", "Clinical diagnosis"], "medications": ["Paracetamol", "Ibuprofen", "Supportive care"], "precautions": ["MMR vaccination", "Isolation for 5 days after swelling onset"]}
    },
    {
        "disease": "Rubella",
        "symptoms": ["mild fever", "red rash starting on face", "swollen lymph nodes", "joint pain", "runny nose"],
        "description": "A contagious viral infection preventable by vaccine, dangerous in pregnancy as it can cause congenital rubella syndrome.",
        "decision": {"urgency": "urgent", "action": "Isolate; urgent care if pregnant; notify public health", "specialist": "Infectious Disease Specialist"},
        "medical": {"tests": ["Rubella IgM antibody", "PCR", "Clinical diagnosis"], "medications": ["Supportive care", "Paracetamol"], "precautions": ["MMR vaccination", "Avoid contact with pregnant women", "Isolation"]}
    },
    {
        "disease": "Hepatitis A",
        "symptoms": ["jaundice", "fatigue", "abdominal pain", "nausea", "dark urine"],
        "description": "A highly contagious liver infection caused by the hepatitis A virus, spread through contaminated food and water.",
        "decision": {"urgency": "urgent", "action": "Supportive care; rest; avoid alcohol; notify contacts for vaccination", "specialist": "Hepatologist / General Practitioner"},
        "medical": {"tests": ["Anti-HAV IgM", "Liver function tests", "Bilirubin"], "medications": ["Supportive care", "Rest", "Adequate nutrition"], "precautions": ["Hepatitis A vaccination", "Safe food and water", "Hand hygiene"]}
    },


    # ══════════════════════════════════════════
    # MENTAL HEALTH (12)
    # ══════════════════════════════════════════
    {
        "disease": "Depression",
        "symptoms": ["persistent sadness", "loss of interest", "fatigue", "sleep disturbances", "feelings of worthlessness"],
        "description": "A mood disorder causing persistent feelings of sadness and loss of interest, affecting daily functioning.",
        "decision": {"urgency": "urgent", "action": "Psychiatrist/psychologist referral; seek emergency care if suicidal thoughts", "specialist": "Psychiatrist"},
        "medical": {"tests": ["PHQ-9 screening", "Thyroid function", "CBC", "Clinical interview"], "medications": ["Sertraline", "Fluoxetine", "Escitalopram", "Venlafaxine"], "precautions": ["Regular therapy", "Exercise", "Social support", "Avoid alcohol"]}
    },
    {
        "disease": "Anxiety Disorder",
        "symptoms": ["excessive worry", "restlessness", "fatigue", "difficulty concentrating", "muscle tension"],
        "description": "A mental health disorder characterized by persistent, excessive worry about various aspects of life.",
        "decision": {"urgency": "routine", "action": "Psychologist/psychiatrist referral; therapy and medication", "specialist": "Psychiatrist / Psychologist"},
        "medical": {"tests": ["GAD-7 screening", "Clinical interview", "Rule out medical causes"], "medications": ["SSRIs", "SNRIs", "Buspirone", "Benzodiazepines (short-term)"], "precautions": ["Cognitive behavioral therapy", "Relaxation techniques", "Regular exercise", "Limit caffeine"]}
    },
    {
        "disease": "Bipolar Disorder",
        "symptoms": ["episodes of mania (elevated mood, decreased sleep)", "episodes of depression", "impulsive behavior", "racing thoughts", "grandiosity"],
        "description": "A mental health condition causing extreme mood swings including emotional highs (mania) and lows (depression).",
        "decision": {"urgency": "urgent", "action": "Psychiatrist referral; mood stabilizers; seek emergency care during severe mania", "specialist": "Psychiatrist"},
        "medical": {"tests": ["Clinical interview", "Mood charting", "Thyroid function", "Rule out medical causes"], "medications": ["Lithium", "Valproate", "Quetiapine", "Lamotrigine"], "precautions": ["Medication adherence", "Regular sleep schedule", "Avoid alcohol and drugs", "Mood monitoring"]}
    },
    {
        "disease": "Schizophrenia",
        "symptoms": ["hallucinations", "delusions", "disorganized thinking", "flat affect", "social withdrawal"],
        "description": "A serious mental disorder in which people interpret reality abnormally, causing hallucinations, delusions, and disordered thinking.",
        "decision": {"urgency": "urgent", "action": "Psychiatrist referral; antipsychotic medication; community support", "specialist": "Psychiatrist"},
        "medical": {"tests": ["Clinical interview", "Brain MRI", "Blood tests to rule out organic causes"], "medications": ["Risperidone", "Olanzapine", "Clozapine", "Haloperidol"], "precautions": ["Medication adherence", "Avoid cannabis", "Family support", "Regular follow-up"]}
    },
    {
        "disease": "PTSD",
        "symptoms": ["flashbacks", "nightmares", "severe anxiety", "avoidance of trauma reminders", "emotional numbness"],
        "description": "Post-Traumatic Stress Disorder develops after experiencing or witnessing a traumatic event.",
        "decision": {"urgency": "urgent", "action": "Trauma-focused therapy; psychiatrist referral", "specialist": "Psychiatrist / Psychologist"},
        "medical": {"tests": ["PCL-5 screening", "Clinical interview"], "medications": ["Sertraline", "Paroxetine", "Prazosin (nightmares)", "Venlafaxine"], "precautions": ["Trauma-focused CBT", "EMDR therapy", "Avoid alcohol", "Support groups"]}
    },
    {
        "disease": "OCD",
        "symptoms": ["intrusive unwanted thoughts (obsessions)", "repetitive behaviors (compulsions)", "anxiety", "time-consuming rituals", "distress"],
        "description": "Obsessive-Compulsive Disorder features a pattern of unwanted thoughts and fears leading to repetitive behaviors.",
        "decision": {"urgency": "routine", "action": "Psychiatrist/psychologist referral; ERP therapy and medication", "specialist": "Psychiatrist / Psychologist"},
        "medical": {"tests": ["Y-BOCS scale", "Clinical interview"], "medications": ["Fluvoxamine", "Sertraline", "Clomipramine", "Fluoxetine"], "precautions": ["Exposure and response prevention therapy", "Avoid reassurance-seeking", "Regular therapy"]}
    },
    {
        "disease": "Panic Disorder",
        "symptoms": ["sudden intense fear (panic attacks)", "racing heart", "sweating", "trembling", "fear of losing control"],
        "description": "A type of anxiety disorder characterized by recurrent unexpected panic attacks and fear of future attacks.",
        "decision": {"urgency": "urgent", "action": "Rule out cardiac causes; psychiatrist referral; CBT therapy", "specialist": "Psychiatrist"},
        "medical": {"tests": ["ECG to rule out cardiac cause", "Clinical interview", "Thyroid function"], "medications": ["SSRIs", "SNRIs", "Clonazepam (short-term)", "Propranolol"], "precautions": ["Breathing techniques", "CBT", "Avoid caffeine", "Regular exercise"]}
    },
    {
        "disease": "ADHD",
        "symptoms": ["inattention", "hyperactivity", "impulsivity", "difficulty organizing tasks", "forgetfulness"],
        "description": "Attention-Deficit/Hyperactivity Disorder is a neurodevelopmental disorder affecting attention, impulse control, and activity level.",
        "decision": {"urgency": "routine", "action": "Psychiatrist/pediatrician referral; behavioral therapy and medication", "specialist": "Psychiatrist / Pediatrician"},
        "medical": {"tests": ["Conners rating scales", "Clinical interview", "Neuropsychological testing"], "medications": ["Methylphenidate", "Amphetamine salts", "Atomoxetine", "Guanfacine"], "precautions": ["Structured routines", "Behavioral therapy", "School accommodations", "Regular monitoring"]}
    },
    {
        "disease": "Autism Spectrum Disorder",
        "symptoms": ["difficulty with social communication", "repetitive behaviors", "restricted interests", "sensory sensitivities", "delayed speech"],
        "description": "A neurodevelopmental disorder characterized by challenges with social skills, repetitive behaviors, and communication.",
        "decision": {"urgency": "routine", "action": "Early intervention; multidisciplinary team evaluation", "specialist": "Developmental Pediatrician / Psychiatrist"},
        "medical": {"tests": ["ADOS-2 assessment", "ADI-R", "Developmental screening", "Genetic testing"], "medications": ["Risperidone (irritability)", "Aripiprazole", "Behavioral therapy (primary)"], "precautions": ["Early intervention", "ABA therapy", "Speech therapy", "Occupational therapy"]}
    },
    {
        "disease": "Eating Disorders",
        "symptoms": ["extreme restriction of food intake", "binge eating", "purging behaviors", "distorted body image", "excessive exercise"],
        "description": "Serious conditions related to persistent eating behaviors that negatively impact health, emotions, and ability to function.",
        "decision": {"urgency": "urgent", "action": "Psychiatrist and dietitian referral; medical monitoring for complications", "specialist": "Psychiatrist / Dietitian"},
        "medical": {"tests": ["Electrolytes", "ECG", "Bone density", "CBC", "Liver function"], "medications": ["Fluoxetine (bulimia)", "Olanzapine (anorexia)", "Nutritional rehabilitation"], "precautions": ["Multidisciplinary treatment", "Medical monitoring", "Family-based therapy"]}
    },
    {
        "disease": "Insomnia",
        "symptoms": ["difficulty falling asleep", "waking up frequently", "waking too early", "daytime fatigue", "irritability"],
        "description": "A sleep disorder characterized by difficulty falling or staying asleep, leading to daytime impairment.",
        "decision": {"urgency": "routine", "action": "Sleep hygiene; CBT-I therapy; see doctor if persistent", "specialist": "Sleep Specialist / Psychiatrist"},
        "medical": {"tests": ["Sleep diary", "Polysomnography", "Actigraphy", "Rule out underlying conditions"], "medications": ["Melatonin", "Zolpidem (short-term)", "Doxepin", "Eszopiclone"], "precautions": ["Consistent sleep schedule", "Avoid screens before bed", "Limit caffeine", "CBT-I therapy"]}
    },
    {
        "disease": "Substance Use Disorder",
        "symptoms": ["inability to control substance use", "cravings", "withdrawal symptoms", "neglecting responsibilities", "continued use despite harm"],
        "description": "A condition where use of substances leads to significant impairment or distress.",
        "decision": {"urgency": "urgent", "action": "Addiction specialist referral; detoxification program; counseling", "specialist": "Addiction Psychiatrist"},
        "medical": {"tests": ["Urine drug screen", "Liver function tests", "CBC", "HIV/Hepatitis screening"], "medications": ["Naltrexone", "Buprenorphine", "Methadone", "Disulfiram"], "precautions": ["Supervised detox", "Counseling", "Support groups (AA/NA)", "Relapse prevention"]}
    },


    # ══════════════════════════════════════════
    # SKIN (13)
    # ══════════════════════════════════════════
    {
        "disease": "Eczema",
        "symptoms": ["itchy skin", "red or brownish-gray patches", "dry skin", "small raised bumps", "thickened skin"],
        "description": "A condition that makes skin red and itchy, common in children but can occur at any age.",
        "decision": {"urgency": "routine", "action": "Moisturize regularly; topical corticosteroids; avoid triggers", "specialist": "Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis", "Patch testing", "Skin biopsy if uncertain"], "medications": ["Topical corticosteroids", "Tacrolimus", "Dupilumab", "Antihistamines"], "precautions": ["Moisturize twice daily", "Avoid harsh soaps", "Identify and avoid triggers", "Lukewarm baths"]}
    },
    {
        "disease": "Psoriasis",
        "symptoms": ["red patches covered with thick silvery scales", "dry cracked skin", "itching or burning", "thickened nails", "joint swelling"],
        "description": "A skin disease that causes red, itchy scaly patches, most commonly on the knees, elbows, trunk, and scalp.",
        "decision": {"urgency": "routine", "action": "Dermatologist referral; topical treatments and phototherapy", "specialist": "Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis", "Skin biopsy"], "medications": ["Topical corticosteroids", "Methotrexate", "Adalimumab", "Secukinumab"], "precautions": ["Moisturize regularly", "Avoid triggers (stress, infections)", "Sun exposure in moderation"]}
    },
    {
        "disease": "Acne",
        "symptoms": ["whiteheads", "blackheads", "pimples", "cysts", "oily skin"],
        "description": "A skin condition that occurs when hair follicles become plugged with oil and dead skin cells.",
        "decision": {"urgency": "routine", "action": "Topical treatments; see dermatologist for severe or scarring acne", "specialist": "Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis", "Hormonal tests if suspected hormonal cause"], "medications": ["Benzoyl peroxide", "Tretinoin", "Doxycycline", "Isotretinoin"], "precautions": ["Gentle face washing twice daily", "Non-comedogenic products", "Avoid picking", "Sun protection with isotretinoin"]}
    },
    {
        "disease": "Rosacea",
        "symptoms": ["facial redness", "swollen red bumps", "eye problems", "enlarged nose", "visible blood vessels"],
        "description": "A common skin condition causing redness and visible blood vessels in the face, sometimes producing acne-like bumps.",
        "decision": {"urgency": "routine", "action": "Dermatologist referral; avoid triggers; topical treatment", "specialist": "Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis"], "medications": ["Metronidazole gel", "Azelaic acid", "Doxycycline", "Brimonidine"], "precautions": ["Avoid sun exposure", "Use sunscreen", "Avoid spicy food and alcohol", "Gentle skincare"]}
    },
    {
        "disease": "Urticaria",
        "symptoms": ["raised itchy welts (hives)", "redness", "swelling", "burning sensation", "angioedema"],
        "description": "A skin reaction causing itchy welts (hives) that can appear anywhere on the body, triggered by allergens or unknown causes.",
        "decision": {"urgency": "urgent", "action": "Antihistamines; seek emergency care if throat swelling or breathing difficulty", "specialist": "Allergist / Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis", "Allergy testing", "CBC", "Thyroid function"], "medications": ["Cetirizine", "Loratadine", "Fexofenadine", "Epinephrine if anaphylaxis"], "precautions": ["Identify and avoid triggers", "Carry antihistamines", "Carry epinephrine if severe"]}
    },
    {
        "disease": "Cellulitis",
        "symptoms": ["red swollen skin", "warmth", "tenderness", "fever", "skin dimpling"],
        "description": "A common bacterial skin infection causing redness, swelling, and pain in the infected area of skin.",
        "decision": {"urgency": "urgent", "action": "Antibiotic treatment; seek ER if rapidly spreading or fever", "specialist": "Dermatologist / General Practitioner"},
        "medical": {"tests": ["Clinical diagnosis", "CBC", "Blood culture if severe", "Wound culture"], "medications": ["Flucloxacillin", "Amoxicillin-clavulanate", "Clindamycin", "IV antibiotics if severe"], "precautions": ["Elevate affected limb", "Complete antibiotic course", "Wound care", "Treat underlying skin conditions"]}
    },
    {
        "disease": "Shingles",
        "symptoms": ["painful rash on one side of body", "burning pain", "blisters", "itching", "sensitivity to touch"],
        "description": "A viral infection caused by the varicella-zoster virus (same virus as chickenpox) causing a painful rash.",
        "decision": {"urgency": "urgent", "action": "Antiviral treatment within 72 hours of rash onset; pain management", "specialist": "Dermatologist / General Practitioner"},
        "medical": {"tests": ["Clinical diagnosis", "PCR if uncertain", "Tzanck smear"], "medications": ["Acyclovir", "Valacyclovir", "Famciclovir", "Gabapentin for pain"], "precautions": ["Shingles vaccine (Shingrix)", "Avoid contact with immunocompromised individuals", "Keep rash covered"]}
    },
    {
        "disease": "Ringworm",
        "symptoms": ["ring-shaped rash", "itching", "red scaly patches", "hair loss if scalp affected", "nail thickening"],
        "description": "A common fungal infection of the skin (not caused by a worm) causing a ring-shaped rash.",
        "decision": {"urgency": "routine", "action": "Antifungal cream; see doctor if scalp or nail involvement", "specialist": "Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis", "KOH preparation", "Fungal culture"], "medications": ["Clotrimazole", "Terbinafine", "Griseofulvin (oral)", "Fluconazole"], "precautions": ["Keep skin dry", "Avoid sharing personal items", "Wash clothing and bedding"]}
    },
    {
        "disease": "Scabies",
        "symptoms": ["intense itching (worse at night)", "pimple-like rash", "burrow tracks in skin", "sores from scratching", "rash between fingers"],
        "description": "A skin infestation caused by a tiny burrowing mite, causing intense itching and a pimple-like rash.",
        "decision": {"urgency": "urgent", "action": "Prescription scabicide; treat all household contacts simultaneously", "specialist": "Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis", "Skin scraping microscopy"], "medications": ["Permethrin cream 5%", "Ivermectin (oral)", "Antihistamines for itch"], "precautions": ["Treat all contacts simultaneously", "Wash all clothing and bedding", "Avoid close contact until treated"]}
    },
    {
        "disease": "Melanoma",
        "symptoms": ["changing mole", "asymmetric lesion", "irregular border", "multiple colors in lesion", "diameter >6mm"],
        "description": "The most serious type of skin cancer, developing in the cells (melanocytes) that produce melanin.",
        "decision": {"urgency": "urgent", "action": "Urgent dermatologist referral; biopsy required; early detection is critical", "specialist": "Dermatologist / Oncologist"},
        "medical": {"tests": ["Dermoscopy", "Excisional biopsy", "Sentinel lymph node biopsy", "PET scan"], "medications": ["Surgical excision", "Pembrolizumab", "Nivolumab", "BRAF inhibitors"], "precautions": ["Regular skin self-examination", "Annual dermatologist check", "Sunscreen SPF 50+", "Avoid tanning beds"]}
    },
    {
        "disease": "Basal Cell Carcinoma",
        "symptoms": ["pearly or waxy bump", "flat flesh-colored lesion", "bleeding or scabbing sore", "pink growth with raised edges", "scar-like lesion"],
        "description": "The most common form of skin cancer, arising from basal cells in the deepest layer of the epidermis.",
        "decision": {"urgency": "urgent", "action": "Dermatologist referral; surgical excision", "specialist": "Dermatologist / Oncologist"},
        "medical": {"tests": ["Skin biopsy", "Dermoscopy"], "medications": ["Surgical excision", "Mohs surgery", "Vismodegib", "Radiation therapy"], "precautions": ["Sun protection", "Regular skin checks", "Avoid tanning beds"]}
    },
    {
        "disease": "Vitiligo",
        "symptoms": ["white patches on skin", "premature whitening of hair", "loss of color in mouth lining", "loss of color in retina", "patchy skin discoloration"],
        "description": "A condition in which the skin loses its pigment cells (melanocytes), resulting in discolored patches.",
        "decision": {"urgency": "routine", "action": "Dermatologist referral; cosmetic and medical treatment options", "specialist": "Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis", "Wood's lamp examination", "Skin biopsy", "Thyroid function"], "medications": ["Topical corticosteroids", "Tacrolimus", "Narrowband UVB phototherapy", "Ruxolitinib cream"], "precautions": ["Sun protection", "Psychological support", "Camouflage cosmetics"]}
    },
    {
        "disease": "Alopecia",
        "symptoms": ["patchy hair loss", "sudden hair loss", "full scalp hair loss", "hair loss on body", "nail pitting"],
        "description": "Hair loss that can affect just the scalp or the entire body, caused by various conditions including autoimmune disease.",
        "decision": {"urgency": "routine", "action": "Dermatologist referral; identify underlying cause", "specialist": "Dermatologist"},
        "medical": {"tests": ["Clinical diagnosis", "Scalp biopsy", "Blood tests (thyroid, iron, hormones)"], "medications": ["Minoxidil", "Corticosteroid injections", "Baricitinib", "Finasteride"], "precautions": ["Gentle hair care", "Avoid tight hairstyles", "Psychological support"]}
    },


    # ══════════════════════════════════════════
    # UROLOGICAL / RENAL (8)
    # ══════════════════════════════════════════
    {
        "disease": "Urinary Tract Infection",
        "symptoms": ["burning urination", "frequent urination", "cloudy urine", "strong-smelling urine", "pelvic pain"],
        "description": "An infection in any part of the urinary system, most commonly affecting the bladder and urethra.",
        "decision": {"urgency": "routine", "action": "Antibiotics; increase fluid intake; seek care if fever or back pain (kidney involvement)", "specialist": "General Practitioner / Urologist"},
        "medical": {"tests": ["Urinalysis", "Urine culture", "Blood tests if pyelonephritis suspected"], "medications": ["Nitrofurantoin", "Trimethoprim-sulfamethoxazole", "Ciprofloxacin", "Fosfomycin"], "precautions": ["Stay hydrated", "Wipe front to back", "Urinate after intercourse", "Avoid irritating products"]}
    },
    {
        "disease": "Kidney Stones",
        "symptoms": ["severe flank pain", "pain radiating to groin", "blood in urine", "nausea", "frequent urination"],
        "description": "Hard deposits made of minerals and salts that form inside the kidneys and can cause severe pain when passing.",
        "decision": {"urgency": "urgent", "action": "Pain management; hydration; urologist referral for large stones", "specialist": "Urologist"},
        "medical": {"tests": ["CT scan (non-contrast)", "Urinalysis", "Ultrasound", "24-hour urine collection"], "medications": ["NSAIDs", "Tamsulosin (alpha-blocker)", "Lithotripsy", "Surgical removal"], "precautions": ["Drink 2-3 liters water daily", "Low-sodium diet", "Limit oxalate-rich foods", "Adequate calcium intake"]}
    },
    {
        "disease": "Chronic Kidney Disease",
        "symptoms": ["fatigue", "swelling in legs", "decreased urine output", "shortness of breath", "nausea"],
        "description": "A long-term condition where the kidneys don't work as well as they should, often caused by diabetes or hypertension.",
        "decision": {"urgency": "urgent", "action": "Nephrologist referral; control underlying causes; monitor kidney function", "specialist": "Nephrologist"},
        "medical": {"tests": ["eGFR", "Serum creatinine", "Urinalysis", "Kidney ultrasound", "Renal biopsy"], "medications": ["ACE inhibitors", "ARBs", "Erythropoietin", "Phosphate binders"], "precautions": ["Control blood pressure and diabetes", "Low-protein diet", "Avoid nephrotoxic drugs", "Regular monitoring"]}
    },
    {
        "disease": "Acute Kidney Injury",
        "symptoms": ["decreased urine output", "fluid retention", "fatigue", "confusion", "nausea"],
        "description": "A sudden episode of kidney failure or kidney damage that happens within a few hours or days.",
        "decision": {"urgency": "emergency", "action": "Emergency hospitalization; identify and treat underlying cause", "specialist": "Nephrologist"},
        "medical": {"tests": ["Serum creatinine", "BUN", "Urinalysis", "Kidney ultrasound", "Electrolytes"], "medications": ["IV fluids", "Diuretics", "Dialysis if severe", "Treat underlying cause"], "precautions": ["Avoid nephrotoxic medications", "Monitor fluid balance", "Regular kidney function tests"]}
    },
    {
        "disease": "Prostate Enlargement",
        "symptoms": ["frequent urination", "difficulty starting urination", "weak urine stream", "incomplete bladder emptying", "nocturia"],
        "description": "Benign prostatic hyperplasia (BPH) is a noncancerous enlargement of the prostate gland common in older men.",
        "decision": {"urgency": "routine", "action": "Urologist referral; medication or surgery depending on severity", "specialist": "Urologist"},
        "medical": {"tests": ["PSA test", "Digital rectal exam", "Urodynamic studies", "Ultrasound"], "medications": ["Tamsulosin", "Finasteride", "Dutasteride", "Tadalafil"], "precautions": ["Limit fluids before bedtime", "Avoid caffeine and alcohol", "Regular urologist follow-up"]}
    },
    {
        "disease": "Bladder Cancer",
        "symptoms": ["blood in urine", "frequent urination", "painful urination", "back pain", "pelvic pain"],
        "description": "Cancer that begins in the cells of the bladder, most commonly in the urothelial cells lining the inside of the bladder.",
        "decision": {"urgency": "urgent", "action": "Urgent urologist referral; cystoscopy and biopsy required", "specialist": "Urologist / Oncologist"},
        "medical": {"tests": ["Cystoscopy", "Urine cytology", "CT urogram", "Biopsy"], "medications": ["BCG immunotherapy", "Chemotherapy", "Immunotherapy (pembrolizumab)", "Surgical resection"], "precautions": ["Quit smoking", "Avoid chemical exposure", "Regular follow-up cystoscopy"]}
    },
    {
        "disease": "Glomerulonephritis",
        "symptoms": ["blood in urine (pink or cola-colored)", "protein in urine (foamy urine)", "high blood pressure", "fluid retention", "fatigue"],
        "description": "Inflammation of the tiny filters in the kidneys (glomeruli) that can be acute or chronic.",
        "decision": {"urgency": "urgent", "action": "Nephrologist referral; treat underlying cause", "specialist": "Nephrologist"},
        "medical": {"tests": ["Urinalysis", "24-hour urine protein", "Kidney biopsy", "Complement levels", "ANA"], "medications": ["Corticosteroids", "Immunosuppressants", "ACE inhibitors", "Diuretics"], "precautions": ["Control blood pressure", "Low-sodium diet", "Monitor kidney function", "Treat infections promptly"]}
    },
    {
        "disease": "Polycystic Kidney Disease",
        "symptoms": ["high blood pressure", "back or flank pain", "blood in urine", "abdominal fullness", "kidney stones"],
        "description": "An inherited disorder in which clusters of cysts develop primarily within the kidneys, causing them to enlarge.",
        "decision": {"urgency": "urgent", "action": "Nephrologist referral; blood pressure control; genetic counseling", "specialist": "Nephrologist"},
        "medical": {"tests": ["Kidney ultrasound", "MRI", "Genetic testing", "Urinalysis"], "medications": ["Tolvaptan", "ACE inhibitors", "ARBs", "Pain management"], "precautions": ["Control blood pressure", "Stay hydrated", "Avoid nephrotoxic drugs", "Regular monitoring"]}
    },


    # ══════════════════════════════════════════
    # EYE / ENT (10)
    # ══════════════════════════════════════════
    {
        "disease": "Conjunctivitis",
        "symptoms": ["red eyes", "eye discharge", "itching", "tearing", "sensitivity to light"],
        "description": "Inflammation or infection of the transparent membrane lining the eyelid and eyeball (conjunctiva).",
        "decision": {"urgency": "routine", "action": "Eye drops; avoid touching eyes; see doctor if severe or vision affected", "specialist": "Ophthalmologist"},
        "medical": {"tests": ["Clinical diagnosis", "Eye swab culture if bacterial"], "medications": ["Antibiotic eye drops (bacterial)", "Antihistamine drops (allergic)", "Artificial tears"], "precautions": ["Wash hands frequently", "Avoid touching eyes", "Do not share towels", "Discard contact lenses"]}
    },
    {
        "disease": "Glaucoma",
        "symptoms": ["gradual loss of peripheral vision", "tunnel vision", "eye pain", "blurred vision", "halos around lights"],
        "description": "A group of eye conditions that damage the optic nerve, often caused by abnormally high pressure in the eye.",
        "decision": {"urgency": "urgent", "action": "Ophthalmologist referral; acute angle-closure is an emergency", "specialist": "Ophthalmologist"},
        "medical": {"tests": ["Tonometry (eye pressure)", "Visual field test", "OCT", "Gonioscopy"], "medications": ["Timolol eye drops", "Latanoprost", "Brimonidine", "Laser trabeculoplasty"], "precautions": ["Regular eye pressure checks", "Annual eye exams", "Medication adherence"]}
    },
    {
        "disease": "Cataracts",
        "symptoms": ["cloudy or blurry vision", "faded colors", "glare sensitivity", "poor night vision", "double vision"],
        "description": "A clouding of the normally clear lens of the eye, leading to decreased vision.",
        "decision": {"urgency": "routine", "action": "Ophthalmologist referral; surgery when vision significantly impaired", "specialist": "Ophthalmologist"},
        "medical": {"tests": ["Slit-lamp examination", "Visual acuity test", "Retinal exam"], "medications": ["Surgical lens replacement (phacoemulsification)"], "precautions": ["UV-protective sunglasses", "Quit smoking", "Control diabetes", "Regular eye exams"]}
    },
    {
        "disease": "Macular Degeneration",
        "symptoms": ["blurred central vision", "visual distortions", "difficulty reading", "reduced color intensity", "dark area in central vision"],
        "description": "A disease that blurs the sharp, central vision needed for activities like reading and driving.",
        "decision": {"urgency": "urgent", "action": "Ophthalmologist referral; anti-VEGF injections for wet AMD", "specialist": "Ophthalmologist"},
        "medical": {"tests": ["Amsler grid test", "OCT", "Fluorescein angiography", "Visual acuity"], "medications": ["Ranibizumab", "Bevacizumab", "Aflibercept", "AREDS2 supplements"], "precautions": ["Quit smoking", "AREDS2 vitamins", "Regular eye exams", "UV protection"]}
    },
    {
        "disease": "Otitis Media",
        "symptoms": ["ear pain", "fever", "hearing difficulty", "fluid draining from ear", "irritability in children"],
        "description": "An infection of the middle ear, most common in children, causing pain and sometimes temporary hearing loss.",
        "decision": {"urgency": "urgent", "action": "Antibiotics if bacterial; pain management; ENT referral if recurrent", "specialist": "ENT Specialist / Pediatrician"},
        "medical": {"tests": ["Otoscopy", "Tympanometry", "Hearing test"], "medications": ["Amoxicillin", "Amoxicillin-clavulanate", "Paracetamol for pain"], "precautions": ["Breastfeeding reduces risk", "Avoid secondhand smoke", "Pneumococcal vaccination"]}
    },
    {
        "disease": "Sinusitis",
        "symptoms": ["facial pain and pressure", "nasal congestion", "thick nasal discharge", "reduced sense of smell", "headache"],
        "description": "Inflammation of the sinuses, usually caused by infection, allergies, or autoimmune issues.",
        "decision": {"urgency": "routine", "action": "Saline rinse; decongestants; antibiotics if bacterial and >10 days", "specialist": "ENT Specialist"},
        "medical": {"tests": ["Clinical diagnosis", "CT sinuses", "Nasal endoscopy"], "medications": ["Amoxicillin", "Nasal corticosteroids", "Decongestants", "Saline irrigation"], "precautions": ["Nasal saline rinse", "Stay hydrated", "Humidifier", "Treat allergies"]}
    },
    {
        "disease": "Tonsillitis",
        "symptoms": ["sore throat", "swollen tonsils", "difficulty swallowing", "fever", "white patches on tonsils"],
        "description": "Inflammation of the tonsils, two oval-shaped pads of tissue at the back of the throat.",
        "decision": {"urgency": "routine", "action": "Antibiotics if streptococcal; tonsillectomy if recurrent", "specialist": "ENT Specialist"},
        "medical": {"tests": ["Throat swab", "Rapid strep test", "CBC"], "medications": ["Penicillin V", "Amoxicillin", "Paracetamol", "Ibuprofen"], "precautions": ["Rest", "Stay hydrated", "Warm salt water gargle", "Avoid sharing utensils"]}
    },
    {
        "disease": "Laryngitis",
        "symptoms": ["hoarse voice", "weak voice or voice loss", "sore throat", "dry throat", "dry cough"],
        "description": "Inflammation of the larynx (voice box), usually from overuse, irritation, or infection.",
        "decision": {"urgency": "routine", "action": "Voice rest; hydration; see doctor if symptoms persist >2 weeks", "specialist": "ENT Specialist"},
        "medical": {"tests": ["Clinical diagnosis", "Laryngoscopy if persistent"], "medications": ["Voice rest", "Hydration", "Corticosteroids if severe", "Antibiotics if bacterial"], "precautions": ["Voice rest", "Stay hydrated", "Avoid whispering", "Humidifier"]}
    },
    {
        "disease": "Hearing Loss",
        "symptoms": ["muffled speech", "difficulty understanding words", "asking others to repeat", "turning up TV volume", "tinnitus"],
        "description": "Partial or total inability to hear, which can be temporary or permanent, affecting one or both ears.",
        "decision": {"urgency": "urgent", "action": "Audiologist referral; sudden hearing loss is an emergency", "specialist": "ENT Specialist / Audiologist"},
        "medical": {"tests": ["Audiometry", "Tympanometry", "MRI if sudden loss", "OAE testing"], "medications": ["Corticosteroids (sudden hearing loss)", "Hearing aids", "Cochlear implants"], "precautions": ["Hearing protection in noisy environments", "Avoid loud music", "Regular hearing checks"]}
    },
    {
        "disease": "Tinnitus",
        "symptoms": ["ringing in ears", "buzzing", "hissing", "clicking sounds", "roaring sounds"],
        "description": "The perception of noise or ringing in the ears when no external sound is present.",
        "decision": {"urgency": "routine", "action": "ENT referral; identify and treat underlying cause", "specialist": "ENT Specialist / Audiologist"},
        "medical": {"tests": ["Audiometry", "MRI brain", "Blood pressure check", "Thyroid function"], "medications": ["Sound therapy", "Cognitive behavioral therapy", "Tinnitus retraining therapy"], "precautions": ["Avoid loud noise", "Hearing protection", "Manage stress", "Limit caffeine"]}
    },


    # ══════════════════════════════════════════
    # REPRODUCTIVE / WOMEN'S HEALTH (9)
    # ══════════════════════════════════════════
    {
        "disease": "Endometriosis",
        "symptoms": ["painful periods", "pelvic pain", "pain during intercourse", "heavy periods", "infertility"],
        "description": "A disorder in which tissue similar to the uterine lining grows outside the uterus, causing pain and fertility issues.",
        "decision": {"urgency": "urgent", "action": "Gynecologist referral; pain management and hormonal therapy", "specialist": "Gynecologist"},
        "medical": {"tests": ["Pelvic ultrasound", "MRI pelvis", "Laparoscopy (definitive diagnosis)"], "medications": ["NSAIDs", "Combined oral contraceptives", "GnRH agonists", "Progestins"], "precautions": ["Pain management", "Fertility preservation discussion", "Regular gynecologist follow-up"]}
    },
    {
        "disease": "Uterine Fibroids",
        "symptoms": ["heavy menstrual bleeding", "prolonged periods", "pelvic pressure", "frequent urination", "back pain"],
        "description": "Noncancerous growths of the uterus that often appear during childbearing years.",
        "decision": {"urgency": "routine", "action": "Gynecologist referral; treatment depends on symptoms and size", "specialist": "Gynecologist"},
        "medical": {"tests": ["Pelvic ultrasound", "MRI pelvis", "Hysteroscopy"], "medications": ["GnRH agonists", "Tranexamic acid", "Ulipristal acetate", "Surgical options"], "precautions": ["Regular monitoring", "Iron supplementation if anemic", "Discuss fertility implications"]}
    },
    {
        "disease": "Ovarian Cysts",
        "symptoms": ["pelvic pain", "bloating", "fullness in abdomen", "painful intercourse", "irregular periods"],
        "description": "Fluid-filled sacs or pockets in or on the surface of an ovary, most of which are harmless.",
        "decision": {"urgency": "urgent", "action": "Gynecologist referral; emergency care if sudden severe pain (rupture/torsion)", "specialist": "Gynecologist"},
        "medical": {"tests": ["Pelvic ultrasound", "CA-125 (if malignancy suspected)", "MRI"], "medications": ["Watchful waiting", "Oral contraceptives", "Surgical removal if large/symptomatic"], "precautions": ["Regular ultrasound monitoring", "Seek immediate care for sudden severe pain"]}
    },
    {
        "disease": "Cervical Cancer",
        "symptoms": ["abnormal vaginal bleeding", "bleeding after intercourse", "watery bloody discharge", "pelvic pain", "pain during intercourse"],
        "description": "Cancer that occurs in the cells of the cervix, most often caused by human papillomavirus (HPV) infection.",
        "decision": {"urgency": "urgent", "action": "Gynecologist/oncologist referral; colposcopy and biopsy", "specialist": "Gynecologist / Oncologist"},
        "medical": {"tests": ["Pap smear", "HPV test", "Colposcopy", "Biopsy"], "medications": ["Surgery", "Radiation therapy", "Chemotherapy (cisplatin)", "Bevacizumab"], "precautions": ["HPV vaccination", "Regular Pap smears", "Safe sex practices", "Quit smoking"]}
    },
    {
        "disease": "Breast Cancer",
        "symptoms": ["breast lump", "change in breast shape", "nipple discharge", "skin dimpling", "nipple inversion"],
        "description": "Cancer that forms in the cells of the breasts, the most common cancer in women worldwide.",
        "decision": {"urgency": "urgent", "action": "Urgent oncologist referral; mammogram and biopsy", "specialist": "Oncologist"},
        "medical": {"tests": ["Mammogram", "Ultrasound", "Biopsy", "MRI breast", "Hormone receptor testing"], "medications": ["Surgery", "Tamoxifen", "Trastuzumab", "Chemotherapy"], "precautions": ["Monthly self-examination", "Annual mammogram after 40", "Maintain healthy weight", "Limit alcohol"]}
    },
    {
        "disease": "Preeclampsia",
        "symptoms": ["high blood pressure in pregnancy", "protein in urine", "severe headache", "vision changes", "upper abdominal pain"],
        "description": "A pregnancy complication characterized by high blood pressure and signs of damage to other organ systems.",
        "decision": {"urgency": "emergency", "action": "Emergency obstetric care; delivery may be required", "specialist": "Obstetrician"},
        "medical": {"tests": ["Blood pressure monitoring", "Urinalysis (protein)", "CBC", "Liver function tests", "Fetal monitoring"], "medications": ["Magnesium sulfate (seizure prevention)", "Antihypertensives", "Delivery (definitive treatment)"], "precautions": ["Regular prenatal care", "Monitor blood pressure", "Low-dose aspirin for high-risk"]}
    },
    {
        "disease": "Gestational Diabetes",
        "symptoms": ["increased thirst", "frequent urination", "fatigue", "blurred vision", "often asymptomatic"],
        "description": "Diabetes diagnosed for the first time during pregnancy, affecting how cells use sugar.",
        "decision": {"urgency": "urgent", "action": "Obstetrician and dietitian referral; blood glucose monitoring", "specialist": "Obstetrician / Endocrinologist"},
        "medical": {"tests": ["Glucose challenge test", "OGTT", "HbA1c", "Fetal monitoring"], "medications": ["Dietary management", "Insulin", "Metformin"], "precautions": ["Blood glucose monitoring", "Healthy diet", "Regular exercise", "Postpartum glucose testing"]}
    },
    {
        "disease": "Pelvic Inflammatory Disease",
        "symptoms": ["lower abdominal pain", "fever", "unusual vaginal discharge", "painful intercourse", "irregular bleeding"],
        "description": "An infection of the female reproductive organs, usually caused by sexually transmitted bacteria.",
        "decision": {"urgency": "urgent", "action": "Antibiotic treatment; hospitalization if severe; treat sexual partners", "specialist": "Gynecologist"},
        "medical": {"tests": ["Pelvic exam", "STI testing", "Ultrasound", "Laparoscopy if uncertain"], "medications": ["Ceftriaxone", "Doxycycline", "Metronidazole"], "precautions": ["Safe sex practices", "Treat sexual partners", "Complete antibiotic course", "Regular STI screening"]}
    },
    {
        "disease": "Menopause Symptoms",
        "symptoms": ["hot flashes", "night sweats", "irregular periods", "vaginal dryness", "mood changes"],
        "description": "The natural biological process marking the end of menstrual cycles, typically occurring in the late 40s or 50s.",
        "decision": {"urgency": "routine", "action": "Gynecologist consultation; hormone therapy discussion", "specialist": "Gynecologist / Endocrinologist"},
        "medical": {"tests": ["FSH levels", "Estradiol", "Thyroid function", "Bone density scan"], "medications": ["Hormone replacement therapy", "SSRIs for hot flashes", "Vaginal estrogen", "Calcium and vitamin D"], "precautions": ["Regular bone density monitoring", "Heart health monitoring", "Healthy lifestyle", "Pelvic floor exercises"]}
    },


    # ══════════════════════════════════════════
    # BLOOD / IMMUNE (9)
    # ══════════════════════════════════════════
    {
        "disease": "Anemia",
        "symptoms": ["fatigue", "weakness", "pale skin", "shortness of breath", "dizziness"],
        "description": "A condition where there aren't enough healthy red blood cells to carry adequate oxygen to the body's tissues.",
        "decision": {"urgency": "routine", "action": "Identify underlying cause; iron supplementation or other treatment", "specialist": "Hematologist"},
        "medical": {"tests": ["CBC", "Iron studies", "Vitamin B12/folate", "Peripheral blood smear"], "medications": ["Iron supplements", "Vitamin B12 injections", "Folic acid", "Erythropoietin"], "precautions": ["Iron-rich diet", "Vitamin C with iron supplements", "Treat underlying cause", "Regular monitoring"]}
    },
    {
        "disease": "Leukemia",
        "symptoms": ["fatigue", "frequent infections", "easy bruising or bleeding", "bone pain", "swollen lymph nodes"],
        "description": "Cancer of the body's blood-forming tissues, including the bone marrow and lymphatic system.",
        "decision": {"urgency": "urgent", "action": "Urgent hematologist/oncologist referral; bone marrow biopsy", "specialist": "Hematologist / Oncologist"},
        "medical": {"tests": ["CBC with differential", "Bone marrow biopsy", "Cytogenetics", "Flow cytometry"], "medications": ["Chemotherapy", "Imatinib (CML)", "Venetoclax", "Bone marrow transplant"], "precautions": ["Infection prevention", "Avoid crowds when immunocompromised", "Regular monitoring"]}
    },
    {
        "disease": "Lymphoma",
        "symptoms": ["painless swollen lymph nodes", "fatigue", "fever", "night sweats", "unexplained weight loss"],
        "description": "Cancer that begins in infection-fighting cells of the immune system, called lymphocytes.",
        "decision": {"urgency": "urgent", "action": "Oncologist referral; lymph node biopsy required", "specialist": "Oncologist / Hematologist"},
        "medical": {"tests": ["Lymph node biopsy", "CT/PET scan", "Bone marrow biopsy", "CBC"], "medications": ["CHOP chemotherapy", "Rituximab", "ABVD (Hodgkin's)", "Stem cell transplant"], "precautions": ["Infection prevention", "Regular follow-up", "Vaccination before treatment"]}
    },
    {
        "disease": "Hemophilia",
        "symptoms": ["excessive bleeding from cuts", "easy bruising", "joint bleeding", "blood in urine or stool", "prolonged bleeding after surgery"],
        "description": "A rare disorder in which blood doesn't clot normally because it lacks sufficient blood-clotting proteins.",
        "decision": {"urgency": "urgent", "action": "Hematologist referral; factor replacement therapy", "specialist": "Hematologist"},
        "medical": {"tests": ["Clotting factor assay", "PT/aPTT", "CBC", "Genetic testing"], "medications": ["Factor VIII concentrate", "Factor IX concentrate", "Emicizumab", "Desmopressin"], "precautions": ["Avoid contact sports", "Medical alert ID", "Avoid aspirin/NSAIDs", "Regular hematologist follow-up"]}
    },
    {
        "disease": "Thrombocytopenia",
        "symptoms": ["easy bruising", "prolonged bleeding", "petechiae (tiny red spots)", "blood in urine or stool", "heavy menstrual periods"],
        "description": "A condition where the blood has a lower than normal number of platelets, affecting blood clotting.",
        "decision": {"urgency": "urgent", "action": "Hematologist referral; identify and treat underlying cause", "specialist": "Hematologist"},
        "medical": {"tests": ["CBC with platelet count", "Peripheral blood smear", "Bone marrow biopsy", "Antiplatelet antibodies"], "medications": ["Corticosteroids", "IVIG", "Romiplostim", "Platelet transfusion"], "precautions": ["Avoid NSAIDs and aspirin", "Avoid contact sports", "Seek immediate care for head injury"]}
    },
    {
        "disease": "Sickle Cell Disease",
        "symptoms": ["episodes of pain (sickle cell crisis)", "anemia", "swelling of hands and feet", "frequent infections", "delayed growth"],
        "description": "An inherited red blood cell disorder where red blood cells become rigid and sickle-shaped, blocking blood flow.",
        "decision": {"urgency": "urgent", "action": "Hematologist referral; pain management; hydroxyurea therapy", "specialist": "Hematologist"},
        "medical": {"tests": ["Hemoglobin electrophoresis", "CBC", "Peripheral blood smear", "Genetic testing"], "medications": ["Hydroxyurea", "Voxelotor", "Crizanlizumab", "Pain management"], "precautions": ["Stay hydrated", "Avoid extreme temperatures", "Vaccinations", "Folic acid supplementation"]}
    },
    {
        "disease": "Allergic Rhinitis",
        "symptoms": ["sneezing", "runny nose", "nasal congestion", "itchy eyes", "postnasal drip"],
        "description": "An allergic response causing cold-like symptoms such as runny nose, itchy eyes, and sneezing.",
        "decision": {"urgency": "routine", "action": "Antihistamines; nasal corticosteroids; allergist referral for immunotherapy", "specialist": "Allergist"},
        "medical": {"tests": ["Skin prick test", "Specific IgE blood test", "Nasal smear"], "medications": ["Cetirizine", "Loratadine", "Fluticasone nasal spray", "Montelukast"], "precautions": ["Avoid allergens", "HEPA air filters", "Allergen immunotherapy", "Keep windows closed during high pollen"]}
    },
    {
        "disease": "Anaphylaxis",
        "symptoms": ["sudden severe allergic reaction", "throat swelling", "difficulty breathing", "drop in blood pressure", "rapid pulse"],
        "description": "A severe, potentially life-threatening allergic reaction that requires immediate emergency treatment.",
        "decision": {"urgency": "emergency", "action": "Inject epinephrine immediately; call emergency services; go to ER", "specialist": "Emergency Medicine / Allergist"},
        "medical": {"tests": ["Clinical diagnosis", "Serum tryptase", "Allergy testing after recovery"], "medications": ["Epinephrine (EpiPen)", "Antihistamines", "Corticosteroids", "IV fluids"], "precautions": ["Always carry EpiPen", "Wear medical alert ID", "Avoid known allergens", "Allergy action plan"]}
    },
    {
        "disease": "Autoimmune Hepatitis",
        "symptoms": ["fatigue", "jaundice", "abdominal discomfort", "joint pain", "enlarged liver"],
        "description": "A disease in which the body's immune system attacks liver cells, causing inflammation and liver damage.",
        "decision": {"urgency": "urgent", "action": "Hepatologist referral; immunosuppressive therapy", "specialist": "Hepatologist"},
        "medical": {"tests": ["ANA", "Anti-smooth muscle antibody", "Liver biopsy", "Liver function tests", "IgG levels"], "medications": ["Prednisone", "Azathioprine", "Mycophenolate mofetil"], "precautions": ["Medication adherence", "Avoid alcohol", "Regular liver function monitoring", "Hepatitis vaccination"]}
    },


    # ══════════════════════════════════════════
    # PEDIATRIC (7)
    # ══════════════════════════════════════════
    {
        "disease": "Kawasaki Disease",
        "symptoms": ["high fever >5 days", "rash", "red eyes", "red cracked lips", "swollen lymph nodes in neck"],
        "description": "A disease that causes inflammation in the walls of blood vessels throughout the body, primarily affecting children.",
        "decision": {"urgency": "emergency", "action": "Immediate hospitalization; IVIG treatment within 10 days of fever onset", "specialist": "Pediatric Cardiologist"},
        "medical": {"tests": ["CBC", "CRP/ESR", "Echocardiogram", "Urinalysis", "Liver function tests"], "medications": ["IVIG", "Aspirin", "Corticosteroids if IVIG-resistant"], "precautions": ["Echocardiogram follow-up", "Long-term cardiac monitoring", "Aspirin therapy"]}
    },
    {
        "disease": "RSV",
        "symptoms": ["runny nose", "cough", "wheezing", "difficulty breathing", "fever"],
        "description": "Respiratory Syncytial Virus is a common respiratory virus that usually causes mild cold-like symptoms but can be severe in infants.",
        "decision": {"urgency": "urgent", "action": "Supportive care; seek ER if breathing difficulty or oxygen saturation low", "specialist": "Pediatrician"},
        "medical": {"tests": ["RSV rapid antigen test", "PCR", "Chest X-ray", "Pulse oximetry"], "medications": ["Supportive care", "Oxygen therapy", "Palivizumab (prophylaxis for high-risk)", "Nebulized saline"], "precautions": ["Hand hygiene", "Avoid contact with sick individuals", "Palivizumab for premature infants"]}
    },
    {
        "disease": "Hand Foot Mouth Disease",
        "symptoms": ["fever", "sores in mouth", "rash on hands and feet", "irritability", "loss of appetite"],
        "description": "A mild, contagious viral illness common in young children, caused by coxsackievirus.",
        "decision": {"urgency": "routine", "action": "Supportive care; isolate child; seek care if unable to swallow fluids", "specialist": "Pediatrician"},
        "medical": {"tests": ["Clinical diagnosis", "PCR if uncertain"], "medications": ["Paracetamol for fever", "Oral analgesics", "Adequate hydration"], "precautions": ["Hand hygiene", "Isolate from school/daycare", "Avoid sharing utensils"]}
    },
    {
        "disease": "Roseola",
        "symptoms": ["sudden high fever", "rash appearing as fever breaks", "irritability", "mild diarrhea", "swollen lymph nodes"],
        "description": "A common viral illness in young children, characterized by several days of high fever followed by a rash.",
        "decision": {"urgency": "routine", "action": "Supportive care; fever management; seek care if febrile seizure occurs", "specialist": "Pediatrician"},
        "medical": {"tests": ["Clinical diagnosis", "CBC if uncertain"], "medications": ["Paracetamol", "Ibuprofen for fever", "Adequate hydration"], "precautions": ["Fever management to prevent febrile seizures", "Adequate hydration"]}
    },
    {
        "disease": "Scarlet Fever",
        "symptoms": ["red rash with sandpaper texture", "strawberry tongue", "high fever", "sore throat", "flushed face"],
        "description": "A bacterial illness that develops in some people who have strep throat, caused by group A Streptococcus.",
        "decision": {"urgency": "urgent", "action": "Antibiotic treatment; isolate child; complete full course", "specialist": "Pediatrician"},
        "medical": {"tests": ["Throat swab", "Rapid strep test", "CBC"], "medications": ["Penicillin V", "Amoxicillin", "Azithromycin (if allergic)"], "precautions": ["Complete antibiotic course", "Isolate for 24 hours after starting antibiotics", "Wash hands frequently"]}
    },
    {
        "disease": "Intussusception",
        "symptoms": ["sudden severe abdominal pain in episodes", "drawing knees to chest", "vomiting", "bloody mucus stool (currant jelly stool)", "lethargy"],
        "description": "A serious condition in which part of the intestine slides into an adjacent part, causing obstruction.",
        "decision": {"urgency": "emergency", "action": "Emergency hospitalization; air or contrast enema reduction or surgery", "specialist": "Pediatric Surgeon"},
        "medical": {"tests": ["Abdominal ultrasound", "X-ray abdomen", "CT scan"], "medications": ["Air enema reduction", "Surgical reduction if enema fails", "IV fluids"], "precautions": ["Seek immediate care for episodic severe abdominal pain in infants"]}
    },
    {
        "disease": "Gastroenteritis",
        "symptoms": ["diarrhea", "vomiting", "stomach cramps", "nausea", "low-grade fever"],
        "description": "Inflammation of the stomach and intestines, typically caused by viral or bacterial infection.",
        "decision": {"urgency": "routine", "action": "Oral rehydration; seek care if signs of dehydration or symptoms >3 days", "specialist": "General Practitioner / Pediatrician"},
        "medical": {"tests": ["Stool culture", "Rotavirus antigen test", "Electrolytes if severe"], "medications": ["Oral rehydration salts", "Zinc (children)", "Ondansetron for vomiting", "Probiotics"], "precautions": ["Hand hygiene", "Safe food handling", "Rotavirus vaccine for infants", "Stay hydrated"]}
    },

]  # END OF HARDCODED_DISEASES


# ─────────────────────────────────────────────
# SYNONYMS DATASET (50+ symptom synonyms incl. Hindi)
# ─────────────────────────────────────────────
HARDCODED_SYNONYMS = {
    # English synonyms
    "fever": ["high temperature", "pyrexia", "febrile", "elevated temperature", "hyperthermia"],
    "headache": ["head pain", "cephalalgia", "head ache", "cranial pain", "migraine"],
    "cough": ["coughing", "tussis", "hacking cough", "dry cough", "wet cough", "productive cough"],
    "shortness of breath": ["dyspnea", "breathlessness", "difficulty breathing", "labored breathing", "air hunger", "SOB"],
    "chest pain": ["chest tightness", "chest pressure", "thoracic pain", "angina", "chest discomfort"],
    "fatigue": ["tiredness", "exhaustion", "lethargy", "weakness", "malaise", "lack of energy"],
    "nausea": ["feeling sick", "queasiness", "stomach upset", "urge to vomit"],
    "vomiting": ["throwing up", "emesis", "puking", "retching", "being sick"],
    "diarrhea": ["loose stools", "watery stools", "loose motions", "frequent stools", "diarrhoea"],
    "constipation": ["difficulty passing stool", "hard stools", "infrequent bowel movements", "straining"],
    "abdominal pain": ["stomach pain", "belly pain", "tummy ache", "stomach ache", "abdominal cramps", "gut pain"],
    "back pain": ["backache", "lumbar pain", "spinal pain", "lower back pain", "upper back pain"],
    "joint pain": ["arthralgia", "joint ache", "joint stiffness", "articular pain"],
    "muscle pain": ["myalgia", "muscle ache", "muscle soreness", "body ache", "muscular pain"],
    "dizziness": ["lightheadedness", "vertigo", "giddiness", "unsteadiness", "spinning sensation"],
    "swelling": ["edema", "oedema", "puffiness", "bloating", "inflammation"],
    "rash": ["skin rash", "eruption", "hives", "urticaria", "skin lesion", "dermatitis"],
    "itching": ["pruritus", "itchiness", "scratching", "skin irritation"],
    "sore throat": ["throat pain", "pharyngitis", "throat irritation", "painful swallowing"],
    "runny nose": ["rhinorrhea", "nasal discharge", "nasal drip", "stuffy nose"],
    "loss of appetite": ["anorexia", "poor appetite", "not feeling hungry", "reduced appetite"],
    "weight loss": ["unexplained weight loss", "losing weight", "weight reduction"],
    "night sweats": ["nocturnal sweating", "sweating at night", "excessive sweating during sleep"],
    "palpitations": ["heart pounding", "racing heart", "irregular heartbeat", "heart fluttering"],
    "blurred vision": ["vision problems", "visual disturbance", "cloudy vision", "poor eyesight"],
    "numbness": ["tingling", "pins and needles", "paresthesia", "loss of sensation"],
    "confusion": ["disorientation", "mental confusion", "altered consciousness", "delirium"],
    "seizures": ["convulsions", "fits", "epileptic attack", "spasms"],
    "jaundice": ["yellowing of skin", "yellow eyes", "icterus", "yellow skin"],
    "blood in urine": ["hematuria", "red urine", "pink urine", "bloody urine"],
    "frequent urination": ["polyuria", "urinary frequency", "passing urine often"],
    "painful urination": ["dysuria", "burning urination", "pain when urinating"],
    "hair loss": ["alopecia", "baldness", "thinning hair", "hair fall"],
    "memory loss": ["amnesia", "forgetfulness", "memory problems", "cognitive decline"],

    # Hindi symptom synonyms
    "bukhar": ["fever", "high temperature", "pyrexia", "बुखार"],
    "sir dard": ["headache", "head pain", "सिर दर्द"],
    "khansi": ["cough", "coughing", "खांसी"],
    "sans lena mushkil": ["shortness of breath", "breathlessness", "सांस लेना मुश्किल"],
    "seene mein dard": ["chest pain", "chest tightness", "सीने में दर्द"],
    "thakan": ["fatigue", "tiredness", "weakness", "थकान"],
    "ulti": ["vomiting", "nausea", "उल्टी"],
    "dast": ["diarrhea", "loose motions", "दस्त"],
    "pet dard": ["abdominal pain", "stomach pain", "पेट दर्द"],
    "kamar dard": ["back pain", "backache", "कमर दर्द"],
    "jodo mein dard": ["joint pain", "arthralgia", "जोड़ों में दर्द"],
    "chakkar": ["dizziness", "vertigo", "giddiness", "चक्कर"],
    "khujli": ["itching", "pruritus", "खुजली"],
    "gala dard": ["sore throat", "throat pain", "गला दर्द"],
    "naak behna": ["runny nose", "rhinorrhea", "नाक बहना"],
    "bhook na lagna": ["loss of appetite", "anorexia", "भूख न लगना"],
    "wajan kam hona": ["weight loss", "वजन कम होना"],
    "raat ko pasina": ["night sweats", "nocturnal sweating", "रात को पसीना"],
    "dil ki dhadkan": ["palpitations", "heart pounding", "दिल की धड़कन"],
    "aankhon mein dhundlapan": ["blurred vision", "visual disturbance", "आंखों में धुंधलापन"],
    "sunn hona": ["numbness", "tingling", "सुन्न होना"],
    "pagalpan": ["confusion", "disorientation", "पागलपन"],
    "peeli skin": ["jaundice", "yellowing", "पीली स्किन"],
    "peshab mein jalan": ["painful urination", "dysuria", "पेशाब में जलन"],
    "baal jhadna": ["hair loss", "alopecia", "बाल झड़ना"],
    "yaaddasht ki kami": ["memory loss", "forgetfulness", "याददाश्त की कमी"],
    "khoon aana": ["bleeding", "blood", "खून आना"],
    "sujan": ["swelling", "edema", "सूजन"],
    "daane": ["rash", "skin rash", "दाने"],
    "neend na aana": ["insomnia", "sleeplessness", "नींद न आना"],
    "baar baar peshab": ["frequent urination", "polyuria", "बार बार पेशाब"],
}


# ─────────────────────────────────────────────
# WIKIPEDIA DESCRIPTION ENRICHMENT
# ─────────────────────────────────────────────
def enrich_with_wikipedia(diseases: list) -> list:
    """Try to replace built-in descriptions with Wikipedia summaries."""
    print("\n[Wikipedia] Attempting to enrich descriptions from Wikipedia REST API...")
    enriched = 0
    failed  = 0
    for i, disease in enumerate(diseases):
        name = disease["disease"]
        print(f"  [{i+1}/{len(diseases)}] Fetching: {name} ...", end=" ", flush=True)
        summary = fetch_wiki_summary(name)
        if summary and len(summary) > 30:
            disease["description"] = summary
            enriched += 1
            print("OK")
        else:
            failed += 1
            print("fallback")
        time.sleep(0.15)   # be polite to the API
    print(f"\n[Wikipedia] Enriched: {enriched} | Used fallback: {failed}")
    return diseases


# ─────────────────────────────────────────────
# MAIN BUILD FUNCTION
# ─────────────────────────────────────────────
def build_dataset(use_network: bool = True) -> None:
    print("=" * 60)
    print("  CURA Dataset Builder")
    print("=" * 60)

    diseases = [d.copy() for d in HARDCODED_DISEASES]
    print(f"\n[Dataset] Loaded {len(diseases)} diseases from hardcoded dataset.")

    # ── Try Wikipedia enrichment ──────────────────────────────
    if use_network:
        try:
            # Quick connectivity check
            requests.get("https://en.wikipedia.org", timeout=5)
            diseases = enrich_with_wikipedia(diseases)
        except Exception as e:
            print(f"\n[Network] No internet connection ({e}). Using built-in descriptions.")
    else:
        print("[Network] Skipping network enrichment (use_network=False).")

    # ── Save diseases.json ────────────────────────────────────
    print(f"\n[Save] Writing {len(diseases)} diseases to: {DISEASES_PATH}")
    with open(DISEASES_PATH, "w", encoding="utf-8") as f:
        json.dump(diseases, f, indent=2, ensure_ascii=False)
    print(f"[Save] diseases.json saved ({os.path.getsize(DISEASES_PATH):,} bytes)")

    # ── Save synonyms.json ────────────────────────────────────
    print(f"\n[Save] Writing synonyms to: {SYNONYMS_PATH}")
    with open(SYNONYMS_PATH, "w", encoding="utf-8") as f:
        json.dump(HARDCODED_SYNONYMS, f, indent=2, ensure_ascii=False)
    print(f"[Save] synonyms.json saved ({os.path.getsize(SYNONYMS_PATH):,} bytes)")

    # ── Summary ───────────────────────────────────────────────
    categories = {
        "Respiratory":       [d for d in diseases if d["disease"] in [
            "Asthma","Pneumonia","Bronchitis","COPD","Tuberculosis","Pleurisy",
            "Pulmonary Embolism","Lung Cancer","Croup","Whooping Cough","Bronchiectasis","Sarcoidosis"]],
        "Cardiovascular":    [d for d in diseases if d["disease"] in [
            "Heart Attack","Heart Failure","Angina","Arrhythmia","Hypertension","Stroke",
            "Deep Vein Thrombosis","Pericarditis","Endocarditis","Aortic Aneurysm",
            "Peripheral Artery Disease","Atrial Fibrillation"]],
        "Gastrointestinal":  [d for d in diseases if d["disease"] in [
            "GERD","Peptic Ulcer","Appendicitis","Crohn's Disease","Ulcerative Colitis",
            "Irritable Bowel Syndrome","Celiac Disease","Pancreatitis","Liver Cirrhosis",
            "Hepatitis B","Hepatitis C","Gallstones","Diverticulitis","Colorectal Cancer","Food Poisoning"]],
        "Neurological":      [d for d in diseases if d["disease"] in [
            "Migraine","Epilepsy","Parkinson's Disease","Alzheimer's Disease","Multiple Sclerosis",
            "Meningitis","Encephalitis","Bell's Palsy","Trigeminal Neuralgia",
            "Guillain-Barre Syndrome","Transient Ischemic Attack","Vertigo"]],
        "Endocrine/Metabolic":[d for d in diseases if d["disease"] in [
            "Type 1 Diabetes","Type 2 Diabetes","Hypothyroidism","Hyperthyroidism",
            "Cushing's Syndrome","Addison's Disease","Polycystic Ovary Syndrome",
            "Gout","Obesity","Metabolic Syndrome"]],
        "Musculoskeletal":   [d for d in diseases if d["disease"] in [
            "Rheumatoid Arthritis","Osteoarthritis","Osteoporosis","Fibromyalgia","Lupus",
            "Ankylosing Spondylitis","Carpal Tunnel Syndrome","Tendinitis","Bursitis",
            "Scoliosis","Herniated Disc"]],
        "Infectious":        [d for d in diseases if d["disease"] in [
            "COVID-19","Influenza","Common Cold","Dengue Fever","Malaria","Typhoid","Cholera",
            "HIV/AIDS","Lyme Disease","Chickenpox","Measles","Rabies","Tetanus","Mumps",
            "Rubella","Hepatitis A"]],
        "Mental Health":     [d for d in diseases if d["disease"] in [
            "Depression","Anxiety Disorder","Bipolar Disorder","Schizophrenia","PTSD","OCD",
            "Panic Disorder","ADHD","Autism Spectrum Disorder","Eating Disorders",
            "Insomnia","Substance Use Disorder"]],
        "Skin":              [d for d in diseases if d["disease"] in [
            "Eczema","Psoriasis","Acne","Rosacea","Urticaria","Cellulitis","Shingles",
            "Ringworm","Scabies","Melanoma","Basal Cell Carcinoma","Vitiligo","Alopecia"]],
        "Urological/Renal":  [d for d in diseases if d["disease"] in [
            "Urinary Tract Infection","Kidney Stones","Chronic Kidney Disease",
            "Acute Kidney Injury","Prostate Enlargement","Bladder Cancer",
            "Glomerulonephritis","Polycystic Kidney Disease"]],
        "Eye/ENT":           [d for d in diseases if d["disease"] in [
            "Conjunctivitis","Glaucoma","Cataracts","Macular Degeneration","Otitis Media",
            "Sinusitis","Tonsillitis","Laryngitis","Hearing Loss","Tinnitus"]],
        "Reproductive":      [d for d in diseases if d["disease"] in [
            "Endometriosis","Uterine Fibroids","Ovarian Cysts","Cervical Cancer",
            "Breast Cancer","Preeclampsia","Gestational Diabetes",
            "Pelvic Inflammatory Disease","Menopause Symptoms"]],
        "Blood/Immune":      [d for d in diseases if d["disease"] in [
            "Anemia","Leukemia","Lymphoma","Hemophilia","Thrombocytopenia",
            "Sickle Cell Disease","Allergic Rhinitis","Anaphylaxis","Autoimmune Hepatitis"]],
        "Pediatric":         [d for d in diseases if d["disease"] in [
            "Kawasaki Disease","RSV","Hand Foot Mouth Disease","Roseola",
            "Scarlet Fever","Intussusception","Gastroenteritis"]],
    }

    print("\n" + "=" * 60)
    print("  BUILD SUMMARY")
    print("=" * 60)
    print(f"  Total diseases   : {len(diseases)}")
    print(f"  Total synonyms   : {len(HARDCODED_SYNONYMS)} symptom entries")
    print(f"\n  Category breakdown:")
    for cat, items in categories.items():
        print(f"    {cat:<25} {len(items):>3} diseases")
    print("=" * 60)
    print("\n  Files saved:")
    print(f"    {DISEASES_PATH}")
    print(f"    {SYNONYMS_PATH}")
    print("\n  Dataset build complete!")


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    import sys
    # Pass --no-network to skip Wikipedia enrichment
    use_net = "--no-network" not in sys.argv
    build_dataset(use_network=use_net)
