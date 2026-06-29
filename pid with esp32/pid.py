from hcsr04 import HCSR04
from machine import Pin, PWM
import time

# חיישן
sensor = HCSR04(22, 17)
in1 = Pin(4, Pin.OUT)
in2 = Pin(16, Pin.OUT)
ena = PWM(Pin(2))
ena.freq(1000)
# in1_pin = 16
# in2_pin = 4
# ena_pin = 2
# מנוע
motor = PWM(Pin(2))
motor.freq(1000)
in1.value(0)
in2.value(1)
  
# PID פרמטרים
Kp = 40
Ki = 0.2
Kd = 5

setpoint = 20  # מרחק רצוי (ס"מ)

integral = 0
previous_error = 0

def pid_control(distance):
    global integral, previous_error

    error =  distance-setpoint
    integral=max(-100,min(100,integral))
    integral += error
    derivative = error - previous_error
    
    output = Kp*error + Ki*integral + Kd*derivative

    previous_error = error

    # הגבלת PWM
    if output < 0:
        output = 0
    if output > 1023:
        output = 1023

    return int(output)


while True:
    try:
        d = sensor.distance_cm()
#        pwm_value = 500
        pwm_value = pid_control(d)

        motor.duty(pwm_value)
 #       motor.duty(500)  
        print("Distance: {:.1f} cm | PWM: {}".format(d, pwm_value))

    except:
        print("Sensor error")

    time.sleep(0.1)
