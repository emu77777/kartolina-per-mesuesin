import streamlit as st
st.set_page_config(page_title="Kartoline per 7 Mars")
st.subheader("Nje kartoline per ju")
urimi_per_mesuesit={
    "Xheni":"Ju falendererojme per dijet qe na jepni ne teknologji",
    "Yllka":"Ju falendererojme per dijet qe na jepni ne biologji",
    "Gladiola":"Ju falendererojme per dijet qe na jepni ne anglisht",
    "Luiza":"Ju falendererojme per dijet qe na jepni ne matematike",
    
}

emri=st.text_input("vendosni emrin tuaj: ")
if st.button("Shfaq urimin"):
    if not emri:
        st.warning("Ju lutem plotesoni emrin tuaj")
    elif emri not in urim_per_mesuesit:
            st.error("ky mesues nuk punon ne shkollen 22 Tetori" )
    else:
        urimi_personal=urim_per_mesuesit[emri]
        st.markdown(f"""
        <div style="
            text-align:center;
            background: linear-gradient(135 deg
                 #d4edda, #e6f7e6);
            padding:20px;
            border-radius:20px:
            border:3px solid #28a745;
            font-size:20px;
            box-shadow:0 6px 15px rgba(0,0,0,0.15);
            ">
            
            <h4>GEZUAR FESTEN!</h4> <br>
            <p> {urim personal} </p> <br>
            <p>Me dashuri nga klubi i kodimit</p>
            <p>Shkolla 22 tetori </p>
            </div>
            """,unsafe_allow_html=True)


