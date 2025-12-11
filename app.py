import streamlit as st
import random
import re
from gtts import gTTS

st.set_page_config(page_title="Rooh ul Hidayah", page_icon="🌙")

st.markdown(
    """
        <style>
        /* Makes full page background black */
        .stApp {
            background-color: #000000;
            font-family: 'Times New Roman', Times, serif; 
            color: #E0E0E0; /* Light grey for text */
        }

        .glow {
            text-align: center;
            font-size: 75px;
            padding: 25px;
            color: #FFD700; /* Gold color */
            /* background: linear-gradient(135deg, #0f172a, #1e293b, #0f172a); */
            text-shadow:
                0 0 10px #FFD700, /* Gold glow */
                0 0 20px #FFC107,
                0 0 30px #FFA000,
                0 0 50px #FF8F00;
            white-space: nowrap;
            font-family: 'Gabriola', 'Times New Roman', Times, serif;
        }

        /* Subtitle styling */
        .subtitle {
            margin-top: 60px;
            margin-bottom: 40px;
            font-size: 28px;
            text-align: center;
            color: #FFD700; /* Gold color */
            font-family: 'Georgia', serif;
        }

        /* Text Input styling */
        .stTextInput > div > div > input {
            font-size: 20px !important;
            padding: 15px !important;
            border-radius: 10px !important;
            border: 1px solid #FFD700 !important; /* Golden border */
            background-color: #1a1a1a !important; /* Darker background */
            color: #FFD700 !important; /* Gold text */
        }
        .stTextInput > label {
            font-size: 22px !important;
            color: #FFD700 !important; /* Gold label */
        }


        /* Buttons styling */
        .stButton > button {
            margin-top: 30px !important;
            margin-bottom: 30px !important;
            padding: 18px 30px !important;
            font-size: 20px !important;
            border-radius: 10px !important;
            background-color: #4CAF50;
            color: white !important;
            border: none !important;
            box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2);
            transition: 0.3s;
        }
        .stButton > button:hover {
            background-color: #45a049;
            box-shadow: 0 8px 16px 0 rgba(0,0,0,0.2);
        }
        
        /* For "Get Guidance" */
        div.stButton:nth-child(1) > button {
            background-color: #B8860B !important; /* DarkGoldenRod */
            color: white !important;
        }
        div.stButton:nth-child(1) > button:hover {
            background-color: #DAA520 !important; /* Goldenrod */
        }
        /* For "Daily Dose" */
        div.stButton:nth-child(2) > button {
            background-color: #8B4513 !important; /* SaddleBrown */
            color: white !important;
        }
        div.stButton:nth-child(2) > button:hover {
            background-color: #A0522D !important; /* Sienna */
        }
        /* For "Hear" */
        div.stButton:nth-child(3) > button {
            background-color: #2F4F4F !important; /* DarkSlateGray */
            color: white !important;
        }
        div.stButton:nth-child(3) > button:hover {
            background-color: #696969 !important; /* DimGray */
        }


        /* Headings for guidance/daily dose */
        .stMarkdown h3 {
            margin-top: 60px !important;
            margin-bottom: 30px !important;
            font-size: 32px !important;
            color: #FFD700 !important; /* Gold color */
            font-family: 'Georgia', serif;
            text-align: center;
        }

        /* Paragraphs (general text) */
        .stMarkdown p {
            margin-bottom: 20px !important;
            font-size: 18px !important;
            line-height: 1.6;
            color: #E0E0E0; /* Light grey */
        }

        /* Guidance/Daily Dose Box */
        .guidance-card {
            background-color: #1e1e1e; /* Darker grey */
            border-radius: 15px;
            padding: 30px;
            margin-top: 20px;
            margin-bottom: 40px;
            border: 1px solid #B8860B; /* Golden border */
            box-shadow: 0 8px 16px 0 rgba(0,0,0,0.3), 0 6px 20px 0 rgba(0,0,0,0.25);
            color: #E0E0E0; /* Light grey */
        }
        .guidance-card p {
            font-size: 20px !important;
            color: #E0E0E0 !important;
        }

        /* General Streamlit alert messages */
        div[data-testid="stAlert"] {
            font-size: 18px !important;
            border-radius: 10px !important;
            padding: 15px !important;
        }
        div[data-testid="stAlert"] p {
            font-size: 18px !important;
        }

        /* Specific styling for st.success */
        .st-emotion-cache-1fcpj7p.e1gk4zgp1 { /* This targets the success alert specific styles */
            background-color: #B8860B !important; /* DarkGoldenRod */
            color: white !important;
            border-left-color: #FFD700 !important; /* Golden border on left */
        }
        .st-emotion-cache-1fcpj7p.e1gk4zgp1 strong {
            color: white !important;
        }

        /* Specific styling for st.info */
        .st-emotion-cache-1fcpj7p.e1gk4zgp2 { /* This targets the info alert specific styles */
            background-color: #8B4513 !important; /* SaddleBrown */
            color: white !important;
            border-left-color: #FFD700 !important; /* Golden border on left */
        }
        .st-emotion-cache-1fcpj7p.e1gk4zgp2 strong {
            color: white !important;
        }

        /* Caption styling */
        .st-emotion-cache-pdkrhn { /* This class is for st.caption, might change in future Streamlit versions */
            font-size: 16px !important;
            color: #A9A9A9 !important; /* Darker grey for caption */
            text-align: center;
            margin-top: 50px;
        }
    </style>
    <h1 class="glow">🌙 ROOH UL HIDAYAH — Spirit of Guidance </h1>
    """,
     unsafe_allow_html=True)

# ---------- Responses ----------
RESPONSES = {
    "sad": [
        " إِنَّ مَعَ الْعُسْرِ يُسْرًا  *“Indeed, with hardship comes ease.”* (Qur’an 94:6)",
        "وَإِذَا مَرِضْتُ فَهُوَ يَشْفِينِ And when I am ill, it is He who cures me.” (Qur’an 26:80)",
        "وَمَا كَانَ رَبُّكَ نَسِيًّا “And your Lord is never forgetful.” (Qur’an 19:64)  ",
        "عَسَىٰ أَنْ تَكْرَهُوا شَيْئًا وَهُوَ خَيْرٌ لَكُمْ “Perhaps you dislike something, but it is good for you.” (Qur’an 2:216)",
        "ان الله مع الصّبرين *Allah is with the patient.(Qur’an 2:153) Remember, after every night comes a dawn.”* ",
        "لَا يُكَلِّفُ اللَّهُ نَفْسًا إِلَّا وُسْعَهَا “Allah does not burden a soul beyond what it can bear.” (Qur’an 2:286)",
        "وَمَنْ يَتَّقِ اللَّهَ يَجْعَلْ لَهُ مَخْرَجًا “Whoever relies on Allah, He will make a way out.” (Qur’an 65:2-3)",
        " يا رب ارزقني راحةً لقَلبي وطمأنينةً لنفسي Dua : “Ya Rabb… grant peace to my heart and tranquility to my soul.”",
        " حَسْبُنَا اللَّهُ وَنِعْمَ الْوَكِيلُ Dua: Allah is sufficient for us. (Qur’an 3:173)",
        " اللهم أذهب عني الحزن والهم Dua : “O Allah, take away my sadness and anxiety.”",
        " اللهم قوِّني واهدِني واصرِف عني الهمّ Dua : “O Allah, strengthen me, guide me, and remove my worries.”",
        " لَا تَقْنَطُوا مِن رَّحْمَةِ اللَّهِ “Do not despair of Allah’s mercy.” (39:53)"
    ],
    "happy": [
        " لَئِن شَكَرْتُمْ لَأَزِيدَنَّكُمْ *“If you are grateful, I will surely increase you.”* (Qur’an 14:7)",
        "فَاذْكُرُونِي أَذْكُرْكُمْ وَاشْكُرُوا لِي وَلَا تَكْفُرُونِ “So remember Me; I will remember you. And be grateful to Me, and do not be ungrateful.”* (Qur’an 2:152)",
        " ادْعُونِي أَسْتَجِبْ لَكُمْ “Call upon Me; I will respond to you.” (40:60)",
        " أَلَا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ “Surely, in the remembrance of Allah do hearts find peace.” (13:28)",
        " فَأَنزَلَ اللَّهُ سَكِينَتَهُ عَلَيْهِمْ “Then Allah sent tranquility upon them.” (48:18)",
        " وَمَا بِكُم مِّن نِّعْمَةٍ فَمِنَ اللَّهِ “Whatever blessing you have — it is from Allah.” (16:53)",
        "وَأَمَّا بِنِعْمَةِ رَبِّكَ فَحَدِّثْ “And proclaim the blessings of your Lord.” (93:11)",
        "وَأَنَّ سَعْيَهُ سَوْفَ يُرَىٰ “And that a person’s effort will be seen.” (53:40)",
        "اللَّهُ يُحِبُّ الْمُحْسِنِينَ “Allah loves the doers of good.” (2:195)",
        "إِنَّ اللَّهَ لَا يُضِيعُ أَجْرَ الْمُحْسِنِينَ “Surely, Allah does not waste the reward of those who do good.” (9:120)"
    ],
}

DAILY_DOSE = [
    "تَبَسُّمُكَ فِي وَجْهِ أَخِيكَ لَكَ صَدَقَةٌ “Your smile to your brother is charity.”(Tirmidhi)",
    "مَنْ يَسَّرَ عَلَى مُعْسِرٍ يَسَّرَ اللَّهُ عَلَيْهِ “Whoever makes things easy for someone in difficulty, Allah will make things easy for him.”(Muslim)",
    "عَجَبًا لِأَمْرِ الْمُؤْمِنِ… إِنْ أَصَابَتْهُ سَرَّاءُ شَكَرَ، وَإِنْ أَصَابَتْهُ ضَرَّاءُ صَبَرَ “Amazing is the affair of the believer.If good comes to him, he is grateful. If hardship strikes, he is patient.”(Muslim)",
    "كُلُّ بَنِي آدَمَ خَطَّاءٌ، وَخَيْرُ الْخَطَّائِينَ التَّوَّابُونَ “All children of Adam make mistakes, but the best are those who repent.”(Tirmidhi)",
    "Set a tiny goal: 5 minutes of Qur’an, then dua. Small steps matter.",
    "Keep saying *Alhamdulillah* and spread your light today.",
    "إِنَّ اللَّهَ لَا يَنْظُرُ إِلَى صُوَرِكُمْ وَلَا إِلَى أَمْوَالِكُمْ، وَلَكِنْ يَنْظُرُ إِلَى قُلُوبِكُمْ وَأَعْمَالِكُمْ “Allah does not look at your appearance or your wealth, but at your hearts and your deeds.”(Muslim)",
    ""
]

# ---------- Mood Detection ----------
def analyze_mood(text):
    if not text.strip():
        return "empty"
    text = text.lower()

    sad_words = ["sad","tired","stressed","anxious","alone","crying","depressed","angry","sick","ill",
    "hurt","broken","lost","empty","useless","failure","give up","can't take any more"]
    happy_words = ["happy","grateful","fine","good","hopeful","calm","relaxed","peaceful","feeling "
    "blessed","proud of myself"]

    if any(w in text for w in sad_words):
        return "sad"
    if any(w in text for w in happy_words):
        return "happy"
    return "neutral"


# ---------- Session State ----------
if "last_message" not in st.session_state:
    st.session_state.last_message = ""


# ---------- UI ----------
st.markdown('<p class="subtitle">Your AI Islamic & Motivational Helper</p>',
             unsafe_allow_html=True)


user_input = st.text_input("💬 How are you feeling today?")
st.write("**Sad moods you can type:** sad, tired, stressed, anxious, alone, crying, depressed, angry, sick, ill, hurt, broken, lost, empty, useless, failure, give up, can't take any more")

st.write("**Happy moods you can type:** happy, grateful, fine, good, hopeful, calm, relaxed, peaceful, feeling blessed, proud of myself")


col1, col2, col3 = st.columns(3)

# ------- GUIDANCE BUTTON -------
with col1:
    if st.button("Get Guidance"):
        mood = analyze_mood(user_input)
        if mood == "empty":
            st.warning("Please share how you're feeling to receive guidance.")
        else:
            st.session_state.last_message = random.choice(RESPONSES[mood])
            st.session_state.message_type = "guidance"
            st.success(f"Detected Mood: **{mood.title()}**")


# ------ DAILY DODE BUTTON -------
with col2:
    if st.button("Daily Dose"):
        st.session_state.last_message = random.choice(DAILY_DOSE)
        st.session_state.message_type = "daily dose"
        st.info("Here's your daily dose of inspiration!")
        

with col3:
    if st.button("🔊 Hear"):
        if not st.session_state.last_message:
            st.info("Get some guidance first, then press Hear.")
        else:
            # Strip markdown for cleaner TTS
            text_for_tts = re.sub(r"[*_`]", "", st.session_state.last_message)
            tts = gTTS(text_for_tts, lang='en')
            tts.save("guidance.mp3")
            st.audio("guidance.mp3")

# ---------- SHOW GUIDANCE / DAILY DOSE ----------
if st.session_state.last_message:
    if st.session_state.message_type == "guidance":
        st.markdown("### ✨ Your Guidance:", unsafe_allow_html=True)
    elif st.session_state.message_type == "daily dose":
        st.markdown("### 🌟 Daily Dose:", unsafe_allow_html=True)

    st.markdown(f"<div class='guidance-card'><p>{st.session_state.last_message}</p></div>", unsafe_allow_html=True)



st.caption("Made with 🤍 for Computer Exhibition.")
