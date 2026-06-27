# Project 2: Enterprise Expense Tracker (Web Interface Edition)

An enterprise-grade financial ledger utility built to monitor capital transactions and categorize operational expenses using Python's high-integrity standard library architecture. This system provides a clean web-based command dashboard to manage transaction structures safely without requiring external third-party dependencies[cite: 1].

---

## 🚀 Key Architectural Features

* **Zero-Dependency Architecture:** Implements native `http.server`, `urllib.parse`, and `json` packages to maintain a zero-overhead system footprint[cite: 1].
* **Transactional State Integrity:** Implements input schema verification and price floating-point normalization rules to block corrupted capital inputs[cite: 1].
* **XSS Injection Protection:** Incorporates custom string sanitation logic (`html_escape`) on descriptions to defend the user viewport from layout injection threats[cite: 1].
* **Portfolio Port Isolation:** Configured out of the box to process traffic exclusively on Port `8081` to support concurrent execution alongside other stack tools[cite: 1].

---

## 🛠️ System Interface & Blueprint

The implementation architecture aligns closely with standard industrial three-phase workflows[cite: 1]:
1. **Phase 1 (Capture Engine):** Captures incoming POST requests, unpacks raw boundary streams, and isolates description, amount, and classification parameters[cite: 1].
2. **Phase 2 (Core State Logic):** Commits verified mutations safely into an in-memory database sequence while computing total capital sums[cite: 1].
3. **Phase 3 (Provisioning Pipeline):** Compiles financial transaction historical arrays into dynamic dashboard rows using a linear $O(N)$ accumulation algorithm[cite: 1].

---

## 💻 Installation & Local Execution

Follow these steps to deploy and run the ledger infrastructure locally:

### 1. Prerequisites
Verify you have Python 3.x configured on your system environment:
```bash
python --version
