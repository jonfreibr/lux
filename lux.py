"""
Program :   Lux Estimator
Author  :   Jon Freivald <jfreivald@brmedical.com>
        :   Copyright © Blue Ridge Medical Center, 2026. All Rights Reserved.
        :   License: GNU AGPL Version 3 
Date    :   2026-06-11
Purpose :   To calculate estimated Lux from ISO, F-Stop Number, and Shutter Speed.
        :   Version change log at EoF.
"""

import PySimpleGUI as sg

progver = "0.1"

def calc_lux():
    sg.theme("Kayak")
    layout = [
        [sg.Text("Lux calculator")],
        [sg.Text("ISO:"), sg.Input('100', size=8, key='-ISO-')],
        [sg.Text("FNo:"), sg.Input('8', size=8, key='-FNO-')],
        [sg.Text("Shutter - 1/"), sg.Input('60', size=8, key='-SSF-')],
        [sg.Text("Shutter (Seconds):"), sg.Input('', size=8, key='-SSS-')],
        [sg.Button("Calc")]
    ]

    window = sg.Window(f'LuxCalc, version {progver}', layout, finalize=True)

    while True:
        event, values = window.read()

        if event == sg.WINDOW_CLOSED:
            window.close()
            break
        elif event == "Calc":
            f_squared = float(values["-FNO-"])**2
            const = 330
            iso = float(values["-ISO-"])
            if values["-SSS-"]:
                shutter = float(values["-SSS-"])
            elif values["-SSF-"]:
                shutter = float(1/int(values["-SSF-"]))
            lux = (f_squared*const)/(shutter*iso)
            sg.Popup("Result", f"{int(lux)} lux")

if __name__ == "__main__":
    calc_lux()

"""
Change Log:

v 0.1   :   260611  :   Initial version
"""