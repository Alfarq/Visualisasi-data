
import streamlit as st

st.title('Expanders')
# Defining Expanders
with st.expander("Streamlit with Python"):
    st.write("Develop ML Applications in Minutes!!!!!")



import streamlit as st
import numpy as np

st.title("Container")
with st.container():
    st.write("Element Inside Container")

    # Defining Chart Element
    st.line_chart(np.random.randn(40, 4))

st.write("Element Outside Container")



import streamlit as st
import numpy as np

st.title("Out of Order Container")

# Defining Containers
container_one = st.container()

container_one.write("Element One Inside Container")
st.write("Element Outside Container")

# Now insert few more elements in the container_one
container_one.write("Element Two Inside Container")
container_one.line_chart(np.random.randn(40, 4))



import streamlit as st
import time

# Empty Container
with st.empty():
    for seconds in range(5):
        st.write(f"⏳ {seconds} seconds have passed")
        time.sleep(1)
st.write("✔ Times up!")

