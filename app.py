import os
import pandas as pd
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import sqlite3


# Phase 1 --

# Raw string ensure to check the windows path
path = r"D:\archive\plantvillage dataset\color"

# os.list to check what is inside the folder
sub_folders = os.listdir(path)

print("Folder found Successfully!!")

print("Folder's Name: ", sub_folders[:])

all_data_records = []
for folder_name in sub_folders:
    # full path of sub folders
    full_folder_path = os.path.join(path, folder_name)
    
    # os.path.isdir() to check is a folder?
    if os.path.isdir(full_folder_path):
        # folder's photo into list
        all_photos = os.listdir(full_folder_path)

        for  photo_name in all_photos:
            # single pfoto address
            single_photo_path = os.path.join(full_folder_path, photo_name)

            # separate name of crop and diseases from the folder name
            parts = folder_name.split("___")
            crop_name = parts[0]
            disease_name = parts[1] if len(parts) > 1 else "Healthy"

            # data ko dictionary me daal kar list me jodna
            all_data_records.append({
                "image_location": single_photo_path,
                "crop": crop_name,
                "disease": disease_name
            })

# now, convert list into clean table (dataFrame)
df = pd.DataFrame(all_data_records)

print("\n  Table created successfully!!")
print(f"How many photos are there in  folders: {len(df)}")
#print("Total length:", len(df))
print("\nFirst Three Rows of table:", df.head(3))

## Now Testing on  first Photo 
## NUmpy Matrix Processing---

try:
    # first dataframe row--
    test_row = df.iloc[0]
    sample_path = test_row['image_location']

    # with the  PIL  open image and use standard size--
    img_obj = Image.open(sample_path).resize((224,224))

    # image into numpy matrix (Computer format conversion) 
    img_matrix = np.array(img_obj)

    # Normalization (Divide by 255.0 to scale value between 0.0 and 1.0)
    normalized_matrix = img_matrix / 255.0

    print("Matrix Conversion---")
    #print("Image Path: ", sample_path)
    print("Matrix Dimension Structure (Shape): ", normalized_matrix.shape) 
    print("Data element type: ", normalized_matrix.dtype)

except Exception as e:
    print("Error in Processing: ", e)           
           
##  plot image---

try:
    plt.imshow(normalized_matrix)
    plt.title(f"Crop:  {test_row['crop']} | Disease: {test_row['disease']}")
    plt.axis('off')  # to remove graph lines/ X-Y numbers from graph

    plt.show()

except Exception as e:
    print("Error While Plotting: ". e)    


## Phase 2--

# create Databse file and connect it.

conn = sqlite3.connect("Krishi_vision.db")

# create cursor, (cursor like a mouse) which helps to work database ( databse ki queries chalta )

cursor = conn.cursor()

print("'krishi_vision.db' file created in the folder.")

# create Table Framework

cursor.execute("""
     CREATE TABLE IF NOT EXISTS CropRemedies(
     disease_id INTEGER PRIMARY KEY,
     disease_name TEXT,
     crop_name TEXT,
     remedy_hinglish TEXT,
     remedy_pure_hindi TEXT,
     remedy_english TEXT
     )
""") 

print(" SQL Table 'CropRemedies' created successfully!!")

unique_folders = df['disease'].unique()

print("Total length of uniqiue elements: ", len(unique_folders))

for folder in unique_folders:
    # crop disease autodetect
    crop = df[df['disease'] == folder]['crop'].iloc[0]

    # Automatic generic remedy text setup-- 
   
     # --- Healthy then ---
    if "healthy" in folder.lower():
        pure_hindi = f"आपकी {crop} की फसल पूरी तरह से स्वस्थ है! किसी भी रासायनिक कवकनाशी की आवश्यकता नहीं है। नियमित जैविक पोषण जारी रखें।"
        hinglish = f"Aapki {crop} ki fasal poori tarah swasth hai! Kisi chemical dawai ki zaroorat nahi hai. Regular organic poshan jari rakhein."
        english = f"{crop} crop status is completely healthy. No chemical intervention required. Maintain organic nutrition."
        
    # --- APPLE CATEGORY FUNGAL PATHOGENS (3 BLOCKS) ---
    elif "apple_scab" in folder.lower():
        pure_hindi = "सेब के पपड़ी रोग (स्कैब) नियंत्रण हेतु कवकनाशी डॉडिन (Dodine 65% WP) 1 ग्राम या कैप्टान (Captan) 2 ग्राम प्रति配置 लीटर पानी में मिलाकर छिड़काव करें।"
        hinglish = "Seb ke scab rog ke liye Dodine (1g) ya Captan (2g) per liter pani me milakar spray kijiye."
        english = "Apply Dodine (1g/L) or Captan (2g/L) fungicide at pink bud stage to control Apple Scab outbreak."

    elif "black_rot" in folder.lower():
        pure_hindi = "काली सड़न (Black Rot) के प्रसार को रोकने के लिए संक्रमित टहनियों को काटकर नष्ट करें तथा बोर्डो मिश्रण (1%) या कॉपर ऑक्सीक्लोराइड का छिड़काव करें।"
        hinglish = "Kaali sadan (Black Rot) ko rokne ke liye infected tahniyo ko kaat kar jalayein aur Bordeaux mixture (1%) ka spray karein."
        english = "Prune infected twigs and apply 1% Bordeaux mixture to prevent black rot spread structures."

    elif "cedar_apple_rust" in folder.lower():
        pure_hindi = "सेडर जंग रोग निवारण हेतु माइक्लोबुटानिल (Myclobutanil) 0.5 ग्राम प्रति लीटर पानी में मिलाकर कवकनाशी स्प्रे शेड्यूल लागू करें।"
        hinglish = "Cedar apple rust ke liye Myclobutanil (0.5g/L) fungicide ka immediate spray schedule lagayein."
        english = "Use Myclobutanil (0.5g/L) to prevent fungal cedar apple rust propagation limits."

    # --- CORN/MAIZE PATHOGENS (3 BLOCKS) ---
    elif "cercospora" in folder.lower() or "gray_leaf_spot" in folder.lower():
        pure_hindi = "मक्के के ग्रे लीफ स्पॉट (सर्कॉस्पोरा) नियंत्रण हेतु पायराक्लोस्ट्रोबिन (Pyraclostrobin 20% WG) 1 ग्राम प्रति लीटर की दर से छिड़कें।"
        hinglish = "Corn ke gray leaf spot ke liye Pyraclostrobin (1g/L) fungicide ka timely spray karein."
        english = "Apply Pyraclostrobin (1g/L) to manage Cercospora gray leaf spot infections lines."

    elif "common_rust" in folder.lower():
        pure_hindi = "सामान्य जंग (Rust) रोग के निवारण के लिए मैन्कोजेब (Mancozeb) 2.5 ग्राम या टेबुकोनाज़ोल 1 मिली प्रति लीटर पानी में मिलाकर स्प्रे करें।"
        hinglish = "Common rust ke liye Mancozeb (2.5g) ya Tebuconazole (1ml) per liter pani me milakar spray karein."
        english = "Spray Tebuconazole (1ml/L) or Mancozeb (2.5g/L) to treat common rust fungal pustules blocks."

    elif "northern_leaf_blight" in folder.lower():
        pure_hindi = "उत्तरी पत्ती झुलसा रोग प्रबंधन हेतु प्रोपिकोनाज़ोल (Propiconazole 25% EC) 1 मिली प्रति लीटर पानी में मिलाकर त्वरित छिड़काव करें।"
        hinglish = "Northern leaf blight ke liye Propiconazole (1ml/L) ka paani me mila kar immediate spray karein."
        english = "Deploy Propiconazole (1ml/L) immediately to stop destructive Northern leaf blight field rot."

    # --- GRAPE viticulture PATHOGENS (3 BLOCKS) ---
    elif "grape___black_rot" in folder.lower():
        pure_hindi = "अंगूर की काली सड़न संक्रमण नियंत्रण के लिए मैन्कोजेब (2 ग्राम) या कैप्टान (2.5 ग्राम) प्रति लीटर पानी में मिलाकर स्प्रे करें।"
        hinglish = "Angoor ke black rot ke liye Mancozeb (2g/L) ya Captan (2.5g/L) systemic spray karein."
        english = "Apply Mancozeb (2g/L) or Captan (2.5g/L) to clear fungal grape black rot lesions parameters."

    elif "esca" in folder.lower() or "measles" in folder.lower():
        pure_hindi = "एस्का (ब्लैक मीजल्स) रोग प्रबंधन हेतु संक्रमित सूखी छाल को खुरचकर साफ करें और कटे घावों पर कॉपर ऑक्सीक्लोराइड पेस्ट लगाएं।"
        hinglish = "Esca rog ke liye sankramit sukhi chhaal saaf karein aur cuts par copper fungicidal paste lagayein."
        english = "Manage Esca (Black Measles) by scraping infected wood trunk lines and applying protective copper shields."

    elif "leaf_blight" in folder.lower() and "grape" in folder.lower():
        pure_hindi = "इसारियोप्सिस पत्ती धब्बा (झुलसा) रोग नियंत्रण हेतु कार्बेन्डाजिम (Carbendazim) 1 ग्राम प्रति लीटर पानी की दर से छिड़काव करें।"
        hinglish = "Leaf blight ke liye Carbendazim (1g/L) fungicide component ka structural spray karein."
        english = "Use Carbendazim (1g/L) to suppress Isariopsis leaf spot fungal configuration metrics."

    # --- POTATO ROOT SYSTEM PATHOGENS (2 BLOCKS) ---
    elif "potato___early_blight" in folder.lower():
        pure_hindi = "आलू के अगेती झुलसा (Early Blight) रोग नियंत्रण हेतु क्लोरोथैलोनिल (Chlorothalonil) 2 ग्राम प्रति लीटर पानी में मिलाकर स्प्रे करें।"
        hinglish = "Aloo ke early blight ke liye Chlorothalonil (2g/L) moisture matrix matching spray karein."
        english = "Apply Chlorothalonil (2g/L) at the initial onset of early blight concentric spots."

    elif "potato___late_blight" in folder.lower():
        pure_hindi = "आलू के पछेती झुलसा (Late Blight) रोग के लिए रिडोमिल गोल्ड (Ridomil Gold) 2 ग्राम प्रति लीटर का तुरंत खेतों में छिड़काव करें।"
        hinglish = "Aloo ke late blight ke liye Ridomil Gold (2g/L) fungicidal node validation spray karein."
        english = "Deploy Ridomil Gold (2g/L) instantly to suppress catastrophic potato late blight vectors execution."

    # --- TOMATO SPECIALTY DISORDERS (9 BLOCKS) ---
    elif "bacterial_spot" in folder.lower() and "tomato" in folder.lower():
        pure_hindi = "टमाटर के जीवाणु धब्बा रोग हेतु स्ट्रेप्टोसाइक्लिन (1 ग्राम/10 लीटर) + कॉपर ऑक्सीक्लोराइड (30 ग्राम) मिलाकर 15 दिन के अंतराल पर छिड़कें।"
        hinglish = "Tomato bacterial spot ke liye Streptocycline aur Copper Oxychloride control logic mix karke spray karein."
        english = "Apply Streptocycline (1g/10L) combined with Copper Oxychloride (30g) for dynamic bacterial management."

    elif "early_blight" in folder.lower() and "tomato" in folder.lower():
        pure_hindi = "टमाटर के अगेती झुलसा रोग के लक्षण दिखते ही कवकनाशी टेबुकोनाज़ोल (Tebuconazole) 1 मिली प्रति लीटर की दर से स्प्रे करें।"
        hinglish = "Tomato early blight ke liye systematic fungicide Tebuconazole (1ml/L) ka spray deployment karein."
        english = "Use Tebuconazole (1ml/L) to eliminate tomato early blight circular pathogen networks."

    elif "late_blight" in folder.lower() and "tomato" in folder.lower():
        pure_hindi = "टमाटर पछेती झुलसा के गंभीर संक्रमण को रोकने के लिए एज़ोक्सीस्ट्रोबिन (Azoxystrobin) 1 मिली प्रति लीटर पानी में मिलाकर स्प्रे करें।"
        hinglish = "Late blight critical management ke liye Azoxystrobin (1ml/L) parameters formulation spray karein."
        english = "Spray Azoxystrobin (1ml/L) immediately to stall late blight structural plant cell damage propagation."

    elif "leaf_mold" in folder.lower():
        pure_hindi = "पत्ती मोल्ड रोग प्रबंधन हेतु डिफ़ेनोकोनाज़ोल (Difenoconazole) 1 मिली प्रति लीटर पानी में मिलाकर सुरक्षात्मक स्प्रे करें।"
        hinglish = "Leaf mold control checks ke liye Difenoconazole (1ml/L) compound layout spray karein."
        english = "Control leaf mold using structured Difenoconazole (1ml/L) application metrics."

    elif "septoria_leaf_spot" in folder.lower():
        pure_hindi = "सेप्टोरिया पत्ती धब्बा रोग नियंत्रण हेतु कैप्टान या मैन्कोजेब 2.5 ग्राम प्रति लीटर की दर से वानस्पतिक छिड़काव करें।"
        hinglish = "Septoria leaf spot structural spreading ke liye Mancozeb (2.5g/L) ka foliage spray karein."
        english = "Use Mancozeb (2.5g/L) to suppress septoria fungal spot structural extensions layers." 

    elif "spider_mites" in folder.lower():
        pure_hindi = "मकड़ी कीट (Spider Mites) नियंत्रण हेतु एबामेक्टिन (Abamectin) 0.5 मिली या प्रोपरगाइट (Propargite) 2 मिली प्रति लीटर स्प्रे करें।"
        hinglish = "Spider mites clusters clear karne ke liye Abamectin (0.5ml/L) ya Propargite (2ml/L) spray karein."
        english = "Deploy Abamectin (0.5ml/L) or Propargite (2ml/L) miticides to clear active red spider mite webs."  

    elif "mosaic_virus" in folder.lower():
        pure_hindi = "मोज़ेक वायरस का सीधा रासायनिक इलाज नहीं है। वाहक एफिड्स और सफ़ेद मक्खी को रोकने के लिए इमिडाक्लोप्रिड (0.5 मिली/लीटर) स्प्रे करें।"
        hinglish = "Mosaic virus ka chemical cure nahi hai. Vector sucking pests ko rokne ke liye Imidacloprid (0.5ml/L) spray karein."
        english = "No chemical cure for mosaic virus vectors. Control sucking insects using Imidacloprid (0.5ml/L) systems."  

    elif "yellow_leaf_curl" in folder.lower():
        pure_hindi = "लीफ कर्ल वायरस (सफेद मक्खी जनित) नियंत्रण हेतु थायमेथोक्सम (Thiamethoxam) 0.5 ग्राम प्रति लीटर छिड़कें और ग्रसित पौधा उखाड़कर नष्ट करें।"
        hinglish = "Yellow leaf curl whitefly control ke liye Thiamethoxam (0.5g/L) spray karein aur infected nodes ukhad dein."
        english = "Manage yellow leaf curl by spraying Thiamethoxam (0.5g/L) against active whiteflies populations profiles."      

    elif "target_spot" in folder.lower():
        pure_hindi = "टारगेट SPOT रोग प्रबंधन सुरक्षा हेतु कवकनाशी क्लोरोथैलोनिल 2 ग्राम प्रति लीटर पानी में मिलाकर पूरे पौधों पर छिड़कें।"
        hinglish = "Target spot infection control ke liye Chlorothalonil (2g/L) moisture matrix framework spray karein."
        english = "Apply Chlorothalonil (2g/L) targeting layout leaf target spot lesions distributions fields."    

    # --- POWDERY MILDEW EXTENSIONS (CHERRY/SQUASH - 2 BLOCKS) ---
    elif "powdery_mildew" in folder.lower():
        pure_hindi = f"{crop} के चूर्णिल आसिता (Powdery Mildew) रोग हेतु घुलनशील गंधक (Wettable Sulphur) 2 ग्राम या हेक्साकोनाज़ोल 1 मिली प्रति लीटर छिड़कें।"
        hinglish = f"{crop} powdery mildew white powder layer ke liye Wettable Sulphur (2g/L) ya Hexaconazole (1ml/L) spray karein."
        english = f"Deploy Wettable Sulphur (2g/L) or Hexaconazole (1ml/L) to treat protective systemic {crop} mildew zones."

    # --- BACTERIAL SPOTS & LEAF SCORCH CONFIGURATIONS (PEACH/PEPPER/STRAWBERRY - 3 BLOCKS) ---
    elif "bacterial_spot" in folder.lower() and ("peach" in folder.lower() or "pepper" in folder.lower()):
        pure_hindi = f"{crop} के जीवाणु धब्बा रोग नियंत्रण हेतु स्ट्रेप्टोसाइक्लिन (1 ग्राम) + कॉपर ऑक्सीक्लोराइड (30 ग्राम) प्रति 10 लीटर पानी में मिलाकर स्प्रे करें।"
        hinglish = f"{crop} bacterial spot checking parameters ke liye Streptocycline + Copper Oxychloride composite mixture spray karein."
        english = f"Spray Streptocycline mixed with Copper Oxychloride for systemic localized {crop} bacterial spot mitigations."  

    elif "leaf_scorch" in folder.lower():
        pure_hindi = "स्ट्रॉबेरी पत्ती झुलसा रोग (Leaf Scorch) नियंत्रण हेतु प्रोपिनेब (Propineb 70% WP) 2 ग्राम प्रति लीटर की दर से स्प्रे करें।"
        hinglish = "Strawberry leaf scorch spots protection ke liye Propineb (2g/L) protective component spray karein."
        english = "Use Propineb (2g/L) to eliminate structural strawberry leaf scorch spot propagation boundaries."      

    # --- CITRUS COMPLEX DISORDERS (ORANGE - 1 BLOCK) ---
    elif "haunglongbing" in folder.lower() or "greening" in folder.lower():
        pure_hindi = "सिट्रस ग्रीनिंग (HLB) लाइलाज है। इसके प्रसारक सिल्ला कीट को नियंत्रित करने के लिए डाइमेथोएट (Dimethoate 30% EC) 2 मिली प्रति लीटर का स्प्रे करें।"
        hinglish = "Citrus greening vector insect ko damage karne ke liye Dimethoate (2ml/L) insecticide ka spray system run karein."
        english = "No direct chemical remediation for greening virus. Manage psyllid vectors via Dimethoate (2ml/L) applications."    

    # --- ABSOLUTE COOLDOWN FALLBACK LAYER FOR NEW SYSTEM INTEGRATION ENTRIES ---
    else:
        pure_hindi = f"{folder} के लक्षण पाए गए हैं। तुरंत रोकथाम हेतु नीम तेल (5 मिली/लीटर) का जैविक कवकनाशी मिश्रण बनाकर पूरे खेत में स्प्रे करें।"
        hinglish = f"{folder} ke initial features mile hain. Safety context ke liye organic Neem Oil (5ml/L) integration block spray karein."
        english = f"Symptoms matching atypical configuration {folder} captured. Deploy protective structural organic neem oil shields."    
    

    # data insert from SQL query --
    cursor.execute("""
        INSERT OR IGNORE INTO CropRemedies (disease_name, crop_name, remedy_pure_hindi, remedy_hinglish, remedy_english)
        VALUEs (?, ?, ?, ?, ?)
    """, (folder, crop, pure_hindi, hinglish, english))
    
# Save database into disk--
conn.commit()
print("All Data automatically save in SQL file!!")

# Print verification in terminal ---

cursor.execute("SELECT disease_id, disease_name, remedy_hinglish, remedy_pure_hindi, remedy_english FROM Cropremedies LIMIT 2 ")
verificed_rows = cursor.fetchall()

for r in verificed_rows:
    print(f"Database ID: , {r[0]} | folder Profile: {r[1]}")
    print(f"-- Hinglish: {r[2]}")
    print(f"-- English : {r[4]}")
    print(f"--Pure Hindi: {r[3]}\n")

conn.close()
print("Database connected and closed!!")    


# 1. total images of every crops--
crop_counts = df['crop'].value_counts()

# 2. Bar chart plot--
plt.figure(figsize=(10, 5))
crop_counts.plot(kind='bar', color='teal', edgecolor='black')
plt.title('Total Images per Crop Category', fontsize=14)
plt.xlabel('Crop Name', fontsize=12)
plt.ylabel('Number of Images', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('crop_distribution.png') 
plt.show()

# 1. Healthy aur Diseased labels alag karna
df['status'] = df['disease'].apply(lambda x: 'Healthy' if 'healthy' in x.lower() else 'Diseased')
status_counts = df['status'].value_counts()

# 2. Pie chart plot karna
plt.figure(figsize=(6, 6))
plt.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%', colors=['#ff9999','#66b3ff'], startangle=90)
plt.title('Overall Crop Health Status (Healthy vs Diseased)', fontsize=14)
plt.savefig('health_status_pie.png')
plt.show()

# 1. Sirf bimar pattiyon ko filter karna aur top 10 nikalna
diseased_df = df[df['status'] == 'Diseased']
top_10_diseases = diseased_df['disease'].value_counts().head(10)

# 2. Horizontal bar chart plot karna
plt.figure(figsize=(10, 5))
top_10_diseases.sort_values().plot(kind='barh', color='coral', edgecolor='black')
plt.title('Top 10 Most Frequent Crop Diseases in Dataset', fontsize=14)
plt.xlabel('Number of Images', fontsize=12)
plt.ylabel('Disease Category', fontsize=12)
plt.tight_layout()
plt.savefig('top_10_diseases.png')
plt.show()





