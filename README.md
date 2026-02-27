<div align="center">

# 📊 FastAPI Google Sheets Integration

A robust, blazing-fast API built with FastAPI that seamlessly connects with Google Sheets. Read, append, update, and clear spreadsheet data as easily as making a RESTful API request.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Google API](https://img.shields.io/badge/Google_API-Sheets-F4B400.svg?logo=google)](https://developers.google.com/sheets/api)

[Features](#-features) • [Quick Start](#-quick-start) • [API Endpoints](#-api-endpoints) • [Project Structure](#-project-structure)

</div>

---

## ✨ Features

- ⚡️ **High Performance**: Built on top of FastAPI for lightning-fast request handling.
- 🔐 **Secure Auth**: Uses Google Service Accounts for headless, secure authentication.
- 📖 **Interactive Docs**: Automatic, interactive API documentation provided by Swagger UI.
- 🔧 **Full CRUD Support**: Easily Read, Append, Update, and Clear ranges in your spreadsheets.
- 🛡️ **Error Handling**: Comprehensive Pydantic schema validation and error responses.

## 🛠️ Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- `pip` package manager

You will also need:
- A Google Cloud Platform (GCP) account.
- A Google Service Account with **Google Sheets API** enabled.

---

## 🚀 Quick Start

Follow these simple steps to get the project up and running locally.

### 1. Google Cloud Console Setup
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project or select an existing one.
3. Navigate to **APIs & Services > Library** and enable the **Google Sheets API**.
4. Go to **APIs & Services > Credentials** -> **Create Credentials** -> **Service Account**.
5. Give the service account a name and click **Create and Continue**.
6. Set the role to **Editor**.
7. Once created, click on the newly created service account email.
8. Go to the **Keys** tab -> **Add Key** -> **Create new key**.
9. Select **JSON** and download the file.
10. Rename the downloaded file to `credentials.json` and place it in the root directory of this project.

### 2. Share Your Google Sheet
1. Open the Google Sheet you want this API to interact with.
2. Click the **Share** button in the top right corner.
3. Paste the email address of the service account you created (it looks like `your-bot@your-project.iam.gserviceaccount.com`).
4. Ensure it has **Editor** permissions.

### 3. Environment Configuration
1. Create a `.env` file in the root directory (if not exists).
2. Grab the `SPREADSHEET_ID` from your spreadsheet's URL. For example:
   `https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit`
3. Add the ID to the `.env` file:
   ```env
   SPREADSHEET_ID=your_spreadsheet_id_here
   ```

### 4. Installation
```bash
# Clone the repository (if you haven't already)
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

# Install the required dependencies
pip install -r requirements.txt
```

### 5. Running the Application
Start the development server using:
```bash
uvicorn main:app --reload
# OR simply run:
python main.py
```

🌟 **Boom! Your API is alive at** `http://localhost:8000`

---

## 🌐 API Endpoints

Once the application is running, you can interact with the API via the automatic docs at `http://localhost:8000/docs` or `http://localhost:8000/redoc`.

| Method | Endpoint | Description | Request Body Example |
|---|---|---|---|
| **GET** | `/` | API Healthcheck & Welome Msg | None |
| **GET** | `/metadata` | Get Spreadsheet metadata (title, tabs) | *(Optional query param)* `spreadsheet_id` |
| **GET** | `/read/{range_name}` | Read data from a given range | e.g. `/read/Sheet1!A1:B10` |
| **POST** | `/append` | Append a row of data | `{"range": "Sheet1!A1", "values": ["Hello", 123]}` |
| **PUT** | `/update` | Update a specific range | `{"range": "Sheet1!A1:B2", "values": [["A","B"],["C","D"]]}` |
| **DELETE** | `/clear/{range_name}` | Clear data in a given range | e.g. `/clear/Sheet1!A1:D10` |

---

## 📂 Project Structure

```text
.
├── main.py               # Application entry point & API endpoints
├── sheets_service.py     # Google Sheets core interactions & logic
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (not tracked by Git)
├── .gitignore            # Git exclusion rules
└── credentials.json      # 🚨 Google Service Account key (KEEP SECRET!)
```

## 🤝 Contributing
Contributions, issues, and feature requests are always welcome! Feel free to check the [issues page](../../issues).

## 📝 License
This project is open-source and free to use.
