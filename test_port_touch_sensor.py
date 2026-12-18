# pybricks blocks file:{"blocks":{"languageVersion":0,"blocks":[{"type":"blockGlobalSetup","id":"bjK,wS1MYO7aiYkFSwd{","x":199,"y":152,"deletable":false,"next":{"block":{"type":"variables_set_motor","id":"}/:!JT*X0fGVb.6mt:Im","fields":{"VAR":"motor"},"inputs":{"PORT":{"shadow":{"type":"blockParametersPort","id":"lv@E,y]kb6M=]0D~[9#R","fields":{"NAME":"A"}}},"POSITIVE_DIRECTION":{"shadow":{"type":"blockParametersDirection","id":"8{:5s`md5p4z6*|bE6oy","fields":{"SELECTION":"Direction.CLOCKWISE"}}}},"next":{"block":{"type":"variables_set_ev3_touch_sensor","id":"dkfkIf|{#zB3v,y:`C=S","fields":{"VAR":"touch sensor"},"inputs":{"PORT":{"shadow":{"type":"blockParametersSensorPort","id":"kb(En}GA|HDVRNNu`WN9","fields":{"NAME":"S1"}}}}}}}}},{"type":"blockGlobalStart","id":"3tJe|AWl0baN(wH9a$@.","x":174,"y":343,"deletable":false,"next":{"block":{"type":"blockPrint","id":"j,,T}?rBkaW$1v?olp4p","extraState":{"optionLevel":0},"inputs":{"TEXT0":{"shadow":{"type":"text","id":"!x5.0YiWya^`(y)yO5B8","fields":{"TEXT":"Hello, Pybricks!"}}}},"next":{"block":{"type":"blockFlowWhile","id":"/p|EeD=z},v5@hb#CN,|","fields":{"MODE":"WHILE"},"inputs":{"BOOL":{"shadow":{"type":"blockLogicTrue","id":"Zbvadwx~!Mc)atwGp{Zi"}},"DO":{"block":{"type":"blockFlowWhile","id":"c^GAU|z9n/?nQn$y18T7","fields":{"MODE":"WHILE"},"inputs":{"BOOL":{"shadow":{"type":"blockLogicTrue","id":"h7*[ynL[u_a1AtI5x)(("},"block":{"type":"blockSensorPressed","id":"),-/u34-I7yUxFc_1D,#","fields":{"METHOD":"SENSOR_PRESSED"},"inputs":{"VAR":{"shadow":{"type":"variables_get_touch_device","id":"b3],%YBTUYW!tT*(J;up","fields":{"VAR":"touch sensor"}}}}}},"DO":{"block":{"type":"blockMotorRun","id":"T$;Pux~k5Kbn]8|b@!{j","fields":{"METHOD":"MOTOR_RUN_FOR"},"inputs":{"VAR":{"shadow":{"type":"variables_get_motor_device","id":"%VyZ`Y$,T$30Nc)+T{H1","fields":{"VAR":"motor"}}},"VALUE0":{"shadow":{"type":"unit_angularVelocity","id":"nfGxA.!Q-VxoiG;j:NET","fields":{"VALUE0":5000}}},"ANGLE":{"shadow":{"type":"unit_angle","id":"%165vva`t/9A)I]zij)m","fields":{"VALUE0":360}}},"THEN":{"shadow":{"type":"parameters_stop_4","id":"X5L$Lnb?:q[^uFy$/q?J","fields":{"VALUE":"Stop.COAST"}}}}}}}}}}}}}}}]},"info":{"type":"pybricks","version":"3.0.0"},"workspaceOptions":{"scrollX":54,"scrollY":-108,"scale":0.897}}
from pybricks.ev3devices import Motor, TouchSensor
from pybricks.parameters import Direction, Port, Stop

# Set up.
motor = Motor(Port.A, Direction.CLOCKWISE)
touch_sensor = TouchSensor(Port.S1)


# The main program starts here.
print('Hello, Pybricks!')
while True:
    while touch_sensor.pressed():
        motor.run_angle(5000, 360, Stop.COAST)
