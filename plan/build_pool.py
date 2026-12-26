# One-time script of 25 Dec 2026. Do not run it again: it would erase the topics added later.
import json
# (title, what it does, extra learning / stack, playlist, source, note)
P=[]
def add(pl,title,what,learn,src,note=""): P.append(dict(playlist=pl,title=title,what=what,learn=learn,source=src,note=note))
CV="12 Phone camera vision with alerts"; POSE="17 Pose, face & gesture (MediaPipe) — new"; STUDY="14 Final-year and college project builds"
GEN="10 Generative AI projects"; AUTO="5 Python automation"; ST="8 Streamlit apps"; BI="4 Power BI / 3 Tableau / 1 Excel"; ML="9 Machine learning projects"; NN="11 Neural networks"; AG="13 AI agents and automation"
# --- Security & monitoring (old-phone camera series) ---
add(CV,"Night Guard Mode","Person alerts only after sunset or in low light","Time + brightness logic","Ideas Pool #1")
add(CV,"Package Delivery Detector","Someone near the door for more than 15 s → 'possible delivery' alert","Duration tracking","Ideas Pool #2")
add(CV,"Pet Detector","Different alerts for a dog, a cat or a person","Multi-class YOLO","Ideas Pool #3")
add(CV,"Unknown Face Alert","Learns the household's faces, alerts only for unknown people","face_recognition","Ideas Pool #4","Consent of everyone enrolled; own home only")
add(CV,"Zone Intrusion Alert","Draw a restricted zone; alert only when a person enters it","Region of interest","Ideas Pool #5")
add(CV,"Loitering Detector","Alerts if the same person stays in view longer than X minutes","Tracking + timer","Ideas Pool #6")
add(CV,"Visitor Log System","Every visitor saved as photo + time to Excel/CSV (also covers the hostel-room entry log idea)","Automatic logging","Ideas Pool #19 + #25","Own room/home; tell residents")
add(CV,"Parking Slot Free/Occupied","Live slot status in Streamlit","Multiple boxes + counting","Ideas Pool #20")
add(CV,"Clothes Hanging Detector","Clothes still outside at rain time → reminder","Custom object + time logic","Ideas Pool #21")
add(CV,"Lab Equipment Monitor","Alert if expensive equipment is moved","Object tracking","Ideas Pool #23")
add(CV,"Library Quiet Zone Monitor","Alert when more than X people gather","Person counting","Ideas Pool #24")
add(CV,"Pet Feeder Log","Cat/dog at the bowl → feeding time logged","Multi-class + logging","Ideas Pool #15")
add(CV,"Multi-Camera Switcher","2–3 phones in one Streamlit dashboard with tabs","Multi-stream handling","Ideas Pool #26")
add(CV,"Alert with Voice Message","Photo + spoken voice note on Telegram","gTTS + Telegram voice","Ideas Pool #27")
add(CV,"Smart Doorbell","Person → photo; you reply from Telegram","Two-way Telegram bot","Ideas Pool #28")
add(CV,"Activity Timeline","Daily timeline of camera events in Streamlit","Event logging + charts","Ideas Pool #29")
add(CV,"Custom Object Trainer","Train YOLO on your own items (bag, laptop, keys)","Full training pipeline","Ideas Pool #30")
add(CV,"Number Plate Recognition & Parking Log","Read plates from sample footage, log entries to a parking dashboard","YOLO + OCR + SQLite","Catalogue A","Sample/own footage only")
add(CV,"Traffic Intelligence System","Count vehicles, estimate density, chart congestion","YOLO + Plotly","Catalogue A")
add(CV,"AI Waste Segregation Assistant","Sort waste photos into paper, plastic, metal, glass","Image classification","Catalogue A")
add(CV,"Camera-Based Object Measurement","Measure objects using a known reference object","Camera calibration","Catalogue A")
# --- Study & productivity ---
add(CV,"Phone Distraction Detector","Phone on the study desk → 'put the phone away' alert","Phone class detection","Ideas Pool #7","Recommended next video")
add(CV,"Focus Score Dashboard","Counts look-aways and phone pick-ups → daily focus score","Logging + Streamlit charts","Ideas Pool #8")
add(CV,"Study Buddy Timer","Timer runs while you sit, pauses when you leave","Presence detection","Ideas Pool #9")
add(CV,"Notebook Open/Closed Tracker","Tracks study sessions from an open notebook","Custom object detection","Ideas Pool #11")
add(STUDY,"Smart Examination Hall","QR attendance + room occupancy count + exam report (merges the exam-hall ideas from both files)","YOLO + QR + SQLite + Streamlit","Ideas Pool #10 + Catalogue E + capstone","Room management only — no automatic cheating judgements")
add(STUDY,"Smart Classroom Attendance","Head count from one camera, with voluntary QR check-in","Counting + QR","Ideas Pool #22 + Catalogue A","No face recognition without consent")
# --- Pose, face & gesture (new playlist) ---
add(POSE,"Hand Gesture Remote","Open palm / swipe controls music, slides, scroll and volume","MediaPipe Hands + PyAutoGUI","Ideas Pool #14 + Catalogue A")
add(POSE,"Dance Move Counter","Counts jumps and hand raises","Pose estimation","Ideas Pool #12")
add(POSE,"Smile Counter & Expression Demo","Counts smiles in a session; classifies sample expressions","Emotion classification","Ideas Pool #13 + Catalogue A","Own face / consenting friends")
add(POSE,"Selfie Auto-Capture","Takes the photo when you smile at the camera","Smile + face detection","Ideas Pool #16")
add(POSE,"Elderly Fall Detection","Standing → lying suddenly → alert","Pose + logic","Ideas Pool #18","Say clearly it is a demo, not a medical device")
add(POSE,"AI Posture Coach","Flags basic posture errors during exercises","Body landmarks","Catalogue A","Not medical advice")
add(POSE,"Sign Language Recognition Assistant","Recognises a small trained set of signs","MediaPipe + TensorFlow","Catalogue A")
# --- Phone & connected ---
add(ST,"Smart Inventory with QR Scanning","Phone scans QR codes, stock updates, low-stock alerts (merges the two inventory ideas)","QR + SQLite + Streamlit","Catalogue B + E")
add(ST,"QR Event Entry System","Unique QR passes, scan at entry, live attendance","QR + SQLite","Catalogue B")
add(ST,"Phone Motion Analytics","Phone accelerometer data → movement events","Sensor data + Plotly","Catalogue B")
add(ST,"Personal Journey Analytics","Your own GPS trips: distance and time","GPS data + maps","Catalogue B","Own data only")
add(ST,"Phone as a Computer Remote","Control slides or media from the phone browser","Local web app / websockets","Catalogue B")
add(ST,"Mini Smart City Dashboard","Weather, air quality, traffic and utility data for one city","Public APIs + maps","Catalogue E + capstone")
add(ST,"No-Code Data Analytics Tool","Upload CSV/Excel → automatic summaries and charts","Pandas + Plotly","Catalogue E")
add(ST,"Smart Inventory Management","(merged into Smart Inventory with QR Scanning)","","Catalogue E","merged") if False else None
# --- Generative AI tools ---
add(GEN,"Research Paper Explainer","Objective, method, results and key terms of any paper","PDF parsing + LLM","Catalogue C")
add(GEN,"AI Mock Interview Simulator","Asks questions, gives structured feedback","Speech-to-text + LLM","Catalogue C")
add(GEN,"AI Quiz Generator","Study material → MCQs with explanations, timed","Document parsing + LLM","Catalogue C")
add(GEN,"AI Learning Planner","Study schedule from goals and progress (merges the two planner ideas)","Recommendation logic + SQLite","Catalogue C + E")
add(GEN,"Automated Meeting Minutes","Audio → transcript, summary, action list","Speech-to-text + LLM","Catalogue D")
add(GEN,"Automated Presentation Builder","Structured content → formatted slide deck","python-pptx + LLM","Catalogue D")
add(GEN,"AI Invoice Reader & Expense Manager","Invoice fields extracted and filed","OCR + SQLite","Catalogue D")
add(AG,"AI Desktop Operating Assistant","Voice/text assistant: searches documents, organises files, runs approved tasks (merges the voice-assistant idea)","LLM + RAG + PyAutoGUI","Catalogue A + capstone")
# --- Automation ---
add(AUTO,"Website Quality Auditor","Checks links, headings, metadata, accessibility basics","requests + BeautifulSoup","Catalogue C")
add(AUTO,"Website Change Monitor","Watches chosen pages, alerts on change","requests + Telegram + schedule","Catalogue D","Follow site terms")
add(AUTO,"Automated Price Comparison Dashboard","Price trends from permitted sources","Approved APIs + Plotly","Catalogue D","Permitted sources/APIs only")
add(AUTO,"Automated Certificate Generator","Bulk personalised certificates from a sheet","Excel + PDF generation","Catalogue D")
add(AUTO,"Social Media Content Planner","Content calendar with drafts and assets","Streamlit + permitted APIs","Catalogue D")
add(AUTO,"Personal Desktop Activity Dashboard","Summary of your own app usage","Local logging + Streamlit","Catalogue D","Own computer only")
# --- Analytics & ML ---
add(ML,"Customer Segmentation Engine","Groups customers by buying patterns","Clustering + Power BI","Catalogue F")
add(ML,"AI Sales Forecasting","Forecasts sales from history","Time-series models","Catalogue F")
add(ML,"Financial Anomaly Detector","Flags unusual transactions in sample data","Anomaly detection","Catalogue F")
add(ML,"Product Demand Predictor","Demand estimates and stock scenarios","Forecasting","Catalogue F")
add(BI,"Live Business KPI Dashboard","Connects data sources, tracks KPIs live","APIs + Streamlit + Plotly","Catalogue F")
add(BI,"Portfolio Analytics Studio","Sample portfolio returns, allocation, risk","Pandas + Plotly","Catalogue F","Educational, not financial advice")
add(NN,"Satellite Image Land-Use Classifier","Urban, water, vegetation, farmland from imagery","CNN + geospatial","Catalogue A")
P=[p for p in P if p]
excluded=[
("Kitchen Fire / Smoke Alert","already in our pool: 'Smoke and fire alert demo'"),
("AI Smart Object Detection & Alert System","already made / in pool: Person Alert video + 'Phone camera to Streamlit: recognise objects live'"),
("AI Notes Scanner & Summariser","in pool: 'Photo of a page to summary notes'"),
("Plant Disease Classification Demo","in pool: 'Plant disease detector from a leaf photo'"),
("Chat With Your Own Documents","in pool: 'Chat with your PDF (RAG), free'"),
("AI Resume Analyzer","in pool: 'Resume reviewer app'"),
("Student Performance Predictor","in pool: 'Student marks predictor'"),
("Personal Finance Manager","in pool: 'Personal expense tracker with charts'"),
("Intelligent Desktop File Manager / Smart Download Manager","in pool: 'Rename and sort 1,000 files in seconds'"),
("Task Manager with Telegram Notifications","in pool: 'Reminder bot on Telegram and WhatsApp'"),
("Smart Email Automation System","in pool: 'An email-to-task assistant that drafts, you approve'"),
("Smart Backup Manager","in pool: 'Encrypted automatic backup'"),
("One-Click Excel Report Generator","in pool: 'Formatted Excel report built by Python'"),
("Automated Excel Reports Using Python and Power BI","in pool: 'Excel to Power BI report that refreshes itself'"),
("Professional Excel Dashboard from Raw Data","already made: the Excel dashboard video"),
("Power BI Business Intelligence Project","in pool: 'Sales performance project for interviews'"),
("Tableau Data Storytelling Project","in pool: 'Tableau Story: present data like a consultant'"),
]
json.dump({"added":"2026-12-25","source_files":["Python_for_AI_Project_Ideas_Updated.pdf","Pythonforai_Expanded_Project_Ideas_Catalogue.pdf"],"new_topics":P,"left_out_as_duplicates":[{"title":a,"why":b} for a,b in excluded]},open("project_pool_additions.json","w"),ensure_ascii=False,indent=1)
print(len(P),"new;",len(excluded),"left out")
from collections import Counter; print(Counter(p["playlist"] for p in P))
