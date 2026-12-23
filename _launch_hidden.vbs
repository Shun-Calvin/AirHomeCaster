' Launch the app without a console window.
' Pythonw.exe breaks AirPlay audio SETUP on this machine (the second RTSP
' SETUP gets no reply), so run python.exe with its console hidden instead.
' Usage: wscript //nologo _launch_hidden.vbs "<python.exe>" "<script.py>"
Option Explicit

Dim sh, exe, script, cmd
If WScript.Arguments.Count < 2 Then
    WScript.Quit 1
End If

exe = WScript.Arguments(0)
script = WScript.Arguments(1)

Set sh = CreateObject("WScript.Shell")
cmd = """" & exe & """ """ & script & """"
' 0 = hidden window, False = do not wait
sh.Run cmd, 0, False
