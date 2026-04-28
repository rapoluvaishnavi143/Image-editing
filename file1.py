import streamlit as st
import cv2

st.title("Machine Learning")
st.write("hello World")

st.write("Deep Learning")
# a = st.number_input("Enter a number")
img = cv2.imread("butterfly image.jpg")
st.image(img)
st.write("Resize it")
Height = st.slider("select the Height",100,500)
Weidth = st.slider("select the weidth",100,500)
img1 = cv2.resize(img,(Weidth,Height))
st.image(img1)
st.image("butterfly image.jpg")

