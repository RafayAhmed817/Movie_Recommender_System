Movie Recommender: Windows pe chalana aur GitHub pe push karna
Pehle ye install hona chahiye (sirf ek dafa)
Python 3.10 ya naya: https://www.python.org/downloads/ . Install karte waqt "Add python.exe to PATH" wala box zaroor tick karein.
VS Code: https://code.visualstudio.com/ . Phir VS Code mein Extensions (Ctrl+Shift+X) se Python aur Jupyter extensions install karein.
Git: https://git-scm.com/download/win (sab default options theek hain).
GitHub account: https://github.com
Check karne ke liye naya terminal kholein aur ye chalayein:

python --version
git --version
Step 1: Project ko VS Code mein kholna
movie-recommender-system.zip download karein.
Zip pe right-click karein, Extract All, aur kisi simple jagah extract karein, jaise C:\Projects\.
VS Code kholein, File > Open Folder, aur movie-recommender-system folder select karein (wo folder jisme app.py hai).
Agar "Do you trust the authors" pooche to Yes, I trust karein.
Step 2: Virtual environment aur libraries
VS Code mein terminal kholein: Terminal > New Terminal (ya Ctrl + `). Phir ye commands ek ek karke chalayein:

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
Activate hone ke baad terminal line ke shuru mein (venv) likha aayega.

Agar activate pe "running scripts is disabled on this system" error aaye to ye ek dafa chalayein, phir dobara activate karein:

Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
Step 3: Project chalana
streamlit run app.py
Browser khud khul jayega (http://localhost:8501). Pehli dafa 10 se 20 second lagte hain kyun ke model ban raha hota hai. Movie select karein aur Recommend dabayein. Band karne ke liye terminal mein Ctrl + C.

Terminal mein jaldi test karna ho to: python recommender.py

Notebook dekhna ho to notebooks/movie_recommender_system.ipynb kholein, upar right corner se kernel mein venv select karein, aur Run All dabayein.

Step 4: GitHub pe push karna
4a. GitHub pe khali repo banayein

https://github.com/new kholein.
Repository name: movie-recommender-system
Public rakhein (LinkedIn pe dikhana hai).
README, .gitignore ya license wale boxes tick na karein (ye files pehle se project mein hain).
Create repository dabayein.
4b. VS Code terminal mein (project folder ke andar) ye chalayein

Pehli dafa Git ko apna naam aur email batayein (apni details daalein):

git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
Phir:

git init
git add .
git commit -m "Initial commit: movie recommender system"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/movie-recommender-system.git
git push -u origin main
YOUR-USERNAME ki jagah apna GitHub username likhein. Push pe browser mein GitHub sign-in khulega, wahan login karke Authorize kar dein.

venv folder aur .pkl files .gitignore ki wajah se upload nahi hongi, ye sahi hai.

4c. Baad mein koi change karein to

git add .
git commit -m "Describe what you changed"
git push
LinkedIn ke liye chhoti tips
GitHub repo page pe right side About ke gear icon se ek line description aur topics daalein: machine-learning, recommender-system, python, streamlit, nlp.
App ka ek screenshot ya chhoti screen recording LinkedIn post mein lagayein, wo repo link se zyada attention leti hai.
Agle step mein app ko free mein Streamlit Community Cloud (https://share.streamlit.io) pe deploy kar sakte hain, phir log live link pe khud try kar sakenge.