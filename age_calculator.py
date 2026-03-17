import streamlit as st
import streamlit.components.v1 as components
from dateutil.relativedelta import relativedelta
from datetime import date, datetime
from fpdf import FPDF
import base64

st.set_page_config(page_title="Age Calculator", page_icon="🎂", layout="centered")

st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
    }
    h1 {
        text-align: center;
        font-size: 3rem !important;
        background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .result-box {
        background: linear-gradient(135deg, #1e1b4b, #1e3a5f);
        border: 1px solid #4f46e5;
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        font-size: 1.4rem;
        color: #e0e7ff;
        margin: 1rem 0;
        box-shadow: 0 0 20px rgba(99, 102, 241, 0.3);
    }
    .info-box {
        background: linear-gradient(135deg, #064e3b, #1e3a5f);
        border: 1px solid #10b981;
        border-radius: 12px;
        padding: 16px;
        text-align: center;
        color: #d1fae5;
        margin: 0.5rem 0;
        font-size: 1.1rem;
    }
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #6366f1, #8b5cf6);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 14px;
        font-size: 1.1rem;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 0 20px rgba(99, 102, 241, 0.4);
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #4f46e5, #7c3aed);
        box-shadow: 0 0 30px rgba(99, 102, 241, 0.6);
        transform: translateY(-2px);
    }
    label, .stDateInput label {
        color: #a5b4fc !important;
        font-size: 1rem !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🎂 Age Calculator")

FAMOUS_BIRTHDAYS = {
    (1, 1):  ["J.D. Salinger"],
    (1, 8):  ["Stephen Hawking", "David Bowie"],
    (1, 17): ["Muhammad Ali", "Jim Carrey"],
    (1, 19): ["Janis Joplin", "Edgar Allan Poe"],
    (1, 25): ["Alicia Keys", "Virginia Woolf"],
    (2, 6):  ["Bob Marley"],
    (2, 12): ["Abraham Lincoln", "Charles Darwin"],
    (2, 24): ["Steve Jobs"],
    (3, 14): ["Albert Einstein", "Stephen Curry"],
    (4, 15): ["Leonardo da Vinci", "Emma Watson"],
    (4, 23): ["William Shakespeare"],
    (5, 5):  ["Adele", "Karl Marx"],
    (5, 6):  ["Sigmund Freud", "George Clooney"],
    (6, 1):  ["Marilyn Monroe", "Morgan Freeman"],
    (6, 12): ["Anne Frank"],
    (6, 18): ["Paul McCartney"],
    (6, 25): ["George Orwell"],
    (7, 4):  ["Post Malone"],
    (7, 6):  ["Frida Kahlo", "50 Cent"],
    (7, 18): ["Nelson Mandela", "Vin Diesel"],
    (7, 31): ["J.K. Rowling"],
    (8, 4):  ["Barack Obama"],
    (8, 5):  ["Neil Armstrong"],
    (8, 9):  ["Whitney Houston"],
    (10, 2): ["Mahatma Gandhi", "Groucho Marx"],
    (10, 9): ["John Lennon"],
    (10, 16):["Oscar Wilde"],
    (11, 29):["C.S. Lewis"],
    (12, 5): ["Walt Disney"],
    (12, 16):["Ludwig van Beethoven"],
    (12, 25):["Isaac Newton"],
    (12, 30):["Tiger Woods", "LeBron James"],
}

def get_zodiac(month, day):
    if (month == 3 and day >= 21) or (month == 4 and day <= 19): return "♈ Aries"
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20): return "♉ Taurus"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 20): return "♊ Gemini"
    elif (month == 6 and day >= 21) or (month == 7 and day <= 22): return "♋ Cancer"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22): return "♌ Leo"
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22): return "♍ Virgo"
    elif (month == 9 and day >= 23) or (month == 10 and day <= 22): return "♎ Libra"
    elif (month == 10 and day >= 23) or (month == 11 and day <= 21): return "♏ Scorpio"
    elif (month == 11 and day >= 22) or (month == 12 and day <= 21): return "♐ Sagittarius"
    elif (month == 12 and day >= 22) or (month == 1 and day <= 19): return "♑ Capricorn"
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18): return "♒ Aquarius"
    else: return "♓ Pisces"
def get_generation(year):
    if year >= 2013: return "Generation Alpha 🌐"
    elif year >= 1997: return "Generation Z 📱"
    elif year >= 1981: return "Millennial 💻"
    elif year >= 1965: return "Generation X 🎸"
    elif year >= 1946: return "Baby Boomer 🌸"
    else: return "Silent Generation 📻"

def create_pdf(dob, age, total_days, total_weeks, total_hours, days_to_birthday, zodiac):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 24)
    pdf.set_text_color(99, 102, 241)
    pdf.cell(0, 15, "Age Calculator Report", ln=True, align="C")
    pdf.ln(5)
    pdf.set_draw_color(99, 102, 241)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(8)
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(0, 10, f"Date of Birth: {dob.strftime('%B %d, %Y')}", ln=True)
    pdf.cell(0, 10, f"Age: {age.years} Years, {age.months} Months & {age.days} Days", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(99, 102, 241)
    pdf.cell(0, 10, "Statistics", ln=True)
    pdf.set_font("Helvetica", "", 13)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(0, 10, f"Total Days Lived    : {total_days:,}", ln=True)
    pdf.cell(0, 10, f"Total Weeks Lived   : {total_weeks:,}", ln=True)
    pdf.cell(0, 10, f"Total Hours Lived   : {total_hours:,}", ln=True)
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(99, 102, 241)
    pdf.cell(0, 10, "Other Info", ln=True)
    pdf.set_font("Helvetica", "", 13)
    pdf.set_text_color(50, 50, 50)
    zodiac_clean = zodiac.split(" ", 1)[1] if " " in zodiac else zodiac
    pdf.cell(0, 10, f"Zodiac Sign         : {zodiac_clean}", ln=True)
    if days_to_birthday == 0:
        pdf.cell(0, 10, "Today is your Birthday! Happy Birthday!", ln=True)
    else:
        pdf.cell(0, 10, f"Days to Next Birthday: {days_to_birthday}", ln=True)
    return bytes(pdf.output())

if "calculated" not in st.session_state:
    st.session_state.calculated = False
if "stored_dob" not in st.session_state:
    st.session_state.stored_dob = None

dob = st.date_input(
    "Enter Your Date of Birth",
    min_value=date(1900, 1, 1),
    max_value=date.today(),
    value=date(2000, 1, 1)
)

if st.button("✨ Calculate Age"):
    st.session_state.calculated = True
    st.session_state.stored_dob = dob

if st.session_state.calculated and st.session_state.stored_dob:
    dob = st.session_state.stored_dob
    today = date.today()
    age = relativedelta(today, dob)

    st.markdown(f"""
        <div class="result-box">
            🎉 You are <strong>{age.years} Years, {age.months} Months & {age.days} Days</strong> old!
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    total_days = (today - dob).days
    total_hours = total_days * 24
    total_weeks = total_days // 7

    col1, col2, col3 = st.columns(3)
    col1.metric("📅 Total Days", f"{total_days:,}")
    col2.metric("⏰ Total Hours", f"{total_hours:,}")
    col3.metric("📆 Total Weeks", f"{total_weeks:,}")

    st.markdown("<br>", unsafe_allow_html=True)

    dob_ts = int(datetime(dob.year, dob.month, dob.day).timestamp() * 1000)
    components.html(f"""
        <div style="background: linear-gradient(135deg, #1e1b4b, #1e3a5f); border: 1px solid #4f46e5;
                    border-radius: 16px; padding: 20px; text-align: center;
                    box-shadow: 0 0 20px rgba(99,102,241,0.3);">
            <div style="font-size: 1rem; color: #a5b4fc; margin-bottom: 10px;">⏱️ Live Age Counter</div>
            <div id="live" style="font-size: 1.15rem; font-weight: bold; color: #60a5fa; letter-spacing: 1px;"></div>
        </div>
        <script>
            const dob = new Date({dob_ts});
            function update() {{
                let diff = Date.now() - dob;
                const y = Math.floor(diff / (365.25*24*60*60*1000)); diff -= y*365.25*24*60*60*1000;
                const mo = Math.floor(diff / (30.44*24*60*60*1000)); diff -= mo*30.44*24*60*60*1000;
                const d = Math.floor(diff / (24*60*60*1000)); diff -= d*24*60*60*1000;
                const h = Math.floor(diff / (60*60*1000)); diff -= h*60*60*1000;
                const m = Math.floor(diff / 60000); diff -= m*60000;
                const s = Math.floor(diff / 1000);
                document.getElementById('live').innerText =
                    y + "y  " + mo + "mo  " + d + "d  " + h + "h  " + m + "min  " + s + "s";
            }}
            update(); setInterval(update, 1000);
        </script>
    """, height=110)

    st.markdown("<br>", unsafe_allow_html=True)

    next_birthday = dob.replace(year=today.year)
    if next_birthday < today:
        next_birthday = dob.replace(year=today.year + 1)
    days_to_birthday = (next_birthday - today).days
    is_birthday = days_to_birthday == 0

    if is_birthday:
        st.markdown('<div class="info-box">🎉 Today is your Birthday! Happy Birthday!</div>', unsafe_allow_html=True)
        components.html("""
            <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
            <script>
                var end = Date.now() + 4000;
                (function frame() {
                    confetti({ particleCount: 5, angle: 60, spread: 55, origin: { x: 0 } });
                    confetti({ particleCount: 5, angle: 120, spread: 55, origin: { x: 1 } });
                    if (Date.now() < end) requestAnimationFrame(frame);
                })();
                const ctx = new (window.AudioContext || window.webkitAudioContext)();
                const notes = [261.63, 261.63, 293.66, 261.63, 349.23, 329.63];
                const times = [0, 0.5, 1.0, 1.5, 2.0, 2.5];
                notes.forEach((freq, i) => {
                    const osc = ctx.createOscillator();
                    const gain = ctx.createGain();
                    osc.connect(gain); gain.connect(ctx.destination);
                    osc.frequency.value = freq; osc.type = 'sine';
                    gain.gain.setValueAtTime(0.3, ctx.currentTime + times[i]);
                    gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + times[i] + 0.45);
                    osc.start(ctx.currentTime + times[i]);
                    osc.stop(ctx.currentTime + times[i] + 0.45);
                });
            </script>
        """, height=0)
    else:
        st.markdown(f'<div class="info-box">🎁 <strong>{days_to_birthday} days</strong> left until your next Birthday!</div>', unsafe_allow_html=True)

    zodiac = get_zodiac(dob.month, dob.day)
    st.markdown(f'<div class="info-box">🌟 Your Zodiac Sign: <strong>{zodiac}</strong></div>', unsafe_allow_html=True)
    generation = get_generation(dob.year)
    st.markdown(f'<div class="info-box">🎓 Your Generation: <strong>{generation}</strong></div>', unsafe_allow_html=True)


    st.markdown("<br>", unsafe_allow_html=True)

    pdf_bytes = create_pdf(dob, age, total_days, total_weeks, total_hours, days_to_birthday, zodiac)
    b64 = base64.b64encode(pdf_bytes).decode()
    st.markdown(f'''
        <a href="data:application/pdf;base64,{b64}" download="age_report.pdf" style="
            display: block; width: 100%;
            background: linear-gradient(90deg, #10b981, #059669);
            color: white; text-align: center; padding: 14px;
            border-radius: 12px; text-decoration: none;
            font-size: 1.1rem; font-weight: bold;
            box-shadow: 0 0 20px rgba(16,185,129,0.4);">
            📥 Download Age Report (PDF)
        </a>
    ''', unsafe_allow_html=True)

    if not is_birthday:
        st.balloons()