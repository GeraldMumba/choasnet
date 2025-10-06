🌐 Chaosnet — The Last Surviving Internet

“When the centralized web collapses, only chaos remains.”

Chaosnet is a decentralized, Django-powered simulation of a broken internet — where users can create “nodes” that randomly fail, mutate, and survive in unpredictable ways.
Built for CODEPOCALYPSE Hackathon 2025, it celebrates cursed creativity, chaos-driven code, and digital mayhem.

🧩 Features:

🧱 Node Creation — Anyone can spawn new nodes instantly (title, message, and color).

🎲 Randomized Failures — Every node has a random chance to “crash,” showing the fragility of the post-apocalyptic web.

🌐 Random Node Explorer — Jump between random surviving nodes for endless chaos.

🕸️ Decentralized Simulation — Mimics a world where data lives in scattered nodes, not centralized servers.

💀 Cursed Aesthetic — Error pages, random bugs, and chaotic visuals celebrate the “beautifully broken” internet.

⚙️ Tech Stack
Component	Technology
Backend	Django (Python)
Database	SQLite
Frontend	HTML, CSS, Bootstrap, JavaScript
Hosting	Render (linked to GitHub)
🧠 How It Works

Users create “nodes” → each stored in SQLite.

When accessed, each node has a 33% chance of failure using random_fail() logic.

Broken pages show the “🚨 Connection Failed 🚨” screen — representing network collapse.

All content is dynamically rendered by Django templates.

🚀 Running Locally
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


Visit: http://127.0.0.1:8000/

☁️ Deployment on Render

Push project to GitHub.

Go to https://render.com
.

Click “New + Web Service” → Connect GitHub Repo.

Build Command:

pip install -r requirements.txt


Start Command:

gunicorn chaosnet.wsgi


Wait for deployment → your app will be live (e.g. https://chaosnet.onrender.com).

🏆 Built For

CODEPOCALYPSE — 48 Hours of Mayhem Hackathon
Hosted on Devpost x Maximally.in

👨‍💻 Author

Gerald Bwalya Mumba

Second-year Computer Science student @ Copperbelt University

Passionate about Blockchain, Web Development, and Digital Chaos

📸 Demo Ideas

Show:

Creating nodes

Random failures

Error pages

Terminal logs with runserver showing activity

🧬 License

Open Source — MIT License

💬 Tagline

“A tribute to chaos, code, and the beauty of things breaking perfectly.”