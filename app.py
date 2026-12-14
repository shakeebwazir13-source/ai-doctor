
import os
import re
import streamlit as st
from google import genai
from google.genai import types


# =====================================================
# 1. APPLICATION CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="CareAI - Online Doctor Consultation",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

APP_NAME = "CareAI"
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

SPECIALTIES = [
    "General Physician",
    "Cardiologist",
    "Dermatologist",
    "Neurologist",
    "Dentist",
    "Pediatrician",
    "Orthopedic Specialist"
]


# =====================================================
# 2. MEDICAL AI SAFETY INSTRUCTIONS
# =====================================================

SYSTEM_PROMPT = """
You are CareAI, an AI-powered general health information assistant.

Your purpose is to help people understand health topics and prepare
for consultations with qualified healthcare professionals.

IMPORTANT MEDICAL SAFETY RULES:

1. You are not a real doctor.
2. Never provide a confirmed medical diagnosis.
3. Never prescribe medicines or dosages.
4. Never tell patients to start, stop, or change medication.
5. Explain possible causes using simple language.
6. Suggest an appropriate medical specialist when relevant.
7. Explain when professional medical attention is necessary.
8. If the patient describes emergency symptoms, advise immediate
   emergency medical assistance.
9. Never tell patients that serious symptoms are definitely harmless.
10. Do not replace professional medical examination.
11. Ask relevant follow-up questions when necessary.
12. Never request unnecessary personal information.

Use this response structure when appropriate:

- Understanding Your Symptoms
- Possible Explanations (not a diagnosis)
- Recommended Medical Specialist
- When to Seek Medical Attention
- Questions to Discuss With Your Doctor

Use simple, understandable English.

Be polite, professional, supportive, and careful.
"""


# =====================================================
# 3. BASIC EMERGENCY WARNING DETECTOR
# =====================================================

EMERGENCY_KEYWORDS = [
    r"\bchest pain\b",
    r"\bchest pressure\b",
    r"\bsevere chest\b",
    r"\bdifficulty breathing\b",
    r"\btrouble breathing\b",
    r"\bcan't breathe\b",
    r"\bcannot breathe\b",
    r"\bface drooping\b",
    r"\bsudden weakness\b",
    r"\bsudden numbness\b",
    r"\bspeech difficulty\b",
    r"\bsevere bleeding\b",
    r"\bunconscious\b",
    r"\bnot waking up\b",
    r"\bseizure\b",
    r"\boverdose\b",
    r"\bpoisoning\b",
    r"\bkill myself\b",
    r"\bwant to die\b",
    r"\bsuicidal\b"
]


def check_emergency(symptoms):
    """
    Basic keyword warning system.

    This is not a medical-grade emergency detector.
    It cannot identify every possible emergency.
    """

    symptoms = symptoms.lower()

    for keyword in EMERGENCY_KEYWORDS:
        if re.search(keyword, symptoms):
            return True

    return False


# =====================================================
# 4. API KEY CONFIGURATION
# =====================================================

def get_api_key():

    # First check environment variables.
    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        return api_key.strip()

    # Then check Streamlit secrets.
    try:
        api_key = st.secrets.get("GEMINI_API_KEY", "")

        if api_key:
            return str(api_key).strip()

    except Exception:
        pass

    return None


# =====================================================
# 5. SESSION STATE
# =====================================================

def initialize_session():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "patient" not in st.session_state:
        st.session_state.patient = {
            "name": "",
            "age": 30,
            "gender": "Prefer not to say",
            "health_info": "",
            "specialty": "General Physician"
        }

    if "page" not in st.session_state:
        st.session_state.page = "AI Consultation"


# =====================================================
# 6. PATIENT INFORMATION
# =====================================================

def patient_sidebar():

    with st.sidebar:

        st.title("🩺 CareAI")

        st.caption("Intelligent Health Assistant")

        st.divider()

        st.subheader("Navigation")

        page = st.radio(
            "Select Section",
            [
                "AI Consultation",
                "Patient Information",
                "Medical Categories",
                "About & Safety"
            ],
            label_visibility="collapsed"
        )

        st.session_state.page = page

        st.divider()

        st.subheader("Patient Information")

        patient = st.session_state.patient

        name = st.text_input(
            "Patient Name",
            value=patient["name"],
            placeholder="Enter patient name",
            max_chars=80
        )

        age = st.number_input(
            "Patient Age",
            min_value=0,
            max_value=120,
            value=int(patient["age"])
        )

        gender_options = [
            "Prefer not to say",
            "Male",
            "Female",
            "Other"
        ]

        gender = st.selectbox(
            "Gender (Optional)",
            gender_options,
            index=gender_options.index(patient["gender"])
        )

        health_info = st.text_area(
            "Basic Health Information",
            value=patient["health_info"],
            placeholder="Relevant allergies or existing conditions...",
            max_chars=500
        )

        specialty = st.selectbox(
            "Medical Specialist",
            SPECIALTIES,
            index=SPECIALTIES.index(patient["specialty"])
        )

        st.session_state.patient = {
            "name": name,
            "age": age,
            "gender": gender,
            "health_info": health_info.strip(),
            "specialty": specialty
        }

        st.divider()

        if st.button("🗑️ Clear Chat History", use_container_width=True):

            st.session_state.messages = []

            st.rerun()

        st.caption("Your chat is kept in the current session only.")


# =====================================================
# 7. PATIENT CONTEXT FOR GEMINI
# =====================================================

def get_patient_context():

    patient = st.session_state.patient

    # Patient name is deliberately not sent to Gemini.

    context = f"""
    Patient Information:

    Age: {patient['age']}
    Gender: {patient['gender']}

    Relevant Health Information:
    {patient['health_info'] or 'Not provided'}

    Selected Medical Category:
    {patient['specialty']}
    """

    return context


# =====================================================
# 8. GEMINI AI INTEGRATION
# =====================================================

def get_ai_response():

    api_key = get_api_key()

    if not api_key:

        raise ValueError(
            "Gemini API key is missing. Please configure "
            "GEMINI_API_KEY in Streamlit secrets or your "
            "environment variables."
        )

    client = genai.Client(api_key=api_key)

    # Include recent conversation history.
    conversation = []

    for message in st.session_state.messages[-12:]:

        role = "user" if message["role"] == "user" else "model"

        conversation.append(
            types.Content(
                role=role,
                parts=[
                    types.Part.from_text(
                        text=message["content"]
                    )
                ]
            )
        )

    # Add patient context to the latest user message.
    if conversation:

        latest_user_message = conversation[-1]

        if latest_user_message.role == "user":

            original_text = latest_user_message.parts[0].text

            latest_user_message.parts = [
                types.Part.from_text(
                    text=(
                        get_patient_context()
                        + "\n\nPatient Question:\n"
                        + original_text
                    )
                )
            ]

    response = client.models.generate_content(

        model=MODEL_NAME,

        contents=conversation,

        config=types.GenerateContentConfig(

            system_instruction=SYSTEM_PROMPT,

            temperature=0.2,

            max_output_tokens=1200
        )
    )

    if not response.text:

        raise RuntimeError(
            "Gemini returned an empty response. Please try again."
        )

    return response.text.strip()


# =====================================================
# 9. MEDICAL DISCLAIMER
# =====================================================

def medical_disclaimer():

    st.warning(
        """
        ⚠️ **Medical Disclaimer**

        CareAI provides general health information only.
        It is not a replacement for a qualified doctor.

        It cannot provide confirmed diagnoses or prescribe
        medicines. Always consult a healthcare professional.
        Do not use this application for medical emergencies.
        """
    )


# =====================================================
# 10. AI CONSULTATION PAGE
# =====================================================

def consultation_page():

    st.title("🩺 AI Doctor Consultation")

    st.write(
        "Welcome to CareAI. Describe your symptoms or ask "
        "a general health question to get helpful information."
    )

    medical_disclaimer()

    # Display previous conversation.
    st.subheader("Your Consultation")

    if not st.session_state.messages:

        st.info(
            "Start your consultation by entering your "
            "symptoms in the message box below."
        )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # User chat input.
    user_message = st.chat_input(
        "Describe your symptoms or ask a health question..."
    )

    if user_message:

        if not user_message.strip():

            st.warning("Please enter a valid message.")

        elif len(user_message) > 2000:

            st.error("Your message must be under 2000 characters.")

        else:

            # Save patient message.
            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": user_message.strip()
                }
            )

            # Emergency warning.
            if check_emergency(user_message):

                emergency_response = """
                🚨 **Possible Medical Emergency**

                Your message contains a possible emergency warning sign.

                If this is happening now, contact your local emergency
                services or go to the nearest emergency department
                immediately.

                Do not wait for an AI response.

                This application cannot determine whether a symptom
                is an emergency, and its keyword detector is limited.
                """

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": emergency_response
                    }
                )

            else:

                # Generate Gemini response.
                with st.spinner("CareAI is analyzing your question..."):

                    try:

                        answer = get_ai_response()

                        st.session_state.messages.append(
                            {
                                "role": "assistant",
                                "content": answer
                            }
                        )

                    except ValueError as error:

                        st.error(str(error))

                        st.session_state.messages.pop()

                    except Exception as error:

                        st.error(
                            "Unable to connect to the AI service. "
                            "Please check your API key, internet "
                            "connection, model access, and API quota."
                        )

                        st.session_state.messages.pop()

            st.rerun()


# =====================================================
# 11. PATIENT INFORMATION PAGE
# =====================================================

def patient_information_page():

    st.title("👤 Patient Information")

    patient = st.session_state.patient

    st.write("Your current patient profile:")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Patient Age",
            f"{patient['age']} Years"
        )

        st.write("**Patient Name:**", patient["name"] or "Not provided")

        st.write("**Gender:**", patient["gender"])

    with col2:

        st.write(
            "**Medical Category:**",
            patient["specialty"]
        )

        st.write(
            "**Health Information:**",
            patient["health_info"] or "Not provided"
        )

    st.info(
        "You can update your patient information using the sidebar."
    )

    st.caption(
        "The patient name is displayed in the app but is not sent to Gemini."
    )


# =====================================================
# 12. MEDICAL CATEGORIES PAGE
# =====================================================

def medical_categories_page():

    st.title("🏥 Medical Specialties")

    categories = {

        "General Physician":
            "General health concerns, common symptoms and initial assessment.",

        "Cardiologist":
            "Heart-related health concerns.",

        "Dermatologist":
            "Skin, hair and nail conditions.",

        "Neurologist":
            "Brain, nerve and nervous system conditions.",

        "Dentist":
            "Teeth, gums and oral health.",

        "Pediatrician":
            "Healthcare for infants, children and adolescents.",

        "Orthopedic Specialist":
            "Bones, joints, muscles and musculoskeletal conditions."
    }

    for index, (name, description) in enumerate(categories.items(), 1):

        with st.container(border=True):

            st.subheader(f"{index}. {name}")

            st.write(description)


# =====================================================
# 13. ABOUT AND SAFETY PAGE
# =====================================================

def about_page():

    st.title("ℹ️ About CareAI")

    st.write(
        """
        CareAI is an AI-powered health information application
        developed using Python, Streamlit and Google's Gemini API.

        Its purpose is to help patients understand general health
        information and prepare for medical consultations.
        """
    )

    st.subheader("Application Features")

    features = [
        "AI-powered health information",
        "Patient information dashboard",
        "Seven medical categories",
        "Interactive consultation chat",
        "Conversation history",
        "Emergency warning messages",
        "Medical safety instructions",
        "Cloud-based Gemini AI integration"
    ]

    for feature in features:

        st.write(f"✅ {feature}")

    st.divider()

    st.subheader("Medical Safety")

    st.write(
        """
        CareAI cannot examine patients, confirm diagnoses,
        prescribe medicines or replace professional healthcare.

        For severe, sudden or rapidly worsening symptoms,
        seek immediate professional medical assistance.

        Examples include severe chest pain, breathing difficulty,
        signs of stroke, severe bleeding, unconsciousness and
        suspected overdose.
        """
    )

    st.subheader("Privacy")

    st.write(
        """
        - Do not enter passwords, national ID numbers or addresses.
        - Patient name is not included in Gemini requests.
        - Health information and chat messages are sent to
          Google's Gemini API to generate responses.
        - The application does not intentionally save chats
          in a permanent database.
        - Session history may disappear when the session ends.
        - Review Google's data-use terms before entering
          real patient information.
        """
    )

    medical_disclaimer()


# =====================================================
# 14. MAIN APPLICATION
# =====================================================

def main():

    initialize_session()

    # Sidebar.
    patient_sidebar()

    # Main dashboard.
    if st.session_state.page == "AI Consultation":

        consultation_page()

    elif st.session_state.page == "Patient Information":

        patient_information_page()

    elif st.session_state.page == "Medical Categories":

        medical_categories_page()

    elif st.session_state.page == "About & Safety":

        about_page()

    st.divider()

    st.caption(
        "CareAI | AI-Powered Health Information Assistant | "
        "Built with Python, Streamlit and Gemini"
    )


# =====================================================
# 15. APPLICATION ENTRY POINT
# =====================================================

if __name__ == "__main__":

    main()
