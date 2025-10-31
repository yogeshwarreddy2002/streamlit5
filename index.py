import streamlit as st
st.title("💾 Download that captured image")
st.write("You can download the image you captured using the button below.")
f=st.sidebar.title("Camera Input Mode")
with f:
      f.subheader("Capture an image using your camera")
      f.radio("Select your camera input mode:", ("Front Camera"))
    #   with k:
    #    if "front camera":
    #      k.write("Using Front Camera")
    #    else:
    #      k.write("Using Back Camera")     
img = st.camera_input("Take a picture")
if img:
    h=open("captured_image.png","rb")
    v=h.read()
    st.download_button(
        label="Download image",
        data=v,
        file_name="captured_image.png",
        mime="image/png"
    )
