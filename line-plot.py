import streamlit as st
import matplotlib.pyplot as plt

months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
product_A_sales = [10,20,15,25,30,45,40,50,60,55,65,70] 
product_B_sales = [5,10,8,15,18,20,22,30,25,35,40,45]

#  Layout streamlit
st.title("Visualisasi Penjualan Produk")
st.sidebar.header("Pengaturan Grafik")
option = st.sidebar.selectbox("Pilih Tipe Visualisasi", ("Single Line Plot","Multiple & Customizations","Jenis Garis untuk Menunjukan Tren","Subplot"))

# Identitas kelompok
st.caption("Praktikum 3 - matplotlib Lice Chart")
st.markdown("""
Kelompok 30:
* Ahmad Fauzi Nugroho (0110222293)
* Kays Elhaq Rabbani (0110222218)
* Muhammad Al Faruq (0110122057)
""")

# Single Line Plot
def line_plot():
    fig, ax = plt.subplots()
    ax.plot(months, product_A_sales, label='Product A')
    ax.set_title('Penjualan Produk A per Bulan')
    ax.set_xlabel('Bulan')
    ax.set_ylabel('Jumlah Penjualan')
    st.pyplot(fig)

# Single Line Plot & Customizations
def customize_line_plot():
    fig, ax = plt.subplots()
    ax.plot(months, product_A_sales, label='Product A', color='blue', linestyle='--', marker='o')
    ax.plot(months, product_B_sales, label='Product B', color='red', linestyle='-', marker='x')

    ax.set_title('Penjualan Produk per Bulan')
    ax.set_xlabel('Bulan')
    ax.set_ylabel('Jumlah Penjualan')
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)


# Trend Line
def trend_line_plot():
    fig, ax = plt.subplots()
    ax.plot(months, product_A_sales, label='Product A Trend', color='blue', linestyle='--')
    ax.plot(months, product_B_sales, label='Product B Trend', color='red', linestyle='-')

    ax.set_title('Tren Penjualan Produk per Bulan')
    ax.set_xlabel('Bulan')
    ax.set_ylabel('Jumlah Penjualan')
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)


# data tambahan

# Subplot
def subplots():
    fig, axs = plt.subplots(2, 1, figsize=(10,8))
    # plot pertama untuk product A
    axs[0].plot(months, product_A_sales, label='Product A', color="blue", marker="o")
    axs[0].set_title('Penjualan Produk A per Bulan')
    axs[0].set_xlabel('Bulan')
    axs[0].set_ylabel('Jumlah Penjualan')
    axs[0].legend()
    axs[0].grid(True)

    # plot pertama untuk product B
    axs[1].plot(months, product_B_sales, label='Product B', color="red", marker="o")
    axs[1].set_title('Penjualan Produk B per Bulan')
    axs[1].set_xlabel('Bulan')
    axs[1].set_ylabel('Jumlah Penjualan')
    axs[1].legend()
    axs[1].grid(True)

    plt.tight_layout()
    st.pyplot(fig)

# Logika untuk menampilkan visualisasi sesuai menu
if option == "Single Line Plot":
    line_plot()
elif option == "Multiple & Customizations":
    customize_line_plot()
elif option == "Jenis Garis untuk Menunjukan Tren":
    trend_line_plot()
elif option == "Subplot":
    subplots()
