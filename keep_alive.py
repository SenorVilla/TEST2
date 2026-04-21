from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
  return "Use this link to keep the bot online 24/7 through UptimeRobot, if you dont know how to do this, join the Discord where I have linked all the tutorials. https://discord.gg/ggxMm5pqQu"

def run():
  app.run(host='0.0.0.0',port=8080)

def keep_alive():
  t = Thread(target=run)
  t.start()