import streamlit as st
from datetime import date

st.title("Formulir Data Pengguna")

# Membuat form
with st.form("form_pengguna"):
    # Input teks untuk nama
    nama = st.text_input("Nama Lengkap")
    
    # Input angka untuk umur
    umur = st.number_input("Umur", min_value=0, max_value=100, step=1)
    
    # Input tanggal lahir
    tanggal_lahir = st.date_input("Tanggal Lahir", date(2000, 1, 1))
    
    # Input file (misalnya upload foto)
    foto = st.file_uploader("Upload Foto Profil", type=["jpg", "png"])
    
    # Tombol submit form
    submit = st.form_submit_button("Kirim")

# Bagian yang muncul setelah form dikirim
if submit:
    st.success("Data berhasil dikirim!")
    st.write("### Hasil Data:")
    st.write(f"**Nama:** {nama}")
    st.write(f"**Umur:** {umur}")
    st.write(f"**Tanggal Lahir:** {tanggal_lahir}")
    if foto is not None:
        st.image(foto, caption="Foto Profil", use_column_width=True)



st.title("Text Box")

# Creating Text box
name = st.text_input("Enter your Name")
st.write("Your Name is", name)


# Creating Text Area
input_text = st.text_area("Enter your Review")

# Printing entered text
st.write("""You entered: \n""", input_text)



# Create number input
st.number_input("Enter your Number")


# Create number input
num = st.number_input("Enter your Number", 0, 10, 5, 2)
st.write("Min. Value is 0, \nMax. value is 10")
st.write("Default Value is 5, \nStep Size value is 2")
st.write("Total value after adding Number entered with step value is:", num)


st.title("Time")

# Defining Time Function
st.time_input("Select Your Time")


st.title("Date")

# Defining Date Function
st.date_input("Select Date")

import datetime

st.title("Date")

# Defining Time Function
st.date_input(
    "Select Your Date",
    value=datetime.date(1989, 12, 25),
    min_value=datetime.date(1987, 1, 1),
    max_value=datetime.date(2005, 12, 1)
)


st.title("Select Color")
# Defining color picker
color_code = st.color_picker("Select your Color")
st.header(color_code)

import pandas as pd

st.title("CSV Data")

data_file = st.file_uploader("Upload CSV", type=["csv"])
details = st.button("Check Details")

if details:
    if data_file is not None:
        file_details = {
            "file_name": data_file.name,
            "file_type": data_file.type,
            "file_size": data_file.size
        }
        st.write(file_details)
        df = pd.read_csv(data_file)
        st.dataframe(df)
    else:
        st.write("No CSV File is Uploaded")


import streamlit as st

my_form = st.form(key='form')
a = my_form.text_input(label='Enter any text')
# Defining submit button
submit_button = my_form.form_submit_button(label='Submit')

st.write(a)




