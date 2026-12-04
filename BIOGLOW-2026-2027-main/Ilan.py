from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, ForceSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port
from pybricks.tools import wait, StopWatch, run_task, multitask
from pybricks.parameters import Icon, Color, Button, Direction
from robot import Robot,time_it,Stop, over_roll
ilan=Robot()



# detected_color_icons= {
    
#     # מגדיר אייקון לכל צבע

#     Color.BLUE: Icon.TRIANGLE_LEFT,
#     Color.YELLOW: Icon.SAD,
#     Color.WHITE: Icon.PAUSE,
#     Color.RED: Icon.TRIANGLE_LEFT,
#     Color.GRAY: Icon.HAPPY,
#     Color.BLACK: Icon.HEART,
# }


# colors_actions={

#     # מבצע פעולות לפי צבע וכפתור 



#     Color.BLUE:{
        
#     },
#     Color.YELLOW:{
        
#     },
#     Color.WHITE:{
        
#     },
#     Color.RED:{
        
#     },
#     Color.GRAY:{
        
#     },
#     Color.BLACK:{
        
#     }
# }
    

async def detect_color_and_run():
    """
    בודק את הצבע הנוכחי ומפעיל את השיטה בהתאם
    """
    print("Starting color detection...")
    await ilan.buttery_status()     

    buttery_status_timer = StopWatch() 
    while True:
        if buttery_status_timer.time()> 10000:
            await ilan.buttery_status()
            buttery_status_timer.reset()
        try:
            detected_color = await ilan.color_sensor.color()
            ilan.hub.display.icon(detected_color_icons.get(detected_color, Icon.FALSE))

            if detected_color in colors_actions:
                actions = colors_actions[detected_color]
                for button, action in actions.items():
                    if button in ilan.hub.buttons.pressed():
                        await multitask(action(), stop_if_dressing_removed(), race=True)
        except Exception as e:
            print(f"Error in detect_color_and_run loop: {e}")
            await wait(100)


async def stop_if_dressing_removed():
    """
    פונקציה שעוצרת את כל המנועים כשההלבשה מוסרת
    """
    while await ilan.color_sensor.color() != Color.NONE:
        await wait(100)
    for _ in range(3):
        await ilan.hub.speaker.beep()   
        await wait(100)
         
        
async def monitor_roll():
    roll_exceeded = False
    while True:
        try:
            pitch, roll = ilan.hub.imu.tilt()
            if abs(roll) > 50:
                if not roll_exceeded:
                    print(f"Roll exceeded: {roll}")
                    roll_exceeded = True
                    await stop_all()
                return  # יציאה מהלולאה -> הפונקציה מסתיימת
            else:
                roll_exceeded = False
        except Exception as e:
            print("Error in monitor_roll:", e)
        await wait(50)



# Start the program
run_task(detect_color_and_run())
