# Ubuntu Image Fetcher 🖼️🌍

> "I am because we are." — Ubuntu Philosophy  

A mindful Python program for respectfully fetching images from the web.  
This project demonstrates the use of **Python libraries (`requests`, `os`, `hashlib`)**, file management, error handling, and Ubuntu-inspired principles of **community, respect, and sharing**.

---

## ✨ Features
- ✅ **Fetch images** from URLs using the `requests` library  
- ✅ **Multiple URL support** (input several links at once)  
- ✅ **Community respect**: Graceful error handling for failed requests  
- ✅ **Safety checks**: Ensures files are actual images (via HTTP headers)  
- ✅ **Duplicate prevention**: Detects identical images using MD5 hash  
- ✅ **Organized storage**: Saves images to a `Fetched_Images/` directory  

---

## 📂 Project Structure
Ubuntu_Requests/
│
├── ubuntu_fetcher.py # Main Python script
├── Fetched_Images/ # Images will be saved here
└── README.md # Project documentation


---

## 🚀 Usage

### 1️⃣ Clone the repository
```bash
git clone https://github.com/YOUR-USERNAME/Ubuntu_Requests.git
cd Ubuntu_Requests


python3 ubuntu_fetcher.py

Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter one or more image URLs (separated by spaces): 
https://example.com/ubuntu1.jpg https://example.com/ubuntu2.jpg

✓ Successfully fetched: ubuntu1.jpg
✓ Image saved to Fetched_Images/ubuntu1.jpg
⚠ Duplicate skipped: https://example.com/ubuntu1.jpg
✓ Successfully fetched: ubuntu2.jpg
✓ Image saved to Fetched_Images/ubuntu2.jpg

Connection strengthened. Community enriched.
Try this image https://upload.wikimedia.org/wikipedia/commons/3/3f/Fronalpstock_big.jpg
