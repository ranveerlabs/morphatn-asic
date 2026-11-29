from machine import Pin
from time import sleep_ms

start=Pin(2,Pin.OUT, value=0)
rst_n=Pin(3,Pin.OUT,value=0)
done=Pin(4,Pin.IN)
results=[Pin(gp,Pin.IN) for gp in range(5,15)]

query=3
key=-2

flag=False

def on_done(pin):
    global flag
    flag=True

done.irq(handler=on_done, trigger=Pin.IRQ_RISING)

sleep_ms(1)
rst_n.value(1)
sleep_ms(1)
start.value(1)
sleep_ms(1)
start.value(0)
sleep_ms(1)
done.irq(handler=None)

if flag:
    raw=0
    for bit,pin in enumerate(results):
        raw |= pin.value() << bit

    actual=raw-1024 if raw & 512 else raw
    if actual==4*query*key:
        print('good')
else:
    print('bad')
