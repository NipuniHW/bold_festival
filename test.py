import qi

# import connection

robot_ip = "172.20.10.3"
port = 9559

session = qi.Session()
session.connect("tcp://" + robot_ip + ":" + str(port))
tts = session.service("ALTextToSpeech")
tts.setLanguage("English")

sentences = {
    "yoga_1":   "Thank you, Niiipuniii. Hello, my name is Pepper. Hope you guys are enjoying the BOLD festival.",
    "yoga_2":   "Let's start with some yoga. Please follow my lead.",
    "yoga_4":   "Please take a deep breath and relax your body. Let's begin with some gentle stretches. Repeat what I do please.",
    "yoga_6":   "Thank you so much for following along. Now let's wrap up with a simple warm down dance.",
    "yoga_7":   "You all are awesome. Please take your seats.I hope you feel more relaxed and energized. thank you, Have a great day!"
}

# yoga_5 is a looping music session for the participants to follow along.

for name, text in sentences.items():
    tts.sayToFile(text, "/home/nao/{}.wav".format(name))