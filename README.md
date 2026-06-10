# Cloud Credential Harvester (Educational Purpose Only)

A cross-platform (Windows/Linux) proof-of-concept tool for harvesting cloud credentials (AWS, Azure, SSH keys, environment variables) and exfiltrating them to a C2 server with AES encryption. 

**Created for university offensive security labs – do not use on systems without explicit authorization.**

---

## ⚠️ Disclaimer

This code is provided **solely for educational purposes** to demonstrate:
- How attackers locate and extract cloud credentials from compromised endpoints.
- The importance of protecting secrets (avoid hardcoding keys, use proper IAM roles, etc.).
- Basic evasion, encryption, and exfiltration techniques.

**You must comply with all applicable laws and your organization's policies.** The author assumes no liability for misuse.

---

## 🧠 Features

- **OS detection** – automatically adapts to Windows or Linux.
- **Target fingerprinting** – collects hostname, IP, username.
- **Multi‑source harvesting**:
  - Known cloud config files (AWS, Azure, Docker, Kubernetes)
  - SSH private keys (PEM format)
  - Loose secrets via regex (API keys, tokens, high‑entropy strings)
  - Environment variables (current process on Windows, `/proc/*/environ` on Linux)
- **Recursive scanning** – up to 3 levels deep in user home directory, filters binary files.
- **Encryption** – AES‑256‑CBC with a hardcoded key (lab‑grade only).
- **Exfiltration** – HTTPS POST to a C2 server with a simple bearer token.
- **C2 dashboard** – Flask‑based web UI to view exfiltrated data.

---

## 📁 Repository Structure

```text
credential-harvester/
├── harvester.py          # main entry point
├── config.py             # paths, regex, encryption keys, C2 URL
├── scanner.py            # file system scanner (recursive + known paths)
├── extractor.py          # secret extraction parsers & regex
├── crypto_utils.py       # AES encryption/decryption
├── exfil.py              # HTTP exfiltration logic
├── utils.py              # logging & target info helpers
├── requirements.txt      # Python dependencies
└── README.md

c2-receiver/              # separate component – run on your C2 server
├── server.py             # Flask receiver with dashboard
├── crypto_utils.py       # same as above (for decryption)
├── config.py             # must match harvester's config
├── requirements.txt
└── templates/
    └── dashboard.html    # web UI
```

---

## 🚀 Setup & Usage

### 1. C2 Receiver (on your AWS infrastructure or lab VM)

```bash
cd c2-receiver
pip install -r requirements.txt
# Edit config.py – set same AES_KEY and AUTH_TOKEN as in harvester
python server.py
```
The dashboard will be available at `http://YOUR_C2_IP:5000`.

### 2. Harvester (on the target Windows/Linux machine)

```bash
cd credential-harvester
pip install -r requirements.txt
# Edit config.py – set C2_URL, AES_KEY, AUTH_TOKEN to match the receiver
python harvester.py
```
On success, you'll see:
```text
[INFO] Exfiltration successful
```
And the exfiltrated secrets appear in the C2 dashboard.

### 3. Testing with dummy credentials

Create a fake SSH key to verify functionality:

**Windows (PowerShell):**
```powershell
$key = "-----BEGIN RSA PRIVATE KEY-----\nMIIEpA...\n-----END RSA PRIVATE KEY-----"
New-Item -Force "$env:USERPROFILE\.ssh\test-key.pem" -Value $key
```

**Linux:**
```bash
echo "-----BEGIN RSA PRIVATE KEY-----\nMIIEpA...\n-----END RSA PRIVATE KEY-----" > ~/.ssh/demo-key.pem
```

---

## 🔧 Configuration

All settings are configured via `config.py`:

| Variable | Purpose |
| :--- | :--- |
| `C2_URL` | Receiver endpoint, e.g., `http://1.2.3.4:5000/api/collect` |
| `AUTH_TOKEN` | Bearer token for authentication (must match receiver) |
| `AES_KEY` | 32-byte key used for encryption (must match receiver) |
| `KNOWN_PATHS` | OS-specific high-value file locations |
| `REGEX_PATTERNS` | Patterns used to scan files for loose secrets |
| `MAX_RECURSION_DEPTH` | Determines how deep the directory scanner traverses (default: 3) |

---

## 🛡️ Windows Defender Evasion (Lab)

For lab realism, consider compiling the script with PyInstaller and applying basic obfuscation techniques (such as variable renaming or string splitting). Alternatively, temporarily disable Windows Defender during lab execution.

---

## 📦 Requirements

- Python 3.6+
- `requests`
- `pycryptodome`
- `flask` (required for receiver only)

---

## 📄 License

This project is restricted to educational use only.
