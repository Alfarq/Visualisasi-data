# import library
import streamlit as st

#text element
#header - untuk membuat header
# st.header("Ini Header")
# st.subheader("Ini Sub Header")
# st.text("Ini text biasa")
# st.markdown("**Ini teks bold** dan *ini teks italic*")
# st.markdown("""
# - ini list strip
# 1. ini list numbering
# * ini list bullet
# """)
# st.caption("Ini caption")
# st.title("Ini Judul")

st.title("Praktikum Streamlit")
st.subheader("Bagian 1 - Text Element")
st.markdown("""
1. Muhammad Al Faruq - 0110122057
1. Kays Elhaq Rabbani - 0110222218
1. Ahmad Fauzi Nugroho - 0110222293
""")

#bagian 2: Menampilkan rumus (LaTex)
st.latex(r''' \cos^2\theta = 1 - 2\sin^2\theta''') #rumus trigonometri
st.latex(''' (a+b)^2 = a^2 + b^2 + 2ab ''') #rumus kuadrat binominal

#bagian 3: Menampilkan Kode Program
st.header("Displaying Code")
st.subheader("Python Code")

#simpan ke variable
code = '''
def hello():
    print("Hello, Streamlit!")
'''

#untuk menampilkan format kode yg rapih
st.code(code, language='python')

st.subheader("java Code")
st.code("""
    public class GFG {
        pusblic static void main(String arg[]){
            System.out.printInt("Hello World!");
        }
    }
""",  language='java')
# Fungsi st.code bisa digunakan untuk bahasa pemrograman lain seperti Java, JavaScript, C++, HTML, dll

st.subheader("JavaScript Code")
st.code("""
    <p id="demo"></p>
    <script>
        try{
            addalert("Welcome giest!); //kesalahan ketik (addalert) sengaja dibuat untuk menimbulkan error
        }
        catch(err){
            document.getElementById("demo").innerHTML = err.messege;//menampilkan pesan error di element HTML dengan id 'demo'
        }
    </script>
""", language='javascript')

#kode ini menunjukan contoh bagaimana menanggapi error