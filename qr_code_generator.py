import qrcode as pyqr
import streamlit as st
import io


st.title("QR Code Generator")
st.write("Enter the text or URL for which you want to generate a QR code:")
user_input = st.text_input("Input:")
st.write("Select the size of the QR code:")
size = st.slider("Size:", min_value=1, max_value=10, value=5)

if st.button("Generate QR Code"):
    if user_input:
        qr = pyqr.QRCode(
            version=1,
            error_correction=pyqr.constants.ERROR_CORRECT_L,
            box_size=size,
            border=4,
        )
        qr.add_data(user_input)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        byteimg = io.BytesIO()
        img.save(byteimg, format="PNG")
        st.image(byteimg, caption="Generated QR Code")
        st.download_button(
            label="Download QR Code",
            data=byteimg.getvalue(),
            file_name="qr_code.png",
            mime="image/png"
        )
    else:
        st.warning("Please enter some text or URL to generate a QR code.")

