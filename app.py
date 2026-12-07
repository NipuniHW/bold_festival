import streamlit as st
from connection import Connection
import qi
from playsound import playsound
import os
import time
import os

# Package uuid from bold_festival/manifest.xml, the prefix of every behavior id
BEHAVIOR_PACKAGE = "bold_festival"

# Header
st.title('YOGA with Pepper')

# Connect once per robot address and reuse the session across Streamlit reruns.
@st.cache_resource
def get_session(ip, port):
    session = Connection().connect(ip, port)
    session.service("ALTextToSpeech").setParameter("speed", 85)
    return session

# Initialize the physical count to run the inital stand once.
if 'stand_count' not in  st.session_state:
    st.session_state.stand_count=0


# Initialize session state for the text input
if 'port_value' not in st.session_state:
    st.session_state.port_value = ""
if 'last_port_value' not in st.session_state:
    st.session_state.last_port_value = ""

def update_port():
    # Update the text input value based on the selected radio button
    if st.session_state.radio == 'Physical':
        st.session_state.last_port_value = st.session_state.port_value
        st.session_state.port_value = '9559'
    elif st.session_state.radio == 'Virtual':
        st.session_state.port_value = st.session_state.last_port_value

    
#UI selecting pepper mode
col_1, col_2, col_3 = st.columns([1.5,2.5,1])
with col_1:
    mode = st.radio(
        "Set the pepper mode 👉",
        options=["Virtual", "Physical"],
        key='radio',
        on_change=update_port
    )
with col_2:
    port = st.text_input("Port:", key='port_value', max_chars=5)

if not port:
    st.info("Enter the port to connect.")
    st.stop()

#getting the connection
ip=''
if(mode=="Virtual"):
    ip='127.0.0.1'
else:
    ip='172.20.10.3'
try:
    st.session_state.session = get_session(ip, port)
    # The robot rebooted or the network dropped
    if not st.session_state.session.isConnected():
        get_session.clear()
        st.session_state.session = get_session(ip, port)

    # Create a proxy to the AL services
    st.session_state.behavior_mng_service = st.session_state.session.service("ALBehaviorManager")
    st.session_state.tts_service = st.session_state.session.service("ALTextToSpeech")
except Exception as e:
    st.error("Could not connect to Pepper at {0}:{1}: {2}".format(ip, port, e))
    st.stop()

with col_3:
    st.write("")
    st.write("")
    if st.button("Stop Animation", type="primary"):  # Create the button
        st.session_state.behavior_mng_service.stopAllBehaviors()

# set the aldebaran image in physical robot
if(mode=="Physical"):
    if(st.session_state.stand_count==0):
        tabletService = st.session_state.session.service("ALTabletService")
        tabletService.showImage("https://lh7-us.googleusercontent.com/docsz/AD_4nXfJtrHluXnAqOKaCKUdys9z2Bq4X9DeQqhlRQLCBEAoCG0D1EBPCrP3s7PS3FjLks1-nlJwXgb4DyfyrZJ3_TixESl4DPpAc-9HFSUFru90zGfy1xjB0Y4V1WlisA84_NmL28Kj7DLg4vULv7Ne69J0fiJ1?key=kjxxw8M2y0vUZpf5IGI7aA")
        posture_service = st.session_state.session.service("ALRobotPosture")
        posture_service.goToPosture("StandInit", 1.0)
        st.session_state.stand_count+=1

# Play an animation
def animation(button_name,description,mode):

    st.session_state.behavior_mng_service .stopAllBehaviors()

    if button_name == "yoga_6":
        st.session_state.behavior_mng_service .startBehavior(BEHAVIOR_PACKAGE+"/"+button_name)
        if(mode=="Virtual"):
            music_path = os.path.join('wav', 'yoga.wav')
            if os.path.exists(music_path):
                playsound(music_path)
        elif(mode=="Physical"):
            # st.session_state.tts_service.say(description)
            music_path = os.path.join('wav', 'yoga.wav')
            if os.path.exists(music_path):
                playsound(music_path)
        return

    st.session_state.behavior_mng_service .startBehavior(BEHAVIOR_PACKAGE+"/"+button_name)
    
    if(mode=="Virtual"):        
        playsound('wav/'+button_name+'.wav')
    elif(mode=="Physical"):
        playsound('wav/'+button_name+'.wav')
        # st.session_state.tts_service.say(description)

def copy_audio_from_pepper_to_laptop():
    ip_address = '172.20.10.3'
    cwd=os.getcwd()
    file_path_on_pepper = "/home/nao/sharni/say.wav"
    file_path_on_laptop = cwd+"/wav/say.wav"
    print("Copy started.............................")
    os.system("sshpass -p 'nao' scp nao@{}:{} {}".format(ip_address, file_path_on_pepper, file_path_on_laptop))
    print("Copy finished ********************************")


# Scripts
scripts = {
    "Yoga": {
        "stand" :"",
        "yoga_1": "Thank you, Niiipuniii. Hello, my name is Pepper. Hope you guys are enjoying the BOLD festival.",
        "yoga_2": "Let's start with some yoga. Please follow my lead.",
        "yoga_3": "Please stand up.",
        "yoga_4": "Please take a deep breath and relax your body. Let's begin with some gentle stretches.",
        "yoga_5": "Follow along to the yoga pose loop with music.",
        "yoga_6": "",
        "yoga_7": "Thank you so much for following along. Now let's wrap up with a simple warm down dance.",
        "dance": "",
        "yoga_8": "You all are awesome. I hope you feel more relaxed and energized. thank you, Have a great day!"
    }
}

# Apply CSS to ensure buttons have the same width
st.markdown("""
    <style>
    .stButton button {
        width: 100%;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)


# with col_1:
    # Dropdown to select the script, defaulting to "Yoga"
selected_script = st.selectbox("Select a script", options=list(scripts.keys()), index=0)
    # Display buttons and descriptions based on the selected script
for button_name, description in scripts[selected_script].items():
    col1, col2 = st.columns([1.5, 3.5])  # Adjust the ratio as needed
    with col1:
            if st.button(button_name):  # Create the button
                st.write(f"{button_name} pressed")
                animation(button_name,description,mode)
    with col2:
            st.write(description)  # Display the description        

# Function to handle the say button logic
def process_say():
    txt = st.session_state.txt

    if mode == "Virtual":
        # Temporary session to the physical robot; the cached one stays open
        robot_session = Connection().connect('172.20.10.3', 9559)
        try:
            tts = robot_session.service("ALTextToSpeech")
            tts.setParameter("speed", 85)
            tts.sayToFile(txt, "/home/nao/sharni/say.wav")
            copy_audio_from_pepper_to_laptop()
            time.sleep(1)
        finally:
            robot_session.close()

    animation("say", txt, mode)
    


col9, col10 = st.columns([4, 1])   
with col9:
    st.text_input("Type the text to say:", key="txt", on_change=process_say)

with col10:
    st.write("")
    st.write("")

    if st.button("Say"):
        process_say()
    if st.session_state.txt:
        st.write(st.session_state.txt)