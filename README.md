# Network Traffic Analyzer (Benign vs Malicious)

🔗 **Live Demo:** https://netwoktrafficanalyzer.streamlit.app/

This project is a Machine Learning–based Network Traffic Analyzer that classifies traffic as **Benign** or **Malicious** using a **Random Forest classifier**. Based on the classification result, it also decides whether **VPN access should be Granted or Denied**.

The system follows the methodology described in our IEEE paper and demonstrates a hybrid approach using both **rule-based logic** (for ARP) and **ML-based classification**.

---

## Features

- Classifies traffic as **Benign / Malicious**
- VPN access control (Granted / Denied)
- Random Forest–based ML model
- Feature engineering (IP interaction, packet size binning)
- Scaled and encoded inputs
- Web UI using Streamlit
- Live public demo

---

## Rule Used (From IEEE Paper)

- **ARP traffic is always considered Benign**
- If traffic is **Malicious → VPN Denied**
- If traffic is **Benign → VPN Granted**

---

## Input Fields

- Source IP
- Destination IP
- Protocol (ARP, TCP, UDP, etc.)
- Packet Length

---

## Example Test Cases

### Test Case 1 (Benign)
source IP: 192.168.1.1
Destination IP: 192.168.1.2
Protocol: ARP
Packet Size: 60

### Test Case 1 (Malicious)
source IP: 8.8.8.8
Destination IP: 1.1.1.1
Protocol: TCP
Packet Size: 1500
