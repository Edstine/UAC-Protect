import pkg_resources
import subprocess
import time
import os
import sys
from pystyle import *

# -------------------------------------------------

required = {"pystyle", "nuitka"}
installed = {pkg.key for pkg in pkg_resources.working_set}

missing = required - installed

if missing:
    print()
    print(Colorate.Horizontal(Colors.purple_to_blue, f"     [+] Installation des modules manquants : {missing}"))
    subprocess.check_call([sys.executable, "-m", "pip", "install", *missing])

# -------------------------------------------------

def cls():
    linux = "clear"
    windows = "cls"
    os.system([linux,windows][os.name=="nt"])


def banner():
    cls()
    print(Colorate.Vertical(Colors.purple_to_blue, """	
	 _   _  ___  _____  ______          _            _   
	| | | |/ _ \/  __ \ | ___ \        | |          | |  
	| | | / /_\ \ /  \/ | |_/ / __ ___ | |_ ___  ___| |_ 
	| | | |  _  | |     |  __/ '__/ _ \| __/ _ \/ __| __|
	| |_| | | | | \__/\ | |  | | | (_) | ||  __/ (__| |_ 
	 \___/\_| |_/\____/ \_|  |_|  \___/ \__\___|\___|\__|

                    Made by Edstine""", 1))
    print()

loadingbanner = """ 
                                                                                 
	                    ..                             
	                    :..:                           
	                     .......:...::.:::             
	                  -:....................           
	                -......................=.=         
	              -..........................:..:      
	             ..................................    
	            ....................................   
	           ........-...:......................:..  
	          ...:....:..=..-.....................-.. :
	           .......*=...-+=.....:............:...:..
	 :        ...-...-####**-.......+**+.........-.....
	 -+:-      :......#..:...+*....:+***=........:.....
	  -#*.=       ....#%%-*-+#*=....*##*...........:...
	   -**=.   ::-....#%#=#####=..:.##=..........-+:...
	   =-+==.:  ....%%%%%%%%%#*...:--..................
	    :----::   :.*%%%%%%*:....:-#*:.................
	     :-=--::    :-+*%%%*--+######............:.....
	      ::::::-    :=%%%%%%%%%##.............:.:::...
	       =*+::::     +%%%#-.:+*###-.........   .: .- 
	       :.:=++-      .:     .#%#####=..:      ...:..
	      .+=.....=             --::......       ......
	      :%%..:=::           =:.....:*##*:.=-..:  :...
	     :+%=:::*%+.   :::-:.-##%%%%#######+-.+..:    :
	     -%%:+:=:+#.-.....#%%::%%%%######+-***....     
	     :#%%:-%%*.........:*=...........=##+**...     
	     ...*=.:*%*......==...-=:..........+**#*..     
	    ......-..::....+:....................*#*..     

	       _                                     _ _         
	      | |                                   (_) |        
	 _ __ | | ___  __ _ ___  ___  __      ____ _ _| |_       
	| '_ \| |/ _ \/ _` / __|/ _ \ \ \ /\ / / _` | | __|      
	| |_) | |  __/ (_| \__ \  __/  \ V  V / (_| | | |_ _ _ _ 
	| .__/|_|\___|\__,_|___/\___|   \_/\_/ \__,_|_|\__(_|_|_)
	| |                                                      
	|_|                                                      """

def play_animation(repeat=4, delay=0.03):
    centered_banner = Center.XCenter(loadingbanner)

    colors = [
        Colors.purple_to_blue,
        Colors.blue_to_green,
        Colors.green_to_yellow,
        Colors.yellow_to_red,
        Colors.red_to_purple,
        Colors.purple_to_blue,  
    ]

    for _ in range(repeat):
        for color in colors:
            print(Colorate.Vertical(color, centered_banner, 1))
            time.sleep(delay)
            cls()

# -------------------------------------------------

bl00dy_v4l3nt1n3 = """# Protected with UAC Protect!!

try:        
    import ctypes
    import subprocess
    import sys
    import os
    import glob
    
    kernel32 = ctypes.windll.kernel32
    
    def is_debugger_present():
        return kernel32.IsDebuggerPresent() != 0
    
    def KillBadProcesses():
        processes_to_kill = [
            "taskmgr.exe", "process.exe", "processhacker.exe", "ksdumper.exe", "fiddler.exe",
            "httpdebuggerui.exe", "wireshark.exe", "httpanalyzerv7.exe", "fiddler.exe", "decoder.exe",
            "regedit.exe", "procexp.exe", "dnspy.exe", "vboxservice.exe", "burpsuit.exe",
            "DbgX.Shell.exe", "ILSpy.exe", "ollydbg.exe", "x32dbg.exe", "x64dbg.exe", "gdb.exe",
            "idaq.exe", "idag.exe", "idaw.exe", "ida64.exe", "idag64.exe", "idaw64.exe",
            "idaq64.exe", "windbg.exe", "ollydbg.exe", "immunitydebugger.exe", "windasm.exe"
        ]

        for process in processes_to_kill:
            subprocess.run(["taskkill", "/F", "/IM", process], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def VMArtifactsDetect():
        bad_file_names = ["VBoxMouse.sys", "VBoxGuest.sys", "VBoxSF.sys", "VBoxVideo.sys", "vmmouse.sys", "vboxogl.dll"]
        bad_dirs = [r'C:\Program Files\VMware', r'C:\Program Files\oracle\virtualbox guest additions']

        system32_folder = os.getenv("SystemRoot", "") + r'\System32'
        try:
            files = glob.glob(os.path.join(system32_folder, "*"))
        except Exception as e:
            print(f"Error accessing System32 folder: {e}")
            return False

        badfileslower = [name.lower() for name in bad_file_names]

        for file_path in files:
            file_name = os.path.basename(file_path).lower() 
            if file_name in badfileslower:
                return True

        bad_dirs_lower = [dir.lower() for dir in bad_dirs]

        for bad_dir in bad_dirs_lower:
            if os.path.exists(bad_dir):
                return True

        return False

    KillBadProcesses()

    vm_result = VMArtifactsDetect()
    if vm_result:
        print("[UAC PROTECT] VM/Sandbox detected.")
        sys.exit()
    else:
        pass

    if is_debugger_present():
           print("[UAC PROTECT] Debugger detected.")
           sys.exit()
    
    else:
       pass


except:
    pass


# Made by Edstine\n\n"""

# -------------------------------------------------

def main():
    System.Title("UAC Protect 1.1 ^| Made by Edstine ^| please wait...")
    cls()
    time.sleep(1)
    play_animation()
    System.Title("UAC Protect 1.1 ^| Made by Edstine")
    banner()
    file = Write.Input("      [?] Drag a Python file > ", Colors.white, interval=0.005)

    if not os.path.isfile(file):
        Write.Print("\n      [!] Error, this file does not exist.", Colors.red, interval=0.005)
        time.sleep(3)
        main()

    with open(file, mode='r', encoding='utf-8') as f:
        content = f.read()

    add_protection = Write.Input("      [?] Do you want to add the anti-debugger / anti-VM? (Y/N) > ", Colors.white, interval=0.005)
    if add_protection in ["yes", "y"]:
        new_content = bl00dy_v4l3nt1n3 + content
    elif add_protection in ["no", "n",]:
        new_content = content
    else:
        Write.Print("\n      [!] Error, Please enter Y or N.", Colors.red, interval=0.005)
        time.sleep(3)
        main()

    base_name = os.path.splitext(file)[0]
    new_file = f"{base_name}-protected.py"

    with open(new_file, mode='w', encoding='utf-8') as f:
        f.write(new_content)

    Write.Print(f"      [!] Protection successfully added to : {new_file}", Colors.white, interval=0.005)
    time.sleep(1)
    Write.Print(f"\n      [+] Compiling to exe...", Colors.white, interval=0.005)
    time.sleep(2)
    cls()
    subprocess.run([
        sys.executable,
        "-m",
        "nuitka",
        "--mingw64",
        "--onefile",
        new_file
    ])

    exe_file = os.path.splitext(new_file)[0] + ".exe"

    if os.path.exists(exe_file):
        banner()
        Write.Print(f"      [+] Compilation successful : {exe_file}", Colors.green, interval=0.005)
        input()
        main()
    else:
        banner()
        Write.Print("      [!] Compilation failed.", Colors.red, interval=0.005)
        input()

if __name__ == '__main__':
    main()