from gpiozero import Device
from gpiozero.pins.lgpio import LGPIOFactory
from gpiozero import LED
from flask import Flask, render_template

Device.pin_factory = LGPIOFactory()

app = Flask(__name__)
led = LED(17)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/on")
def on():
    led.on()
    return "OK"

@app.route("/off")
def off():
    led.off()
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    