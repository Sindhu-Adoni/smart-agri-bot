import streamlit as st

# ============================================================
# PAGE CONFIGURATION & STYLING (THE "COLORFUL" PART)
# ============================================================

st.set_page_config(
    page_title="Smart Agri-Bot",
    page_icon="🌾",
    layout="wide"
)

# Custom CSS to make it look beautiful
st.markdown("""
    <style>
    /* Main Background Gradient */
    .stApp {
        background: linear-gradient(120deg, #84fab0 0%, #8fd3f4 100%);
    }
    
    /* Header Styling */
    .title-text {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: #006400;
        text-align: center;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    /* Chat Bubble Styling */
    .stChatMessage {
        border-radius: 10px;
        margin-bottom: 10px;
        padding: 10px;
    }
    
    /* Specific User Message Color */
    [data-testid="stChatMessage"] {
        background-color: rgba(255, 255, 255, 0.9);
    }
    
    /* Specific Bot Message Color */
    [data-testid="stChatMessage"] {
        background-color: rgba(220, 252, 231, 0.9);
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #f0fdf4;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2059/2059597.png", width=100) # Generic Agri Icon
    st.title("🌱 Smart Agri-Bot")
    st.info("""
    **This bot helps with:**
    - Crop Growth Stages
    - Sowing & Irrigation
    - Harvesting & Storage
    
    *(Note: This is a demo simulation mode)*
    """)
    st.divider()
    st.write("Version 1.0")

# ============================================================
# MAIN HEADER
# ============================================================
st.markdown('<h1 class="title-text">🌾 Smart Agriculture Process Explainer</h1>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #2e8b57;'>Ask about farming processes, growth stages, and crop management!</p>", unsafe_allow_html=True)

st.warning("⚠️ **Demo Mode:** This bot provides informational explanations only. No fertilizer or yield predictions.")

# ============================================================
# CHAT LOGIC (SIMULATION MODE - NO API NEEDED)
# ============================================================

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="🌾" if message["role"] == "assistant" else "👨‍🌾"):
        st.markdown(message["content"])

# Quick Action Buttons (Makes it look interactive)
with st.container():
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🌱 Growth Stages"):
            st.session_state.messages.append({"role": "user", "content": "Explain crop growth stages."})
            st.rerun()
    with col2:
        if st.button("💧 Irrigation"):
            st.session_state.messages.append({"role": "user", "content": "Tell me about irrigation."})
            st.rerun()
    with col3:
        if st.button("🚜 Harvesting"):
            st.session_state.messages.append({"role": "user", "content": "What is harvesting?"})
            st.rerun()

# Handle User Input
if prompt := st.chat_input("Ask about crop processes (e.g., 'Explain sowing')..."):

    # Display User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👨‍🌾"):
        st.markdown(prompt)

    # Generate Bot Response (Simulation)
    with st.chat_message("assistant", avatar="🌾"):
        message_placeholder = st.empty()
        
        # Logic to answer based on keywords
        prompt_lower = prompt.lower()

                # ==========================================
        # COMPREHENSIVE BOT LOGIC
        # ==========================================
        
        # --- 1. SAFETY & RESTRICTED TOPICS ---
        if "fertilizer" in prompt_lower or "dosage" in prompt_lower or "urea" in prompt_lower or "yield" in prompt_lower or "price" in prompt_lower or "pesticide" in prompt_lower or "herbicide" in prompt_lower or "spray" in prompt_lower:
            bot_reply = "I am an educational bot. I can explain farming processes, but I cannot provide specific treatment advice, dosage, chemical sprays, or yield predictions."

        # --- 2. SPECIFIC CROP STAGES ---
        elif "cotton" in prompt_lower:
            bot_reply = """
            **🌿 Cotton Growth Stages:**
            1. **Germination:** Seed sprouts (5-10 days).
            2. **Emergence:** Seedling breaks soil surface.
            3. **Vegetative (Squaring):** Leaves grow and flower buds (squares) form.
            4. **Flowering:** White flowers appear and bloom.
            5. **Boll Development:** Flower falls and boll (fruit) forms containing fiber.
            6. **Maturity:** Bolls open to show white fiber ready for harvest.
            """

        elif "rice" in prompt_lower or "paddy" in prompt_lower:
            bot_reply = """
            **🍚 Rice Growth Stages:**
            1. **Seedling Stage:** Nursery germination and root development.
            2. **Tillering:** Production of multiple stems from the base.
            3. **Panicle Initiation:** Rice head forms inside the stem (Booting).
            4. **Heading:** Panicle emerges from the top of the plant.
            5. **Flowering:** Pollination occurs.
            6. **Maturity:** Grains turn golden yellow and harden.
            """

        elif "wheat" in prompt_lower:
            bot_reply = """
            **🌾 Wheat Growth Stages:**
            1. **Germination:** Sprouting of seed.
            2. **Tillering:** Plant starts to branch out.
            3. **Jointing:** Stem elongates and nodes become visible.
            4. **Booting:** Wheat head is enclosed within the flag leaf sheath.
            5. **Heading:** Wheat head emerges.
            6. **Ripening:** Grain matures (Milk, Dough, Hard stages).
            """

        elif "maize" in prompt_lower or "corn" in prompt_lower:
            bot_reply = """
            **🌽 Maize Growth Stages:**
            1. **Emergence:** Seedlings emerge from soil.
            2. **Vegetative (V-Stages):** Leaf collar formation.
            3. **Tasseling:** Male flower (tassel) emerges at the top.
            4. **Silking:** Female silks emerge for pollination.
            5. **Blister/Milk/Dough:** Kernels fill and solidify.
            6. **Maturity:** Kernels are fully formed and hard.
            """

        elif "sugarcane" in prompt_lower:
            bot_reply = """
            **🦠 Sugarcane Growth Stages:**
            1. **Germination:** Setts (stem pieces) sprout.
            2. **Tillering:** Secondary stalks (tillers) develop from the base.
            3. **Grand Growth:** Rapid increase in height and girth (most critical phase).
            4. **Formative/Maturation:** Sucrose accumulation increases; growth slows.
            5. **Ripening:** Maximum sugar content is reached before harvest.
            """

        elif "tomato" in prompt_lower:
            bot_reply = """
            **🍅 Tomato Growth Stages:**
            1. **Seedling:** Development of first true leaves.
            2. **Vegetative:** Stem branching and leaf expansion.
            3. **Flowering:** Yellow flower clusters form.
            4. **Fruit Set:** Pollination occurs and small green tomatoes appear.
            5. **Ripening:** Fruit changes color from green to red.
            """

        elif "potato" in prompt_lower:
            bot_reply = """
            **🥔 Potato Growth Stages:**
            1. **Sprouting:** Eyes of the tuber start to grow shoots.
            2. **Emergence:** Shoots break the soil surface.
            3. **Vegetative:** Leaf canopy develops and stolons grow underground.
            4. **Tuber Initiation:** Small tubers begin to swell on the stolons.
            5. **Tuber Bulking:** Rapid growth of the tubers (adding weight).
            6. **Maturation:** Vines die back and tuber skin hardens.
            """

        # --- 3. GENERAL AGRONOMY & SEASONS ---
        elif "season" in prompt_lower or "kharif" in prompt_lower or "rabi" in prompt_lower or "zaid" in prompt_lower:
            bot_reply = """
            **🗓️ Cropping Seasons:**
            1. **Kharif (Monsoon):** Sown at the start of the rainy season (June-July). Crops: Rice, Maize, Cotton.
            2. **Rabi (Winter):** Sown in winter (October-November). Crops: Wheat, Gram, Mustard.
            3. **Zaid (Summer):** Grown between Rabi and Kharif (March-June). Crops: Cucumber, Watermelon.
            """

        elif "soil" in prompt_lower or "land" in prompt_lower:
            bot_reply = """
            **🟤 Soil Types:**
            1. **Loamy Soil:** Best for most crops. Good mix of sand and clay. Drains well.
            2. **Clayey Soil:** Holds water well but is hard to work with. Good for Rice.
            3. **Sandy Soil:** Drains very fast. Good for groundnuts and watermelons.
            4. **Black Soil (Regur):** High moisture retention. Excellent for Cotton.
            """

        elif "rotation" in prompt_lower or "crop rotation" in prompt_lower:
            bot_reply = """
            **🔄 Crop Rotation:**
            This is growing different crops on the same land in succession.
            **Benefits:**
            - Maintains soil fertility (e.g., alternating cereals with legumes).
            - Controls pests and diseases (breaks the life cycle).
            - Reduces soil erosion.
            """

        elif "disease" in prompt_lower or "pest" in prompt_lower or "insect" in prompt_lower:
            bot_reply = """
            **🐛 Pest & Disease Identification:**
            - **Fungal:** Spots, mildew, or molds on leaves.
            - **Bacterial:** Leaf blights or rots with foul smell.
            - **Viral:** Yellowing, stunted growth, or mosaic patterns.
            - **Insects:** Chewing holes, sap-sucking, or root damage.
            *Note: I can identify issues, but I cannot recommend specific pesticide treatments.*
            """

        # --- 4. GENERAL PROCESSES ---
        elif "stage" in prompt_lower or "growth" in prompt_lower:
            bot_reply = """
            **🌱 General Crop Life Cycle:**
            1. **Germination:** Sprouting of the seed.
            2. **Vegetative Growth:** Leaves and stems develop.
            3. **Flowering:** The plant blooms.
            4. **Fruit/Seed Filling:** The fruits/seeds grow.
            5. **Ripening/Maturity:** Ready for harvest.
            *(Ask specifically about "Cotton", "Rice", "Wheat", "Maize", "Sugarcane", "Tomato", or "Potato" for details!)*
            """
        
        elif "sow" in prompt_lower or "seed" in prompt_lower or "planting" in prompt_lower:
            bot_reply = """
            **🌾 Sowing Tips:**
            - **Depth:** Small seeds shallow; large seeds deep.
            - **Spacing:** Ensure plants don't crowd each other.
            - **Seed Treatment:** Often seeds are treated to prevent soil-borne diseases.
            - **Method:** Broadcasting, Drilling, or Transplanting (for Rice).
            """
        
        elif "water" in prompt_lower or "irrigation" in prompt_lower:
            bot_reply = """
            **💧 Irrigation Methods:**
            - **Drip:** Water drops at roots (High efficiency).
            - **Sprinkler:** Rain-like simulation.
            - **Flood:** Flooding the field (Common in Paddy/Rice).
            - **Critical Stages:** Irrigation is crucial at the flowering and grain-filling stages.
            """
        
        elif "harvest" in prompt_lower or "cut" in prompt_lower:
            bot_reply = """
            **🚜 Harvesting:**
            - **Manual:** Using sickles (labor-intensive).
            - **Mechanical:** Using Combine Harvesters (fast).
            - **Moisture Content:** Harvest only when grain moisture is low enough to store safely.
            """
        
        elif "store" in prompt_lower or "storage" in prompt_lower or "warehouse" in prompt_lower:
            bot_reply = """
            **🏠 Storage:**
            - **Dryness:** Essential to prevent mold.
            - **Temperature:** Cool storage preserves seed quality.
            - **Pest Control:** Use fumigation or keep the area clean to prevent rats/insects.
            """
        
        elif "tool" in prompt_lower or "equipment" in prompt_lower or "tractor" in prompt_lower or "plow" in prompt_lower:
            bot_reply = """
            **🛠️ Farming Tools:**
            - **Plough:** Primary tillage tool to turn the soil.
            - **Harrow:** To break clods and level the field.
            - **Sowing Drill:** To place seeds at correct depth.
            - **Sprayer:** To apply liquids.
            - **Thresher:** To separate grain from the stalk.
            """
        
        else:
            bot_reply = "I can help you with information on **Growth Stages (Cotton, Rice, Wheat, Maize, Sugarcane, etc.)**, **Seasons (Kharif/Rabi)**, **Soil**, **Sowing**, **Irrigation**, **Harvesting**, and **Storage**. Please ask about one of these topics!"

        # Display the reply
        message_placeholder.markdown(bot_reply)
        
    # Save to history
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})