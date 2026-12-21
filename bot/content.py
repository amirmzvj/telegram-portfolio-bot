"""Persian content for the portfolio assistant bot. Pure data, easy to test."""

PROFILE = {
    "name": "امیر مهدی زینالی",
    "title": "برنامه‌نویس Python و هوش مصنوعی | یادگیری ماشین، بینایی ماشین و توسعه وب",
    "city": "تبریز",
    "github": "https://github.com/amirmzvj",
    "linkedin": "https://www.linkedin.com/in/amir-mahdi-zeynali",
}

SKILLS = ["Python", "Machine Learning", "Deep Learning", "Computer Vision (OpenCV)",
          "TensorFlow/Keras", "scikit-learn", "XGBoost/LightGBM", "NLP", "Django",
          "FastAPI", "HTML/CSS/JavaScript", "React/Next.js", "Power BI (DAX, Power Query)",
          "Plotly Dash", "Docker", "Git/GitHub Actions"]

PROJECTS = [
    ("پورتفولیوی ML (۳۵ نوت‌بوک)", "https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-"),
    ("Vision Lab — آزمایشگاه بینایی ماشین", "https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/vision-lab.html"),
    ("داشبورد مسکن کالیفرنیا", "https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/"),
    ("Power BI فروشگاهی", "https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/power-bi.html"),
    ("Football Intelligence", "https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/football.html"),
    ("فروشگاه آوا مارکت (Django)", "https://amirmzvj.github.io/ava-market-ecommerce/"),
    ("رستوران زرّین (Django)", "https://amirmzvj.github.io/zarrin-restaurant/"),
    ("املاک آشیان‌یار (Django)", "https://amirmzvj.github.io/ashianyar-real-estate/"),
    ("سایت روانشناسی بالینی (Next.js)", "https://psych-zv.vercel.app/"),
]

def about_text() -> str:
    return (f"{PROFILE['name']}\n{PROFILE['title']}\n📍 {PROFILE['city']} (دورکاری هم ممکن است)\n\n"
            "در حوزه هوش مصنوعی و بینایی ماشین کار می‌کنم و وب‌سایت هم توسعه می‌دهم. "
            "نمونه‌کارها و رزومه کامل در GitHub و LinkedIn موجود است.")

def skills_text() -> str:
    return "🛠 مهارت‌ها:\n" + "\n".join(f"• {s}" for s in SKILLS)

def projects_text() -> str:
    return "📂 نمونه‌کارها:\n" + "\n".join(f"• {n}\n  {u}" for n, u in PROJECTS)

def contact_text() -> str:
    return f"GitHub: {PROFILE['github']}\nLinkedIn: {PROFILE['linkedin']}"

def help_text() -> str:
    return ("دستورها:\n/start شروع\n/about درباره من\n/skills مهارت‌ها\n"
            "/projects نمونه‌کارها\n/contact راه‌های ارتباطی\n/help راهنما")
