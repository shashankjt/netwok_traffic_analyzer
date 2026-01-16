import streamlit as st
import joblib
import pandas as pd
import numpy as np

st.set_page_config(page_title="Network Traffic Analyzer", layout="centered")

st.title("Network Traffic Analyzer")
st.write("Benign vs Malicious Traffic Classification with VPN Access Control")

model = joblib.load("rf_model.pkl")
scaler = joblib.load("scaler.pkl")
le_src = joblib.load("source_encoder.pkl")
le_dst = joblib.load("destination_encoder.pkl")
le_proto = joblib.load("protocol_encoder.pkl")

def safe_transform(encoder, value):
    if value in encoder.classes_:
        return encoder.transform([value])[0]
    else:
        return np.random.randint(0, len(encoder.classes_))

def classify_packet(source, destination, protocol, length):
    protocol = protocol.upper()

    # IEEE rule: ARP is benign
    if protocol == "ARP":
        return "Benign", "Granted"

    source_enc = safe_transform(le_src, source)
    destination_enc = safe_transform(le_dst, destination)
    protocol_enc = safe_transform(le_proto, protocol)

    interaction = source_enc * destination_enc

    scaled = scaler.transform([[length, interaction]])

    if length <= 64:
        length_cat = 1
    elif length <= 512:
        length_cat = 2
    else:
        length_cat = 3

    X = pd.DataFrame([[source_enc, destination_enc, protocol_enc,
                       scaled[0][0], scaled[0][1], length_cat]],
                     columns=['Source','Destination','Protocol','Length',
                              'Src_Dst_Interaction','Length_Category'])

    pred = model.predict(X)[0]

    if pred == 0:
        return "Benign", "Granted"
    else:
        return "Malicious", "Denied"

source = st.text_input("Source IP")
destination = st.text_input("Destination IP")
protocol = st.text_input("Protocol (ARP/TCP/UDP/etc)")
length = st.number_input("Packet Length", min_value=1)

if st.button("Submit"):
    traffic, vpn = classify_packet(source, destination, protocol, length)
    st.success(f"Traffic Type: {traffic}")
    st.info(f"VPN Access: {vpn}")
