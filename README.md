# Password Manager 🔑

A simple Python password manager app that lets you:
- Store usernames and passwords for different websites
- Search for saved credentials
- Generate new secure passwords

This project was built as part of an Udemy Python course exercise.

---

## 🚀 Features
- Add and save website login details (website, username, password)
- Search for existing credentials
- Random password generator
- Data stored locally in a JSON file (`data.json`)
- Simple Tkinter GUI

---

## 📂 Project Structure
```
password-manager/
├── README.md
├── main.py               (Main script with Tkinter GUI)
├── data.json             (Example data only — do not upload real passwords)
├── logo.png              (Logo used by the app)
├── LICENSE               (MIT license file)
└── .gitignore
```

---

## ⚙️ Installation & Usage
1) Clone this repository:
```bash
git clone https://github.com/nym63/password-manager.git
cd password-manager
```

2) Run the app:
```bash
python main.py
```    

The script now uses a main guard (`if __name__ == "__main__":`) so it can also be imported safely without auto-starting the GUI.

---

## 🗂️ Data file
- The app reads/writes a local JSON file called `data.json` with a structure like:
```
    {
      "example.com": {
        "email": "alice@example.com",
        "password": "S3cur3Pa55!"
      },
      "another-site.com": {
        "email": "bob@example.com",
        "password": "A0therStr0ng!"
      }
    }
```

- For demo purposes, `data.json` contains only sample data.
- Do not store real passwords in this repository.
- The app will create `data.json` automatically if it doesn't exist.

---

## 🧾 License
- This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

---

## 🙌 Credits
- Built as part of "100 Days of Code: The Complete Python Pro Bootcamp" course on Udemy.
