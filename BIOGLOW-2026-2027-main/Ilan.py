# -*- coding: utf-8 -*-




from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, ForceSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port
from pybricks.tools import wait, StopWatch, run_task, multitask
from pybricks.parameters import Icon, Color, Button, Direction
from robot import Robot,time_it,Stop, over_roll
ilan=Robot()


async def stop_all():
    """
    עוצר את כל המנועים
    """
    ilan.motor_front.stop()
    ilan.left_motor.stop()
    ilan.right_motor.stop()


async def ring():
    debug=True
    await ilan.drive_straight(55, 500)
    await ilan.wfb(debug)
    await ilan.run_front_motor(100, -120)
    await ilan.wfb(debug)
    await ilan.drive_straight(-4, 500)
    await ilan.turn_without_right_wheel(43, 150)
    await ilan.wfb(debug)
    await ilan.drive_straight(-10, 500)
    
    await ilan.run_front_motor(70, 30)
    await ilan.wfb(debug)
    await ilan.run_front_motor(-90, 500)
    await ilan.wfb(debug)
    await multitask(ilan.run_front_motor(-120, 400), ilan.drive_straight(-40, 500))

async def garden():
    debug=True
    await ilan.drive_straight(11.5, 500)
    await ilan.wfb(debug)
    await ilan.run_front_motor_fast(70, 0.3)
    await ilan.wfb(debug)
    await ilan.drive_straight(-1, 150)
    await ilan.wfb(debug)
    await ilan.run_front_motor_fast(-70, 0.5)
    await ilan.wfb(debug)
    await ilan.drive_straight(18.5, 500)
    await ilan.wfb(debug)
    await ilan.run_front_motor(80, 100)
    await wait(500)
    await ilan.drive_straight(-16, 500,True,False,False)
    await ilan.drive_straight(-2, 500)
    await ilan.drive_straight(2, 500)
    await ilan.wfb(debug)
    await ilan.run_front_motor(-130, -100)
    await ilan.wfb(debug)
    await ilan.drive_straight(-70, 1000)


async def nature():
    debug=False
    await ilan.drive_straight(80.5, 500)
    await ilan.wfb(debug)
    await ilan.turn(84.5, 150)
    await ilan.wfb(debug)
    await ilan.drive_straight_with_pid_old(4.5, 20)
    await ilan.wfb(debug)
    await ilan.run_front_motor(-500, -90)
    await ilan.wfb(debug)
    await ilan.run_front_motor(500, 90)
    await ilan.wfb(debug)
    await ilan.drive_straight(-42.75, 500)
    debug=True
    await ilan.wfb(debug)
    await ilan.turn(-37, 150)
    await ilan.wfb(debug)
    await ilan.run_front_motor(-500, -50)
    await ilan.wfb(debug)
    await ilan.drive_straight(35, 350)


    # async def pigs():
    
async def tree():
    debug=False
    # יוצא מהבית
    await ilan.drive_straight(-40, 500)
    await ilan.wfb(debug)
    await ilan.turn(47, 150)
    await ilan.wfb(debug)
    await ilan.drive_straight(-35, 500)
    await ilan.wfb(debug)
    await ilan.turn(-39, 150)
    await ilan.wfb(debug)
    await ilan.drive_straight(-21, 400 ,True,True,False)
    await ilan.wfb(debug)
    # מרים את הזרוע ומבצע את הפעולה
    await ilan.drive_straight(10, 500,True,False,False)
    await ilan.wfb(debug)

    await ilan.drive_straight(-10, 750,True,False,False)
#  חוזר לבית
    await ilan.drive_straight(15, 500)
    await ilan.wfb(debug)
    await ilan.turn(42, 150)
    await ilan.wfb(debug)
    await ilan.drive_straight(78, 500,True,False,False)


# async def mapog():
#     debug=False
#     for _ in range(2):
#         await ilan.drive_straight(15,40)
#         await ilan.wfb(debug)
#         await ilan.drive_straight(-5,30)
# async def seeds():
#     debug=True
#     await ilan.drive_straight(3,100)

async def biologia():
    debug=True
    await ilan.drive_straight(-35, 350,True,False,True)
    await wait(500)
    await ilan.drive_straight(50, 500)

async def monkeys():
    debug=False
    await ilan.drive_straight(35, 500)
    await ilan.wfb(debug)
    await ilan.run_front_motor_fast(100, 0.3)
    await ilan.wfb(debug)
    await ilan.drive_straight(-50, 100)


detected_color_icons = {
    # מגדיר אייקון לכל צבע

    Color.BLUE: Icon.TRIANGLE_LEFT,
    Color.YELLOW: Icon.SAD,
    Color.WHITE: Icon.CLOCKWISE,
    Color.RED: Icon.TRIANGLE_LEFT,
    Color.GRAY: Icon.HAPPY,
    Color.BLACK: Icon.HEART,
    Color.GREEN: Icon.TRUE, 
}   


colors_actions={

    # מבצע פעולות לפי צבע וכפתור 



    Color.BLUE:{
        
    },
    Color.YELLOW:{
        Button.BLUETOOTH: nature,
        # Button.LEFT: seeds,
        Button.RIGHT: monkeys,
    },
    Color.WHITE:{
        Button.BLUETOOTH: garden,
        Button.RIGHT: tree,
        Button.LEFT: ring,
    },  
    Color.RED:{
        
    },
    Color.GRAY:{
        
    },
    Color.BLACK:{
        Button.BLUETOOTH: biologia,

    },
    Color.GREEN: {
        # Button.BLUETOOTH: mapog
    }
}
    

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
        await ilan.hub.speaker.play_notes([("C5", 100)], 100)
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
